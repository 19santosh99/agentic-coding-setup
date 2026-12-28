# Install and update project workflows

Run these commands from a checkout of this repository. Python 3.8+ and a POSIX
system are required; Git is needed for three-way text merges. Use a canonical
project path (on macOS, `/private/tmp/example` rather than `/tmp/example`). The
project's parent directory must exist. Native Windows is not supported by this
installer.

```bash
./scripts/bootstrap.sh /absolute/path/to/project
python3 scripts/workflow.py update /absolute/path/to/project --dry-run --json
python3 scripts/workflow.py update /absolute/path/to/project
```

Install and update are distinct operations. Repeating an install preserves
existing content. Use update to adopt a different workflow version. Dry runs
perform the same preflight checks without writing project files or metadata.

After updating, review the resulting diff and rerun project checks. A successful
text merge does not establish semantic compatibility. Preserved custom prompts
can exceed the project's context budget even when the stock package passes.

## Ownership

The installer manages `prompts/*.md`, `.claude/agents/*.md`, `docs/workflow.md`,
`docs/skills-stacks.md`, `evals/rubric.md`, and `evals/README.md`. It records their
upstream content, installed hashes, and a content-derived version in
`.build-verify/manifest.json`. Keep this metadata with the project so future
updates retain their merge bases. Review it with the workflow changes.

`AGENTS.md`, `CLAUDE.md`, `LEDGER.md`, `.gitignore`, and `scripts/verify.sh` are
project-owned seeds. Install creates them only if absent. Update preserves
their bytes and modes, including ledger history and custom verification commands.
An existing ledger adopts the new contract section when the next task uses the
updated master prompt; updating files does not rewrite past task records.

Updates use a three-way merge against recorded upstream content. Non-overlapping
customizations survive. Overlapping changes stop the whole operation before any
project write. Review the local file, recorded base, and incoming file; save a
complete resolution separately, then name it explicitly:

```bash
python3 scripts/workflow.py update /absolute/path/to/project \
  --resolve prompts/00-master-prompt.md=/absolute/path/to/reviewed-master.md
```

Repeat `--resolve` for each reported text conflict. The resolution remains a local
customization against the new upstream base. There is no blanket overwrite flag.
Deleting managed files from a package requires a separate reviewed retirement
migration; this updater stops instead of deleting them.

## Copies installed before ownership tracking

Legacy bootstrap did not record versions. An existing file is therefore unowned,
even if its name matches. Install stops and directs you to an explicit migration.
Provide a trusted old package as the merge base:

```bash
python3 scripts/workflow.py update /absolute/path/to/project \
  --legacy-source /absolute/path/to/old-package --dry-run --json
python3 scripts/workflow.py update /absolute/path/to/project \
  --legacy-source /absolute/path/to/old-package
```

Confirm the old package against the project's history. The updater cannot infer
which version was installed. If the exact version was not recorded, review the
chosen base and resulting diff explicitly. Resolve overlapping edits with the
same per-file option. Missing legacy destinations are added; existing seed files
are preserved. Once ownership is recorded, omit `--legacy-source`.

## Interrupted updates

Run updates while agents are idle. A parent-directory lock prevents concurrent
updaters, including updaters for sibling projects. It does not lock editors or
agent processes. A pending `.build-verify/transaction.json` means the files may
be between versions; do not use that workflow yet.

Retry with the same source package, without `--legacy-source` or `--resolve`.
The journal retains reviewed resolution bytes. The updater checks the recorded
before/after states, finishes file replacements, publishes the manifest last,
and removes the journal. Unexpected edits stop recovery. Save those edits
separately, restore the affected file to its recorded before or after state,
then retry and reapply your edits. Do not delete the journal to bypass recovery.

Individual replacements are atomic; the entire multi-file update is recoverable,
not simultaneously visible. A dry run can also inspect a pending recovery.
The updater does not commit, push, install skills, change global agent settings,
or activate a native plugin.
