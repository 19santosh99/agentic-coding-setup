import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).resolve().parents[1] / 'scripts/workflow.py'
BOOTSTRAP = CLI.with_name('bootstrap.sh')
V1 = 'heading\n\nupstream one\n\nmiddle\n\nlocal one\n'
V2 = V1.replace('upstream one', 'upstream two')


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.source = self.root / 'package'
        self.project = self.root / 'project'
        self.project.mkdir()
        self.package(self.source)

    def package(self, path):
        files = {
            'prompts/main.md': V1, 'prompts/other.md': V1,
            'templates/.claude/agents/worker.md': V1,
            'docs/workflow.md': V1, 'docs/skills-stacks.md': V1,
            'evals/rubric.md': V1, 'evals/README.md': V1,
            'templates/AGENTS.md': 'Stack: {{language/framework/db}} · Package manager: {{…}}\n- Test (unit): `{{…}}`\n',
            'templates/CLAUDE.md': 'project instructions\n',
            'templates/LEDGER.md': 'history\n', 'templates/.gitignore': '*.tmp\n',
            'scripts/verify.sh': '#!/bin/sh\necho verification\n',
        }
        for name, text in files.items():
            file = path / name
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(text)

    def cli(self, command='install', expected=0, extra=(), source=None, wrapper=None):
        args = [str(CLI), command, str(self.project), '--source', str(source or self.source), '--json', *extra]
        result = subprocess.run([sys.executable, *(wrapper or []), *args], text=True, capture_output=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return json.loads(result.stdout) if not wrapper else result

    def snapshot(self):
        return {str(p.relative_to(self.project)): (p.read_bytes(), p.stat().st_mode & 0o777)
                for p in self.project.rglob('*') if p.is_file() and not p.is_symlink()}

    def change_upstream(self, value=V2):
        for file in self.source.rglob('*.md'):
            if file.read_text().startswith('heading\n'):
                file.write_text(value)

    def test_fresh_install_autofill_and_idempotence(self):
        (self.project / 'package.json').write_text('{}')
        self.cli()
        self.assertIn('Node.js / JavaScript', (self.project / 'AGENTS.md').read_text())
        self.assertIn('npm test', (self.project / 'AGENTS.md').read_text())
        self.assertTrue((self.project / 'scripts/verify.sh').stat().st_mode & 0o111)
        self.assertEqual((self.project / 'prompts/main.md').read_text(), V1)
        before = self.snapshot()
        self.cli()
        self.cli('update')
        self.assertEqual(before, self.snapshot())

    def test_install_preserves_existing_bytes_and_modes(self):
        for name in ['AGENTS.md', 'CLAUDE.md', 'LEDGER.md', '.gitignore', 'scripts/verify.sh', 'prompts/main.md']:
            file = self.project / name
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text('my existing project\n')
            file.chmod(0o600)
        before = self.snapshot()
        self.cli(expected=1)
        self.assertEqual(before, self.snapshot())
        for name, state in before.items():
            self.assertEqual(self.snapshot()[name], state)
        self.cli('update', expected=1)

    def test_update_changes_owned_and_preserves_project_files(self):
        self.cli()
        for name in ['AGENTS.md', 'CLAUDE.md', 'LEDGER.md', '.gitignore', 'scripts/verify.sh']:
            (self.project / name).write_text('custom commands and task history\n')
            (self.project / name).chmod(0o600)
        before = self.snapshot()
        self.change_upstream()
        self.cli('update')
        self.assertEqual((self.project / 'prompts/main.md').read_text(), V2)
        for name in ['AGENTS.md', 'CLAUDE.md', 'LEDGER.md', '.gitignore', 'scripts/verify.sh']:
            self.assertEqual(before[name], self.snapshot()[name])

    def test_dry_run_never_writes_and_reports_version(self):
        before = self.snapshot()
        plan = self.cli(extra=['--dry-run'])
        self.assertEqual(before, self.snapshot())
        self.assertIn('version', plan)
        self.cli()
        before = self.snapshot()
        self.change_upstream()
        self.cli('update', extra=['--dry-run'])
        self.assertEqual(before, self.snapshot())

    def test_three_way_nonoverlap_and_overlap_preflight(self):
        self.cli()
        file = self.project / 'prompts/main.md'
        file.write_text(V1.replace('local one', 'local custom'))
        self.change_upstream()
        self.cli('update')
        self.assertEqual(file.read_text(), V2.replace('local one', 'local custom'))
        file.write_text(V2.replace('upstream two', 'local overlapping'))
        self.change_upstream(V2.replace('upstream two', 'upstream three'))
        before = self.snapshot()
        report = self.cli('update', expected=1)
        self.assertIn('prompts/main.md', json.dumps(report['conflicts']))
        self.assertEqual(before, self.snapshot())

    def test_reviewed_resolution_survives_next_update(self):
        self.cli()
        file = self.project / 'prompts/main.md'
        file.write_text(V1.replace('upstream one', 'local reviewed'))
        self.change_upstream()
        resolution = self.root / 'resolution.md'
        resolution.write_text(V2.replace('upstream two', 'local reviewed'))
        self.cli('update', extra=['--resolve', f'prompts/main.md={resolution}'])
        self.change_upstream(V2.replace('local one', 'new upstream footer'))
        self.cli('update')
        self.assertEqual(file.read_text(), V2.replace('upstream two', 'local reviewed').replace('local one', 'new upstream footer'))
        before = self.snapshot()
        self.cli('update', expected=1, extra=['--resolve', f'docs/workflow.md={resolution}'])
        self.assertEqual(before, self.snapshot())

    def test_explicit_legacy_base_required(self):
        self.cli()
        shutil.rmtree(self.project / '.build-verify')
        legacy = self.root / 'legacy'
        shutil.copytree(self.source, legacy)
        file = self.project / 'prompts/main.md'
        file.write_text(V1.replace('local one', 'old customization'))
        self.change_upstream()
        before = self.snapshot()
        self.cli('update', expected=1)
        self.assertEqual(before, self.snapshot())
        self.cli('update', extra=['--legacy-source', str(legacy)])
        self.assertEqual(file.read_text(), V2.replace('local one', 'old customization'))

    def test_removed_upstream_file_blocks_without_deletion(self):
        self.cli()
        (self.source / 'prompts/main.md').unlink()
        before = self.snapshot()
        self.cli('update', expected=1)
        self.assertEqual(before, self.snapshot())

    def interrupt_update(self, writes, extra=()):
        script = '''import os, runpy, sys
original = os.replace
count = 0
limit = int(sys.argv[1])
def replace(src, dst, *args, **kwargs):
    global count
    original(src, dst, *args, **kwargs)
    if str(dst).endswith('.md'):
        count += 1
        if count == limit: os._exit(93)
os.replace = replace
sys.argv = sys.argv[2:]
runpy.run_path(sys.argv[0], run_name='__main__')
'''
        return self.cli('update', expected=93, extra=extra, wrapper=['-c', script, str(writes)])

    def test_interrupted_writes_recover_and_rerun(self):
        for count in (1, 3, 7):
            with self.subTest(writes=count):
                shutil.rmtree(self.project)
                self.project.mkdir()
                self.package(self.source)
                self.cli()
                self.change_upstream()
                self.interrupt_update(count)
                self.cli('update')
                self.assertEqual((self.project / 'prompts/main.md').read_text(), V2)
                self.assertEqual((self.project / 'docs/workflow.md').read_text(), V2)
                before = self.snapshot()
                self.cli('update')
                self.assertEqual(before, self.snapshot())

    def test_recovery_preserves_unexpected_edits(self):
        self.cli()
        self.change_upstream()
        self.interrupt_update(1)
        file = self.project / 'docs/skills-stacks.md'
        file.write_text('an edit made after interruption\n')
        before = self.snapshot()
        self.cli('update', expected=1)
        self.assertEqual(before, self.snapshot())
        self.assertEqual(file.read_text(), 'an edit made after interruption\n')

    def test_symlink_boundaries_and_malformed_manifest(self):
        outside = self.root / 'outside'
        outside.mkdir()
        (self.project / 'prompts').symlink_to(outside, target_is_directory=True)
        self.cli(expected=1)
        self.assertEqual(list(outside.iterdir()), [])
        (self.project / 'prompts').unlink()
        self.cli()
        manifest = self.project / '.build-verify/manifest.json'
        manifest.write_text('{bad json')
        before = self.snapshot()
        self.cli('update', expected=1)
        self.assertEqual(before, self.snapshot())

    def test_manifest_traversal_and_destination_symlink_are_rejected(self):
        self.cli()
        manifest = self.project / '.build-verify/manifest.json'
        document = json.loads(manifest.read_text())
        document['files']['../outside.md'] = next(iter(document['files'].values()))
        manifest.write_text(json.dumps(document))
        before = self.snapshot()
        self.cli('update', expected=1)
        self.assertEqual(before, self.snapshot())
        self.assertFalse((self.root / 'outside.md').exists())
        del document['files']['../outside.md']
        manifest.write_text(json.dumps(document))
        target = self.project / 'prompts/main.md'
        target.unlink()
        outside = self.root / 'outside.md'
        outside.write_text('outside')
        target.symlink_to(outside)
        self.cli('update', expected=1)
        self.assertEqual(outside.read_text(), 'outside')


    def test_bootstrap_compatibility_and_customized_rerun(self):
        result = subprocess.run(['bash', str(BOOTSTRAP), str(self.project), '--source', str(self.source)], text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        (self.project / 'prompts/main.md').write_text('custom after initial install\n')
        before = self.snapshot()
        result = subprocess.run(['bash', str(BOOTSTRAP), str(self.project), '--source', str(self.source)], text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('skip (exists): AGENTS.md', result.stdout)
        self.assertEqual(before, self.snapshot())

    def test_concurrent_operation_fails_busy_then_retry_succeeds(self):
        import fcntl
        fd = os.open(self.project.parent, os.O_RDONLY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            before = self.snapshot()
            result = self.cli(expected=1)
            self.assertIn('Busy', result['error'])
            self.assertEqual(before, self.snapshot())
        finally:
            os.close(fd)
        self.cli()

    def test_new_project_dry_run_and_install(self):
        self.project.rmdir()
        self.cli(extra=['--dry-run'])
        self.assertFalse(self.project.exists())
        self.cli()
        self.assertTrue((self.project / 'prompts/main.md').is_file())

    def test_legacy_source_removal_is_not_silently_adopted(self):
        self.cli()
        shutil.rmtree(self.project / '.build-verify')
        legacy = self.root / 'legacy'
        shutil.copytree(self.source, legacy)
        (self.source / 'prompts/main.md').unlink()
        before = self.snapshot()
        self.cli('update', expected=1, extra=['--legacy-source', str(legacy)])
        self.assertEqual(before, self.snapshot())

    def test_journal_cannot_write_project_seeds_or_outside_root(self):
        self.cli()
        self.change_upstream()
        self.interrupt_update(1)
        journal = self.project / '.build-verify/transaction.json'
        original = json.loads(journal.read_text())
        for name in ('LEDGER.md', '../outside.md', '.build-verify/other.json'):
            document = json.loads(json.dumps(original))
            document['changes'][0]['path'] = name
            journal.write_text(json.dumps(document))
            before = self.snapshot()
            self.cli('update', expected=1)
            self.assertEqual(before, self.snapshot())
            self.assertFalse((self.root / 'outside.md').exists())

    def test_pending_recovery_dry_run_and_source_mismatch(self):
        self.cli()
        self.change_upstream()
        self.interrupt_update(3)
        before = self.snapshot()
        self.cli('update', extra=['--dry-run'])
        self.assertEqual(before, self.snapshot())
        self.change_upstream(V2.replace('heading', 'new heading'))
        self.cli('update', expected=1)
        self.assertEqual(before, self.snapshot())

    def test_corrupt_base_and_duplicate_metadata_are_rejected(self):
        self.cli()
        manifest = self.project / '.build-verify/manifest.json'
        document = json.loads(manifest.read_text())
        document['files']['prompts/main.md']['base'] = 'not base64'
        manifest.write_text(json.dumps(document))
        self.cli('update', expected=1)
        manifest.write_text('{"schema": 1, "schema": 1, "files": {}}')
        self.cli('update', expected=1)



    def test_symlinked_root_ancestor_rejected(self):
        alias = self.root / 'alias'
        alias.symlink_to(self.project, target_is_directory=True)
        self.project = alias / 'nested-project'
        self.cli(expected=1)
        self.assertFalse((alias / 'nested-project').exists())

    def test_install_new_file_after_local_customization(self):
        self.cli()
        target = self.project / 'prompts/main.md'
        target.write_text('custom bytes\n')
        (self.source / 'prompts/new.md').write_text('new managed file\n')
        before = self.snapshot()
        self.cli(expected=1)
        self.assertEqual(before, self.snapshot())
        self.cli('update')
        self.assertEqual(target.read_text(), 'custom bytes\n')
        self.assertEqual((self.project / 'prompts/new.md').read_text(), 'new managed file\n')



    def test_recovery_of_resolution_that_keeps_current_bytes(self):
        self.cli()
        target = self.project / 'prompts/main.md'
        target.write_text(V1.replace('upstream one', 'reviewed local edit'))
        resolution = self.root / 'resolution.md'
        resolution.write_bytes(target.read_bytes())
        self.change_upstream()
        self.interrupt_update(1, extra=['--resolve', f'prompts/main.md={resolution}'])
        self.cli('update')
        self.assertEqual(target.read_bytes(), resolution.read_bytes())



    def test_interruption_at_journal_and_manifest_publication(self):
        for publication in ('transaction.json', 'manifest.json'):
            with self.subTest(publication=publication):
                shutil.rmtree(self.project)
                self.project.mkdir()
                self.package(self.source)
                self.cli()
                self.change_upstream()
                script = """import os, runpy, sys
original = os.replace
publication = sys.argv[1]
def replace(src, dst, *args, **kwargs):
    original(src, dst, *args, **kwargs)
    if str(dst) == publication: os._exit(93)
os.replace = replace
sys.argv = sys.argv[2:]
runpy.run_path(sys.argv[0], run_name='__main__')
"""
                self.cli('update', expected=93, wrapper=['-c', script, publication])
                self.cli('update')
                self.assertEqual((self.project / 'prompts/main.md').read_text(), V2)
                self.assertFalse((self.project / '.build-verify/transaction.json').exists())



    def test_install_with_new_version_requires_explicit_update(self):
        self.cli()
        before = self.snapshot()
        self.change_upstream()
        report = self.cli(expected=1)
        self.assertIn('update', json.dumps(report))
        self.assertEqual(before, self.snapshot())
        self.cli('update')
        self.assertEqual((self.project / 'prompts/main.md').read_text(), V2)

    def test_legacy_install_refusal_leaves_migration_available(self):
        target = self.project / 'prompts/main.md'
        target.parent.mkdir()
        target.write_text(V1.replace('local one', 'legacy custom'))
        legacy = self.root / 'legacy'
        shutil.copytree(self.source, legacy)
        self.change_upstream()
        before = self.snapshot()
        self.cli(expected=1)
        self.assertEqual(before, self.snapshot())
        self.assertFalse((self.project / '.build-verify').exists())
        self.cli('update', extra=['--legacy-source', str(legacy)])
        self.assertEqual(target.read_text(), V2.replace('local one', 'legacy custom'))
        self.assertEqual((self.project / 'docs/workflow.md').read_text(), V2)



    def test_reverted_applied_bytes_never_publish_success(self):
        for trigger, reverted in (
                ('other.md', 'docs/workflow.md'),
                ('manifest.json', 'docs/workflow.md'),
                ('manifest.json', '.build-verify/manifest.json')):
            with self.subTest(trigger=trigger, reverted=reverted):
                shutil.rmtree(self.project)
                self.project.mkdir()
                self.package(self.source)
                self.cli()
                old_version = json.loads((self.project / '.build-verify/manifest.json').read_text())['version']
                self.change_upstream()
                script = """import os, pathlib, runpy, sys
original = os.replace
trigger, target = sys.argv[1], pathlib.Path(sys.argv[2])
before = target.read_bytes()
def replace(src, dst, *args, **kwargs):
    original(src, dst, *args, **kwargs)
    if str(dst) == trigger: target.write_bytes(before)
os.replace = replace
sys.argv = sys.argv[3:]
runpy.run_path(sys.argv[0], run_name='__main__')
"""
                result = self.cli('update', expected=1, wrapper=['-c', script, trigger, str(self.project / reverted)])
                self.assertEqual(json.loads(result.stdout)['status'], 'error')
                self.assertTrue((self.project / '.build-verify/transaction.json').exists())
                self.cli('update')
                self.assertEqual((self.project / 'docs/workflow.md').read_text(), V2)
                self.assertNotEqual(json.loads((self.project / '.build-verify/manifest.json').read_text())['version'], old_version)
                self.assertFalse((self.project / '.build-verify/transaction.json').exists())


if __name__ == '__main__':
    unittest.main()
