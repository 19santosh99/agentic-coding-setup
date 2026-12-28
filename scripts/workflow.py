#!/usr/bin/env python3
"""Explicit project workflow install/update. Requires Python 3 and Git for merges.

Metadata and pending transactions live in .build-verify. A pending transaction
must finish before agents use the workflow. POSIX directory locks serialize
operations (including dry runs); native Windows locking is not supported.
"""
import argparse
import base64
from contextlib import contextmanager
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
import tempfile
import uuid

MANIFEST = '.build-verify/manifest.json'
JOURNAL = '.build-verify/transaction.json'
CATALOG = (
    ('prompts/*.md', 'prompts', 'managed'),
    ('templates/.claude/agents/*.md', '.claude/agents', 'managed'),
    ('docs/workflow.md', 'docs/workflow.md', 'managed'),
    ('docs/skills-stacks.md', 'docs/skills-stacks.md', 'managed'),
    ('evals/rubric.md', 'evals/rubric.md', 'managed'),
    ('evals/README.md', 'evals/README.md', 'managed'),
    ('templates/AGENTS.md', 'AGENTS.md', 'seed'),
    ('templates/CLAUDE.md', 'CLAUDE.md', 'seed'),
    ('templates/LEDGER.md', 'LEDGER.md', 'seed'),
    ('templates/.gitignore', '.gitignore', 'seed'),
    ('scripts/verify.sh', 'scripts/verify.sh', 'seed'),
)


class WorkflowError(Exception):
    pass


@dataclass(frozen=True)
class FileState:
    data: bytes
    mode: int


@dataclass(frozen=True)
class PackageFile:
    state: FileState
    policy: str


def digest(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2) + '\n').encode()


def encode(data):
    return base64.b64encode(data).decode('ascii')


def decode(value):
    if not isinstance(value, str):
        raise WorkflowError('Invalid encoded bytes in metadata')
    try:
        return base64.b64decode(value, validate=True)
    except (ValueError, TypeError) as exc:
        raise WorkflowError('Invalid encoded bytes in metadata') from exc


def safe_parts(name):
    if not isinstance(name, str) or not name or '\\' in name or '\x00' in name:
        raise WorkflowError('Invalid relative path')
    path = PurePosixPath(name)
    if path.is_absolute() or any(part in ('', '.', '..') for part in name.split('/')):
        raise WorkflowError(f'Unsafe path: {name}')
    return path.parts


def policy_for(name):
    parts = safe_parts(name)
    for source, destination, policy in CATALOG:
        if '*' in source:
            if len(parts) == len(PurePosixPath(destination).parts) + 1 and str(PurePosixPath(name).parent) == destination and parts[-1].endswith('.md'):
                return policy
        elif name == destination:
            return policy
    raise WorkflowError(f'Path is outside the workflow catalog: {name}')


class Project:
    def __init__(self, root):
        given = Path(root).absolute()
        for ancestor in (given, *given.parents):
            if ancestor.is_symlink():
                raise WorkflowError(f'Destination ancestor must not be a symlink: {ancestor}; use its canonical path')
        self.root = given.resolve()

    @contextmanager
    def directory(self, parts, create=False):
        fd = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            for part in parts:
                if create:
                    try:
                        os.mkdir(part, dir_fd=fd)
                        os.fsync(fd)
                    except FileExistsError:
                        pass
                following = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                os.close(fd)
                fd = following
            yield fd
        finally:
            os.close(fd)

    def read(self, name):
        parts = safe_parts(name)
        try:
            with self.directory(parts[:-1]) as directory:
                fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=directory)
                with os.fdopen(fd, 'rb') as stream:
                    details = os.fstat(stream.fileno())
                    if not stat.S_ISREG(details.st_mode):
                        raise WorkflowError(f'Expected regular file: {name}')
                    return FileState(stream.read(), stat.S_IMODE(details.st_mode))
        except FileNotFoundError:
            return None

    def write(self, name, desired):
        parts = safe_parts(name)
        with self.directory(parts[:-1], create=True) as directory:
            temp = f'.build-verify-tmp-{uuid.uuid4().hex}'
            fd = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=directory)
            try:
                with os.fdopen(fd, 'wb') as stream:
                    stream.write(desired.data)
                    stream.flush()
                    os.fchmod(stream.fileno(), desired.mode)
                    os.fsync(stream.fileno())
                self.read(name)
                os.replace(temp, parts[-1], src_dir_fd=directory, dst_dir_fd=directory)
                os.fsync(directory)
            finally:
                try:
                    os.unlink(temp, dir_fd=directory)
                except FileNotFoundError:
                    pass

    def remove_journal(self):
        with self.directory(('.build-verify',)) as directory:
            os.unlink('transaction.json', dir_fd=directory)
            os.fsync(directory)


@contextmanager
def locked(project):
    try:
        import fcntl
    except ImportError as exc:
        raise WorkflowError('Safe locking requires POSIX fcntl; native Windows is unsupported') from exc
    fd = os.open(project.root.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise WorkflowError('Busy: another workflow operation holds this project-parent lock; retry after it exits') from exc
        yield
    finally:
        os.close(fd)  # Kernel releases the lock even after process termination.


def read_package(root):
    root = Path(root).resolve()
    package = {}
    for source, destination, policy in CATALOG:
        sources = sorted(root.glob(source)) if '*' in source else [root / source]
        if not sources:
            raise WorkflowError(f'Missing package files: {source}')
        for file in sources:
            if file.is_symlink() or not file.is_file():
                raise WorkflowError(f'Expected regular source file: {file}')
            name = f'{destination}/{file.name}' if '*' in source else destination
            policy_for(name)
            mode = stat.S_IMODE(file.stat().st_mode) & 0o777
            if name == 'scripts/verify.sh':
                mode |= 0o111
            package[name] = PackageFile(FileState(file.read_bytes(), mode), policy)
    return package


def version_for(files):
    return digest(json_bytes({name: entry['upstream_sha256'] for name, entry in files.items()}))


def ownership(base, installed):
    return {'base': encode(base), 'upstream_sha256': digest(base), 'installed_sha256': digest(installed)}


def validate_manifest(value):
    if not isinstance(value, dict) or set(value) != {'schema', 'version', 'files'} or type(value['schema']) is not int or value['schema'] != 1 or not isinstance(value['files'], dict):
        raise WorkflowError('Malformed ownership manifest')
    for name, entry in value['files'].items():
        if policy_for(name) != 'managed' or not isinstance(entry, dict) or set(entry) != {'base', 'upstream_sha256', 'installed_sha256'}:
            raise WorkflowError(f'Invalid ownership record: {name}')
        if digest(decode(entry['base'])) != entry['upstream_sha256'] or not isinstance(entry['installed_sha256'], str) or not re.fullmatch('[0-9a-f]{64}', entry['installed_sha256']):
            raise WorkflowError(f'Invalid ownership hashes: {name}')
    if version_for(value['files']) != value['version']:
        raise WorkflowError('Ownership manifest version does not match its bases')
    return value


def parse_json(data):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise WorkflowError(f'Duplicate metadata key: {key}')
            result[key] = value
        return result
    try:
        return json.loads(data, object_pairs_hook=unique)
    except (ValueError, UnicodeError) as exc:
        raise WorkflowError('Malformed JSON metadata') from exc


def packed(state):
    return None if state is None else {'bytes': encode(state.data), 'sha256': digest(state.data), 'mode': state.mode}


def unpack(value):
    if value is None:
        return None
    if not isinstance(value, dict) or set(value) != {'bytes', 'sha256', 'mode'}:
        raise WorkflowError('Malformed transaction file state')
    data = decode(value['bytes'])
    if digest(data) != value['sha256'] or type(value['mode']) is not int or not 0 <= value['mode'] <= 0o7777:
        raise WorkflowError('Invalid transaction file hash or mode')
    return FileState(data, value['mode'])


def merge(local, base, incoming):
    if local == base:
        return incoming
    if incoming == base or local == incoming:
        return local
    if b'\x00' in local + base + incoming:
        return None
    with tempfile.TemporaryDirectory(prefix='workflow-merge-') as temp:
        paths = [Path(temp) / name for name in ('local', 'base', 'incoming')]
        for path, data in zip(paths, (local, base, incoming)):
            path.write_bytes(data)
        try:
            result = subprocess.run(['git', 'merge-file', '-p', *map(str, paths)], capture_output=True)
        except FileNotFoundError as exc:
            raise WorkflowError('Git is required for three-way text merges') from exc
        if result.returncode == 0:
            return result.stdout
        if 1 <= result.returncode <= 127:
            return None
        raise WorkflowError('git merge-file failed: ' + result.stderr.decode(errors='replace'))


def autofill(project, data):
    def exists(name):
        return project.read(name) is not None
    if exists('package.json'):
        pkg = 'pnpm' if exists('pnpm-lock.yaml') else 'yarn' if exists('yarn.lock') else 'npm'
        values = ('Node.js / JavaScript', pkg, f'{pkg} run build', f'{pkg} test', f'{pkg} run lint', f'{pkg} run typecheck', f'{pkg} start', 'tests/')
    elif any(exists(name) for name in ('pyproject.toml', 'setup.py', 'requirements.txt')):
        pytest = any(b'pytest' in state.data for name in ('pyproject.toml', 'requirements.txt') if (state := project.read(name)))
        values = ('Python', 'pip', 'python3 -m compileall .', 'python3 -m pytest -q' if pytest else 'python3 -m unittest discover -q', 'ruff check .', 'mypy .', 'python3 -m app', 'tests/ (or root test_*.py)')
    elif exists('go.mod'):
        values = ('Go', 'go modules', 'go build ./...', 'go test ./...', 'go vet ./...', 'go vet ./...', 'go run .', '*_test.go beside code')
    elif exists('Cargo.toml'):
        values = ('Rust', 'cargo', 'cargo build', 'cargo test', 'cargo clippy -- -D warnings', 'cargo check', 'cargo run', 'tests/')
    elif exists('pom.xml'):
        values = ('Java (Maven)', 'maven', 'mvn -q -B package', 'mvn -q -B test', 'mvn -q -B verify', 'mvn -q -B compile', 'mvn spring-boot:run', 'src/test/')
    elif exists('build.gradle') or exists('build.gradle.kts'):
        values = ('Java/Kotlin (Gradle)', 'gradle', './gradlew build', './gradlew test', './gradlew check', './gradlew compileJava', './gradlew bootRun', 'src/test/')
    else:
        return data
    stack, pkg, build, test, lint, typecheck, runlocal, testsdir = values
    replacements = (
        ('Stack: {{language/framework/db}} · Package manager: {{…}}', f'Stack: {stack} · Package manager: {pkg}'),
        ('- Build: `{{…}}`', f'- Build: `{build}`'),
        ('- Test (unit): `{{…}}`', f'- Test (unit): `{test}`'),
        ('- Lint/format: `{{…}}` · Typecheck: `{{…}}`', f'- Lint/format: `{lint}` · Typecheck: `{typecheck}`'),
        ('- Run locally: `{{…}}`', f'- Run locally: `{runlocal}`'),
        ('- Tests live in {{…}};', f'- Tests live in {testsdir};'),
    )
    for before, after in replacements:
        data = data.replace(before.encode(), after.encode())
    return data


def plan(project, package, args):
    old_state = project.read(MANIFEST)
    old = validate_manifest(parse_json(old_state.data)) if old_state else {'files': {}}
    if args.command == 'install' and old_state and old['version'] != package_version(package):
        raise WorkflowError('Installed workflow differs from this package; use explicit update (optionally --dry-run)')
    legacy = read_package(args.legacy_source) if args.legacy_source else {}
    if legacy and old_state:
        raise WorkflowError('--legacy-source is only valid before an ownership manifest exists')
    records = dict(old['files'])
    changes, actions, conflicts, resolved = [], [], [], []
    resolutions = {}
    for item in args.resolve:
        name, separator, filename = item.partition('=')
        if not separator or policy_for(name) != 'managed' or name in resolutions:
            raise WorkflowError('Use each --resolve once as managed/path=reviewed-file')
        resolutions[name] = Path(filename).read_bytes()
    previous_paths = set(old['files']) | {name for name, item in legacy.items() if item.policy == 'managed'}
    for name in sorted(previous_paths - set(package)):
        conflicts.append({'path': name, 'reason': 'retirement unsupported; keep the source file until a reviewed retirement migration exists'})
    for name, item in sorted(package.items()):
        current = project.read(name)
        upstream = item.state.data
        desired = current
        if item.policy == 'seed':
            if current is None and args.command == 'install':
                data = autofill(project, upstream) if name == 'AGENTS.md' else upstream
                desired = FileState(data, item.state.mode)
        elif args.command == 'install':
            if current is None:
                desired = item.state
                records[name] = ownership(upstream, upstream)
            elif name in records:
                records[name] = ownership(decode(records[name]['base']), current.data)
            else:
                conflicts.append({'path': name, 'reason': 'unowned existing workflow; use update --legacy-source TRUSTED_OLD_PACKAGE'})
        else:
            record = old['files'].get(name)
            base = decode(record['base']) if record else legacy[name].state.data if name in legacy else None
            reason = None
            if current is None:
                if record:
                    reason = 'owned file is missing; restore it before updating'
                else:
                    desired = item.state
            elif base is None:
                reason = 'unowned file; supply the trusted old package with --legacy-source'
            else:
                result = merge(current.data, base, upstream)
                if result is None:
                    reason = 'overlapping text edits; review a resolution and pass --resolve PATH=FILE'
                else:
                    desired = FileState(result, current.mode)
            if reason:
                if name in resolutions and base is not None and current is not None:
                    desired = FileState(resolutions.pop(name), current.mode)
                    resolved.append(name)
                else:
                    conflicts.append({'path': name, 'reason': reason})
                    continue
            records[name] = ownership(upstream, desired.data)
        if desired != current:
            changes.append({'path': name, 'before': packed(current), 'after': packed(desired)})
            actions.append({'path': name, 'action': 'added' if current is None else 'updated'})
        else:
            actions.append({'path': name, 'action': 'skip (exists)' if args.command == 'install' else 'unchanged'})
    if resolutions:
        raise WorkflowError('--resolve only accepts actual text conflicts: ' + ', '.join(sorted(resolutions)))
    manifest = {'schema': 1, 'files': records, 'version': version_for(records)}
    new_state = FileState(json_bytes(manifest), old_state.mode if old_state else 0o600)
    if args.command == 'install' and old_state and not changes:
        new_state = old_state
    report = {'status': 'conflict' if conflicts else 'planned', 'version': manifest['version'], 'actions': actions, 'conflicts': conflicts, 'resolved': resolved,
              'unowned': sorted(name for name, item in package.items() if item.policy == 'managed' and name not in records)}
    journal = {'schema': 1, 'package_version': package_version(package), 'changes': changes,
               'manifest_before': packed(old_state), 'manifest_after': packed(new_state), 'resolved': resolved}
    return report, journal


def package_version(package):
    return version_for({name: ownership(item.state.data, item.state.data) for name, item in package.items() if item.policy == 'managed'})


def validate_journal(raw):
    if not isinstance(raw, dict) or set(raw) != {'schema', 'package_version', 'changes', 'manifest_before', 'manifest_after', 'resolved'} or type(raw['schema']) is not int or raw['schema'] != 1:
        raise WorkflowError('Malformed transaction journal')
    if not isinstance(raw['changes'], list) or not isinstance(raw['resolved'], list) or not isinstance(raw['package_version'], str):
        raise WorkflowError('Malformed transaction journal')
    before, after = unpack(raw['manifest_before']), unpack(raw['manifest_after'])
    if after is None:
        raise WorkflowError('Transaction has no final manifest')
    if before:
        validate_manifest(parse_json(before.data))
    manifest = validate_manifest(parse_json(after.data))
    seen = set()
    for change in raw['changes']:
        if not isinstance(change, dict) or set(change) != {'path', 'before', 'after'}:
            raise WorkflowError('Malformed transaction change')
        name = change['path']
        policy = policy_for(name)
        old, new = unpack(change['before']), unpack(change['after'])
        if name in seen or new is None or (policy == 'seed' and old is not None):
            raise WorkflowError(f'Invalid transaction target: {name}')
        if policy == 'managed' and (name not in manifest['files'] or manifest['files'][name]['installed_sha256'] != digest(new.data)):
            raise WorkflowError(f'Transaction disagrees with ownership: {name}')
        seen.add(name)
    if any(not isinstance(name, str) or name not in manifest['files'] or policy_for(name) != 'managed' for name in raw['resolved']):
        raise WorkflowError('Invalid transaction resolution record')
    return raw


def verify_transaction(project, journal, phase):
    conflicts = []
    for change in journal['changes']:
        current = project.read(change['path'])
        allowed = (unpack(change['after']),)
        if phase == 'resume':
            allowed += (unpack(change['before']),)
        if current not in allowed:
            conflicts.append(change['path'])
    current = project.read(MANIFEST)
    allowed = (unpack(journal['manifest_after']),)
    if phase != 'published':
        allowed += (unpack(journal['manifest_before']),)
    if current not in allowed:
        conflicts.append(MANIFEST)
    final = validate_manifest(parse_json(unpack(journal['manifest_after']).data))
    changed = {change['path'] for change in journal['changes']}
    for name, record in final['files'].items():
        if name not in changed:
            state = project.read(name)
            if state is None or digest(state.data) != record['installed_sha256']:
                conflicts.append(name)
    if conflicts:
        raise WorkflowError('Transaction verification failed (' + phase + '); journal retained. Preserve unexpected edits separately and restore the recorded before/after state before retrying: ' + ', '.join(conflicts))


def apply_transaction(project, journal, recovery=False):
    verify_transaction(project, journal, 'resume')
    if not recovery:
        project.write(JOURNAL, FileState(json_bytes(journal), 0o600))
    for change in journal['changes']:
        desired = unpack(change['after'])
        current = project.read(change['path'])
        if current == desired:
            continue
        if current != unpack(change['before']):
            raise WorkflowError(f'File changed during update: {change["path"]}; transaction retained for recovery')
        project.write(change['path'], desired)
    verify_transaction(project, journal, 'files-written')
    desired_manifest = unpack(journal['manifest_after'])
    if project.read(MANIFEST) != desired_manifest:
        project.write(MANIFEST, desired_manifest)
    verify_transaction(project, journal, 'published')
    project.remove_journal()


def run(args):
    if args.command == 'install' and (args.legacy_source or args.resolve):
        raise WorkflowError('--legacy-source and --resolve are update options')
    package = read_package(args.source)
    project = Project(args.project)
    with locked(project):
        if project.root.exists() and not project.root.is_dir():
            raise WorkflowError('Project root must be a directory')
        pending = project.read(JOURNAL)
        if pending:
            journal = validate_journal(parse_json(pending.data))
            if args.resolve or args.legacy_source:
                raise WorkflowError('Finish pending recovery without --resolve/--legacy-source first')
            if journal['package_version'] != package_version(package):
                raise WorkflowError('Pending transaction requires the same source package; restore that source and retry')
            verify_transaction(project, journal, 'resume')
            if not args.dry_run:
                apply_transaction(project, journal, recovery=True)
            return {'status': 'recovery-planned' if args.dry_run else 'recovered', 'version': parse_json(unpack(journal['manifest_after']).data)['version'], 'actions': [{'path': change['path'], 'action': 'recover'} for change in journal['changes']], 'conflicts': []}, 0
        report, journal = plan(project, package, args)
        if report['conflicts']:
            return report, 1
        if args.dry_run:
            return report, 0
        if journal['changes'] or journal['manifest_before'] != journal['manifest_after']:
            project.root.mkdir(exist_ok=True)
            apply_transaction(project, journal)
            report['status'] = 'installed' if args.command == 'install' else 'updated'
        else:
            report['status'] = 'unchanged'
        return report, 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('install', 'update'))
    parser.add_argument('project', help='Project root; its parent must already exist')
    parser.add_argument('--source', default=str(Path(__file__).resolve().parents[1]), help='Incoming workflow package root')
    parser.add_argument('--legacy-source', help='Trusted exact package used before ownership tracking')
    parser.add_argument('--resolve', action='append', default=[], metavar='PATH=FILE', help='Reviewed bytes for one actual text conflict')
    parser.add_argument('--dry-run', action='store_true', help='Preflight without writing project files or metadata')
    parser.add_argument('--json', action='store_true', help='Emit a machine-readable report')
    args = parser.parse_args()
    try:
        report, code = run(args)
    except (WorkflowError, OSError) as exc:
        report, code = {'status': 'error', 'error': str(exc)}, 1
    if args.json:
        print(json.dumps(report, sort_keys=True))
    elif code:
        print(json.dumps(report, indent=2), file=sys.stderr)
    else:
        for action in report.get('actions', []):
            print(f'{action["action"]}: {action["path"]}')
        print(f'{report["status"]}: workflow {report["version"]}')
        if report.get('unowned'):
            print('Existing unowned files preserved; explicit update needs a trusted --legacy-source.')
    return code


if __name__ == '__main__':
    sys.exit(main())
