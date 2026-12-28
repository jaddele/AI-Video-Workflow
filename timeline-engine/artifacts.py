"""Publication helpers for immutable candidates and legacy loose files."""
import hashlib
import json
import os
import re
import shutil
import stat
import tempfile
from contextlib import ExitStack
from pathlib import Path


LEGACY_FILES = ('audio.wav', 'captions.srt', 'captions.js', 'report.md')
CANDIDATE_FILES = (*LEGACY_FILES, 'timeline.json')


def is_link_or_reparse(path):
    """Reject symlinks and Windows junction/reparse points, including dangling links."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        return False
    return stat.S_ISLNK(info.st_mode) or bool(getattr(info, 'st_file_attributes', 0) & 0x400)


def safe_output(path):
    # Preserve the final component until after the link check.
    path = Path(path).absolute()
    if is_link_or_reparse(path):
        raise ValueError(f'Output must not be a symbolic link or reparse point: {path}')
    return path.parent.resolve() / path.name


def file_identity(info):
    return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns)


def snapshot_file(path):
    if is_link_or_reparse(path):
        raise ValueError(f'Candidate links are not allowed: {path}')
    before = path.lstat()
    if not stat.S_ISREG(before.st_mode):
        raise ValueError(f'Candidate must contain regular files: {path}')
    flags = os.O_RDONLY | getattr(os, 'O_BINARY', 0) | getattr(os, 'O_NOFOLLOW', 0)
    with os.fdopen(os.open(path, flags), 'rb') as stream:
        opened = os.fstat(stream.fileno())
        data = stream.read()
        after = os.fstat(stream.fileno())
    if (file_identity(before) != file_identity(opened) or file_identity(opened) != file_identity(after)
            or is_link_or_reparse(path) or file_identity(path.lstat()) != file_identity(after)
            or len(data) != after.st_size):
        raise ValueError(f'Candidate changed while reading: {path}')
    return data, file_identity(after)


def bytes_digest(data):
    return hashlib.sha256(data).hexdigest()


_SHA256_RE = re.compile(r'[0-9a-f]{64}')


def validate_manifest(manifest, expected_files=None):
    """Validate candidate manifest against the exact v1 schema with strict types."""
    if not isinstance(manifest, dict) or set(manifest) != {'version', 'files'}:
        raise ValueError('Invalid candidate manifest root or fields')
    version = manifest['version']
    if type(version) is not int or version != 1:
        raise ValueError('Invalid candidate manifest version')
    entries = manifest['files']
    if not isinstance(entries, dict) or set(entries) != set(CANDIDATE_FILES):
        raise ValueError('Invalid candidate manifest file list')
    for name in CANDIDATE_FILES:
        entry = entries[name]
        if not isinstance(entry, dict) or set(entry) != {'bytes', 'sha256'}:
            raise ValueError(f'Invalid candidate manifest entry: {name}')
        size = entry['bytes']
        sha = entry['sha256']
        if type(size) is not int or size < 0:
            raise ValueError(f'Invalid candidate manifest bytes: {name}')
        if not isinstance(sha, str) or not _SHA256_RE.fullmatch(sha):
            raise ValueError(f'Invalid candidate manifest sha256: {name}')
        if expected_files is not None:
            expected = expected_files[name]
            if type(expected['bytes']) is not int or size != expected['bytes'] or sha != expected['sha256']:
                raise ValueError(f'Candidate hash or size mismatch: {name}')
    return manifest


def strict_json_equal(left, right):
    """Compare JSON trees with exact Python types, including integer versus boolean."""
    if type(left) is not type(right):
        return False
    if isinstance(left, dict):
        return left.keys() == right.keys() and all(strict_json_equal(left[k], right[k]) for k in left)
    if isinstance(left, list):
        return len(left) == len(right) and all(strict_json_equal(a, b) for a, b in zip(left, right))
    return left == right


class ApprovedInputSnapshot:
    """Capture approved inputs once. Validation consumes these bytes, never reopened paths."""
    def __init__(self, approval, audio, srt):
        self.paths = {'approval': Path(approval).absolute(), 'audio': Path(audio).absolute(),
                      'srt': Path(srt).absolute()}
        self.contents = {}
        self.identities = {}
        self.hashes = {}
        for name, path in self.paths.items():
            data, identity = snapshot_file(path)
            self.contents[name] = data
            self.identities[name] = identity
            self.hashes[name] = bytes_digest(data)
        self.assert_current()

    def assert_current(self):
        # This detects observed path changes. The validation itself always uses captured bytes,
        # so a swap-and-restore cannot substitute data used by the validator.
        for name, path in self.paths.items():
            data, identity = snapshot_file(path)
            if identity != self.identities[name] or bytes_digest(data) != self.hashes[name]:
                raise ValueError(f'Approved input changed during verification: {name}')


class CandidateSnapshot:
    """Immutable file contents for validation and consumers; paths are rechecked separately."""
    def __init__(self, candidate):
        self.root = Path(candidate).absolute()
        self.directory = self.root / 'artifacts'
        self.identities = {}
        self.files = {}
        for directory in (self.root, self.directory):
            if is_link_or_reparse(directory) or not directory.is_dir():
                raise ValueError(f'Candidate directory must not contain symbolic links or reparse points: {directory}')
            self.identities[directory] = file_identity(directory.lstat())[:2]
        expected = {*CANDIDATE_FILES, 'manifest.json'}
        if {p.name for p in self.directory.iterdir()} != expected:
            raise ValueError('Incomplete candidate or unexpected files')
        for name in sorted(expected):
            data, identity = snapshot_file(self.directory / name)
            self.files[name] = data
            self.identities[self.directory / name] = identity
        self.manifest = json.loads(self.files['manifest.json'])
        actual = {name: {'bytes': len(self.files[name]), 'sha256': bytes_digest(self.files[name])}
                  for name in CANDIDATE_FILES}
        validate_manifest(self.manifest, expected_files=actual)
        self.manifest_hash = bytes_digest(self.files['manifest.json'])
        self.assert_current()

    def assert_current(self):
        for path, identity in self.identities.items():
            if is_link_or_reparse(path):
                raise ValueError(f'Candidate changed to a link: {path}')
            if path in (self.root, self.directory):
                if file_identity(path.lstat())[:2] != identity:
                    raise ValueError(f'Candidate directory changed: {path}')
            else:
                data, current = snapshot_file(path)
                if current != identity or data != self.files[path.name]:
                    raise ValueError(f'Candidate changed during verification: {path}')
        if {p.name for p in self.directory.iterdir()} != set(self.files):
            raise ValueError('Candidate file list changed')

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def write_manifest(stage):
    files = {name: {'bytes': (stage / name).stat().st_size, 'sha256': digest(stage / name)}
             for name in CANDIDATE_FILES}
    (stage / 'manifest.json').write_text(
        json.dumps({'version': 1, 'files': files}, indent=2) + '\n', encoding='utf-8', newline='\n')


def verify_artifacts(directory):
    directory = Path(directory).absolute()
    expected = {*CANDIDATE_FILES, 'manifest.json'}
    if directory.name == 'artifacts' and is_link_or_reparse(directory.parent):
        raise ValueError(f'Candidate directory must not contain symbolic links or reparse points: {directory.parent}')
    if is_link_or_reparse(directory):
        raise ValueError(f'Candidate directory must not contain symbolic links or reparse points: {directory}')
    if not directory.is_dir() or {p.name for p in directory.iterdir()} != expected:
        raise ValueError(f'Incomplete candidate or unexpected files: {directory}')
    actual = {}
    for name in sorted(expected):
        path = directory / name
        if is_link_or_reparse(path):
            raise ValueError(f'Candidate links are not allowed: {path}')
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode):
            raise ValueError(f'Candidate must contain regular files: {path}')
        if name in CANDIDATE_FILES:
            actual[name] = {'bytes': info.st_size, 'sha256': digest(path)}
    manifest = json.loads((directory / 'manifest.json').read_text(encoding='utf-8'))
    return validate_manifest(manifest, expected_files=actual)


def publish_candidate(stage, target):
    """Reserve a new version, then expose all verified files under artifacts/."""
    verify_artifacts(stage)
    if is_link_or_reparse(target):
        raise ValueError(f"Candidate target must not be a link: {target}")
    try:
        target.mkdir()
    except FileExistsError as exc:
        raise ValueError(f'Candidate path exists (committed or incomplete): {target}; choose a new version') from exc
    try:
        stage.rename(target / 'artifacts')
    except BaseException:
        # After a successful rename the directory is nonempty and must be kept,
        # including when an interrupt is raised just after the system call.
        try:
            target.rmdir()
        except OSError:
            pass
        raise


def publish_legacy(files, targets, force):
    """Stage beside each destination and roll back catchable failures."""
    targets = [safe_output(target) for target in targets]
    reservations = {target: target.with_name(f'.{target.name}.timeline-lock') for target in sorted(targets)}
    if any(lock == target or lock in target.parents for lock in reservations.values() for target in targets):
        raise ValueError('Output path conflicts with a reserved Timeline Engine lock path')
    with ExitStack() as locks:
        for target, lock in reservations.items():
            target.parent.mkdir(parents=True, exist_ok=True)
            try:
                lock.touch(exist_ok=False)
            except FileExistsError as exc:
                raise ValueError(f'Output is locked by another build or an interrupted build: {target}') from exc
            locks.callback(lock.unlink)

        staged = []
        workspaces = []
        keep_backups = False
        try:
            for generated, target in zip(files, targets):
                exists = os.path.lexists(target)
                if exists and (not force or not target.is_file() or target.is_symlink()):
                    raise ValueError(f'Output already exists or is not a regular file: {target}; use --force for regular files')
                workspace = Path(tempfile.mkdtemp(prefix=f'.{target.name}.timeline-', dir=target.parent))
                workspaces.append(workspace)
                incoming, previous = workspace / 'incoming', workspace / 'previous'
                shutil.copyfile(generated, incoming)
                if digest(incoming) != digest(generated):
                    raise OSError(f'Staged copy verification failed: {target}')
                if exists:
                    shutil.copy2(target, previous)
                staged.append((incoming, previous, target, incoming.stat()))

            try:
                for incoming, previous, target, _ in staged:
                    if previous.exists():
                        os.replace(incoming, target)
                    else:
                        os.link(incoming, target)
            except BaseException:
                rollback_errors = []
                for _, previous, target, identity in reversed(staged):
                    try:
                        if not target.exists() or not os.path.samestat(target.stat(), identity):
                            continue
                        if previous.exists():
                            os.replace(previous, target)
                        else:
                            target.unlink()
                    except OSError as exc:
                        rollback_errors.append(str(exc))
                if rollback_errors:
                    keep_backups = True
                    raise OSError(f'Legacy rollback incomplete; staging retained at {workspaces}: {rollback_errors}')
                raise
        finally:
            if not keep_backups:
                for workspace in workspaces:
                    shutil.rmtree(workspace)
