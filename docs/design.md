# What each part owns

## Shared habits

The installer copies `AGENTS.md` into the profile's `CODEX_HOME`. Edit that copy to
change the profile across projects. The template in this checkout also applies
as project guidance when you work here. Replace `<workspace>` with your project
path if you want a fixed scope. Keep private paths out of public commits.

A good completion report names the change, the check and the remaining gap.
For example, “Fixed the parser. All 12 parser tests passed. The integration
suite needs a database and was not run.” A passing smoke test covers only what
it exercised.

## Output and decisions

Ponytail supplies coding guidance at session start and tracks its mode on
prompts. RTK can rewrite a supported shell command just before execution.
For example, `git status` becomes `rtk git status`. Inspect the original output
with `rtk bypass git status` when exact lines matter. Savings vary with the task.
Ponytail adds startup text even when a short session needs no tools.

RTK telemetry and raw output recall are disabled. Local statistics may contain
command text and paths. Keep secrets out of arguments. A workspace sandbox
can block writes to history even when filtering works. Fieldkit leaves sandbox
permissions unchanged.

## Browser

Obscura runs on demand. Verification uses an inline page, executes JavaScript
and checks the PNG signature. It does not verify every font, login flow or
website. If a site fails, report the failure and suggest Chromium. The template
does not install Chromium.

## Separation and undo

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
