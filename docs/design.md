# What each part owns

## Shared habits

The picker and CLI use the same Markdown headings in `AGENTS.md`. Core always
comes first. Selected topics follow in source order, regardless of click order.
Only the selected project changes. The rules work as plain prompt text too.
They ask the agent to narrow searches, reuse evidence and match existing design.
They cannot enforce a token budget, change a model or install tools.

The optional Linux installer copies the selected rules into a dedicated Codex profile
and adds RTK and Obscura instructions there. If you already use that profile,
skip the project copy unless teammates also need it. Keep private paths out of
public commits.

A good completion report names the change, the check and the remaining gap.
For example, “Fixed the parser. All 12 parser tests passed. The integration
suite needs a database and was not run.” A passing smoke test covers only what
it exercised.

## Editing an existing project

For a plain export, Fieldkit creates a new file exclusively. If the file already
exists, only an exact match with equivalent line endings counts as current.
A merge works on UTF-8 text. It stores a checksum of the inserted text between
HTML comment markers and preserves the rest of the file. No global registry,
credentials or copies of your project text are needed.

An update writes a temporary file alongside the original and replaces it after
checking for changes. File mode is retained. Filesystem-specific metadata such
as extended attributes may change. Keep a backup, avoid concurrent edits and
review the diff. Symlinked and hard-linked instruction files are refused.
An edited block must be reconciled by hand. The checksum detects accidental
edits, and does not authenticate files from other people.

Use `--remove` only for merged sections. It retains the surrounding bytes, so
a file created by merging into an empty project remains empty. A plain export
is never removed by this command.

## Optional Codex profile

### Output and decisions

Ponytail supplies coding guidance at session start and tracks its mode on
prompts. RTK can rewrite a supported shell command just before execution.
For example, `git status` becomes `rtk git status`. Inspect the original output
with `rtk bypass git status` when exact lines matter. Savings vary with the task.
Ponytail adds startup text even when a short session needs no tools.

RTK telemetry and raw output recall are disabled. Local statistics may contain
command text and paths. Keep secrets out of arguments. A workspace sandbox
can block writes to history even when filtering works. Fieldkit leaves sandbox
permissions unchanged.

### Browser

Obscura runs on demand. Verification executes JavaScript on inline pages,
tests DOM input and a click, and checks the PNG signature. It does not verify
every font, login flow or website. If a site fails, report the failure and suggest Chromium. The template
does not install Chromium.

### Separation and undo

`scripts/run` sets PATH, CODEX_HOME and XDG config/data directories for the
launched process and its children. This also changes where other child tools
look for settings. Login shells are disabled in the profile to keep PATH intact.
The shell that launched Fieldkit keeps its original settings.

The rules ask before crossing another agent's boundary. Processes still inherit
the user's file permissions and environment, including any exported credentials.
Use separate OS accounts or a sandbox when you need enforced isolation. Review
hook commands and their sources before trusting them.

Undo moves the whole profile, including credentials, history and local edits,
into a private backup. Keep it out of source control. To reactivate, close all
profile sessions and move the saved `profile` directory back to its original
location only if that location is vacant. The absolute RTK reference relies on
that path. Discard the backup only after reviewing what it contains.
