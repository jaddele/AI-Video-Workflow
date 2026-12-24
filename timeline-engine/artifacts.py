"""Publication helpers for immutable candidates and legacy loose files."""
import hashlib
import json
import os
import shutil
import tempfile
from contextlib import ExitStack
from pathlib import Path


LEGACY_FILES = ('audio.wav', 'captions.srt', 'captions.js', 'report.md')
CANDIDATE_FILES = (*LEGACY_FILES, 'timeline.json')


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
    expected = {*CANDIDATE_FILES, 'manifest.json'}
    if not directory.is_dir() or directory.is_symlink() or {p.name for p in directory.iterdir()} != expected:
        raise ValueError(f'Incomplete candidate or unexpected files: {directory}')
    if any(not (directory / name).is_file() or (directory / name).is_symlink() for name in expected):
        raise ValueError(f'Candidate must contain regular files: {directory}')
    manifest = json.loads((directory / 'manifest.json').read_text(encoding='utf-8'))
    if not isinstance(manifest, dict) or manifest.get('version') != 1:
        raise ValueError('Unsupported candidate manifest')
    entries = manifest.get('files')
    if not isinstance(entries, dict) or set(entries) != set(CANDIDATE_FILES):
        raise ValueError('Invalid candidate manifest file list')
    for name in CANDIDATE_FILES:
        path = directory / name
        if entries[name] != {'bytes': path.stat().st_size, 'sha256': digest(path)}:
            raise ValueError(f'Candidate hash or size mismatch: {name}')
    return manifest


def publish_candidate(stage, target):
    """Reserve a new version, then expose all verified files under artifacts/."""
    verify_artifacts(stage)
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
