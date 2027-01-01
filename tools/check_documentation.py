"""Offline validation of documentation pairs, local links and reviewed content.

Digests normalize checkout CRLF to Git's LF representation. No files are written.
This is a documentation check, not proof of translation semantics or production QA.
"""
import hashlib
import html
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes().replace(b'\r\n', b'\n')).hexdigest()


def prose(text):
    """Remove fenced code and frontmatter, retaining actual Markdown prose."""
    text = re.sub(r'\A---\n.*?\n---\n', '', text, flags=re.S)
    lines, fence = [], None
    for line in text.splitlines():
        marker = re.match(r'^\s*(`{3,}|~{3,})', line)
        if marker:
            token = marker[1]
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            continue
        if fence is None:
            lines.append(line)
    return '\n'.join(lines)


def slug(value):
    value = html.unescape(re.sub(r'<[^>]+>', '', value)).lower()
    value = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', value)
    value = re.sub(r'[^\w\-\s]', '', value, flags=re.UNICODE)
    return value.replace(' ', '-')


def headings(text):
    return [(len(m[1]), m[2].rstrip(' #')) for m in
            re.finditer(r'^(#{1,6})\s+(.+)$', prose(text), re.M)]


def anchors(text):
    result = set(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)', text))
    counts = Counter()
    for _, title in headings(text):
        base = slug(title)
        result.add(base if not counts[base] else f'{base}-{counts[base]}')
        counts[base] += 1
    return result


def links(text):
    body = prose(text)
    # Inline links/images, reference definitions, HTML href/src and local autolinks.
    found = re.findall(r'!?\[[^\]\n]*\]\(<?([^\s)>]+)>?(?:\s+["\'][^\n]*["\'])?\)', body)
    found += re.findall(r'^\s*\[[^\]]+\]:\s*<?([^\s>]+)>?', body, re.M)
    found += re.findall(r'\b(?:href|src)=["\']([^"\']+)', body)
    return found


def local_target(root, source, target):
    parts = urlsplit(target)
    if parts.scheme or parts.netloc:
        return None
    raw = unquote(parts.path)
    dest = (root / raw.lstrip('/') if raw.startswith('/') else
            (root / source).parent / raw if raw else root / source).resolve()
    try:
        relative = dest.relative_to(root.resolve()).as_posix()
    except ValueError:
        raise ValueError(f'link escapes repository: {target}')
    return relative, unquote(parts.fragment)


def markdown_files(root):
    try:
        result = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
                                cwd=root, capture_output=True, check=True)
        return {p for p in result.stdout.decode('utf-8').split('\0') if p.lower().endswith('.md')}
    except (OSError, subprocess.SubprocessError):
        return {p.relative_to(root).as_posix() for p in root.rglob('*.md')
                if not set(p.relative_to(root).parts) & {'.git', '.agents', '.claude', '__pycache__'}}


def validate(root=ROOT):
    errors = []
    registry = json.loads((root / 'docs/documentation-map.json').read_text(encoding='utf-8'))
    pairs, exceptions = registry['pairs'], registry['exceptions']
    en_to_zh = {r['canonical']: r['zh_CN'] for r in pairs}
    zh_to_en = {v: k for k, v in en_to_zh.items()}
    registered = set(en_to_zh) | set(zh_to_en) | {r['path'] for r in exceptions}
    actual = markdown_files(root)
    for path in sorted(actual - registered):
        errors.append(f'{path}: unregistered Markdown')
    if len(en_to_zh) != len(pairs) or len(zh_to_en) != len(pairs) or set(en_to_zh) & set(zh_to_en):
        errors.append('duplicate or overlapping language pairs')
    cache = {}
    for path in sorted(registered):
        if not (root / path).is_file():
            errors.append(f'{path}: missing registered file')
        elif path.endswith('.md'):
            cache[path] = (root / path).read_text(encoding='utf-8')
    for row in exceptions:
        path = root / row['path']
        if not row.get('reason'):
            errors.append(f'{row["path"]}: exception lacks justification')
        if path.is_file() and digest(path) != row['sha256']:
            errors.append(f'{row["path"]}: preserved evidence/notice changed')
    # The real-consumer guide must be registered exactly once in both inventories.
    required_inventory_paths = (
        'docs/22-real-consumer-acceptance.md',
        'docs/zh-CN/22-real-consumer-acceptance.md',
    )
    for manifest in ('MANIFEST.md', 'MANIFEST.zh-CN.md'):
        if manifest not in cache:  # Small synthetic checker fixtures may omit inventories.
            continue
        for required in required_inventory_paths:
            rows = re.findall(r'^\| `' + re.escape(required) + r'` \|', cache[manifest], re.M)
            if len(rows) != 1:
                errors.append(f'{manifest}: expected exactly one inventory row for {required}; found {len(rows)}')
    checked_links = 0
    for row in pairs:
        en, zh = row['canonical'], row['zh_CN']
        for path, field in ((en, 'canonical_sha256'), (zh, 'translation_sha256')):
            if (root / path).is_file() and digest(root / path) != row[field]:
                errors.append(f'{path}: reviewed digest mismatch; review and synchronize the pair')
        if en not in cache or zh not in cache:
            continue
        if [n for n, _ in headings(cache[en])] != [n for n, _ in headings(cache[zh])]:
            errors.append(f'{en}: heading structure differs from {zh}')
        for pattern, label in ((r'^\|.*\|\s*$', 'table rows'),
                               (r'^\s*- \[[ xX]\]', 'checklist items')):
            if len(re.findall(pattern, prose(cache[en]), re.M)) != len(re.findall(pattern, prose(cache[zh]), re.M)):
                errors.append(f'{en}: {label} differ from {zh}')
        clean = re.sub(r'<[^>]*>|`[^`]*`|\]\([^)]*\)', '', prose(cache[en]))
        for allowed in row.get('allowed_verbatim_cjk', []):
            clean = clean.replace(allowed, '')
        if re.search(r'[\u4e00-\u9fff]', clean):
            errors.append(f'{en}: unregistered Chinese prose in canonical English')
        if not re.search(r'[\u4e00-\u9fff]', prose(cache[zh])):
            errors.append(f'{zh}: missing Chinese prose')
        for path, other in ((en, zh), (zh, en)):
            targets = []
            for target in links(cache[path]):
                try:
                    resolved = local_target(root, path, target)
                except ValueError as exc:
                    errors.append(f'{path}: {exc}')
                    continue
                if resolved:
                    targets.append(resolved[0])
            if other not in targets:
                errors.append(f'{path}: missing reciprocal language link to {other}')
    for source, text in cache.items():
        for target in links(text):
            try:
                resolved = local_target(root, source, target)
            except ValueError as exc:
                errors.append(f'{source}: {exc}')
                continue
            if resolved is None:
                continue
            checked_links += 1
            dest, fragment = resolved
            path = root / dest
            if not path.exists():
                errors.append(f'{source}: missing link {target}')
                continue
            if fragment and dest.endswith('.md') and dest in cache and fragment not in anchors(cache[dest]):
                errors.append(f'{source}: missing anchor {target}')
            # Language switch and the bilingual inventory intentionally cross languages.
            # Chinese instructions may name canonical machine entry files, but must
            # also expose their paired Chinese reading editions in the same document.
            index = source in {'docs/DOCUMENTATION_INDEX.md', 'docs/zh-CN/DOCUMENTATION_INDEX.md'}
            if not index and source in en_to_zh and dest in zh_to_en and dest != en_to_zh[source]:
                errors.append(f'{source}: English navigation targets Chinese {target}')
            if not index and source in zh_to_en and dest in en_to_zh and dest != zh_to_en[source]:
                machine_entries = {
                    'AGENTS.md',
                    'skills/video-workflow/SKILL.md',
                    'skills/video-reverse-analysis/SKILL.md',
                    'skills/video-reverse-analysis/references/report-format.md',
                }
                reading_link = en_to_zh[dest]
                source_targets = set()
                for link in links(text):
                    try:
                        reading_target = local_target(root, source, link)
                    except ValueError:
                        continue  # The normal link pass reports this separately.
                    if reading_target is not None:
                        source_targets.add(reading_target[0])
                if dest not in machine_entries or reading_link not in source_targets:
                    errors.append(f'{source}: Chinese navigation bypasses available translation {target}')
    return errors, {'pairs': len(pairs), 'markdown_files': len(actual),
                    'preserved_exceptions': len(exceptions), 'local_links': checked_links}


def main():
    errors, summary = validate()
    print(json.dumps({'status': 'FAIL' if errors else 'PASS', **summary, 'errors': errors}, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
