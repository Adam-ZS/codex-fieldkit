![Codex Fieldkit](docs/banner.svg)

**Make Codex feel more like Claude Code. Cut down on AI slop.**

[![License MIT](https://img.shields.io/badge/license-MIT-204943)](LICENSE)
[![Works with Codex CLI](https://img.shields.io/badge/works_with-Codex_CLI-204943)](https://github.com/openai/codex)

Fieldkit is a Claude Code–inspired profile for Codex CLI on Linux.
It asks Codex to read your code first, follow your conventions and make the smallest change that solves the problem.
Ask for a one-line fix and the goal is a one-line diff, with a relevant check and no surprise refactor.
The profile also tells Codex to skip boilerplate, avoid generic UI styling and say exactly what it tested.

## Quickstart

Use **Linux x86-64 with glibc 2.35+**, 512 MiB free on your home filesystem,
Bash, GNU core utilities, awk, grep, Git, curl, tar, gzip, Python 3.11+ and Node.js.
Install Codex CLI with plugin marketplace and hook support first. The reference
setup used Codex CLI 0.179.0 and Node.js 24. Downloads require GitHub access.

Each component reports free space and AVX2 availability. The published RTK
binary can crash on older CPUs. If you already have a compatible Apache-only
RTK 1.4.0 binary, use the alternative install command below.

```bash
read -r -p 'Repository clone URL? ' repo
git clone "$repo" codex-fieldkit
cd codex-fieldkit
./scripts/install
./scripts/run python3 scripts/verify.py
./scripts/run
```

Sign in to the new profile if prompted. In Codex, open `/hooks`, inspect RTK's
PreToolUse command and Ponytail's SessionStart, UserPromptSubmit and SubagentStart
hooks. Trust only the commands you reviewed. Start a fresh thread after approval.

Use the absolute path to `scripts/run` from another project to work there.
Running plain `codex` still selects your usual environment.

### Older CPUs

Instead of `./scripts/install`, supply an absolute path to a binary you trust.

```bash
RTK_OSS_BIN=/absolute/path/to/rtk ./scripts/install
```

The installer checks the local binary's version and behavior. You must verify
its origin and license. No compiler or automatic source build is involved.
An unsuccessful CPU probe stops installation and cleans up the new profile.
A pre-existing profile blocks installation.

## Components

Approximate installed sizes from one test run, excluding prerequisites,
future sessions, backups and temporary downloads.

| Component | Role | Disk |
| --- | --- | ---: |
| [AGENTS.md](AGENTS.md) | Global working agreements inside this profile | 2.4 KiB |
| RTK OSS 1.4.0 | Condenses supported commands and provides an exact-output bypass | 14 MiB |
| Ponytail 5.4.0 | Guides code changes toward existing tools and small diffs | 55 MiB including marketplace cache |
| Obscura 0.3.0 | JavaScript and screenshots with rendering enabled and stealth disabled | 151 MiB including worker |

```mermaid
flowchart LR
  subgraph kit["Fieldkit profile"]
    A["Global AGENTS.md"] --> R["RTK hook"] --> P["Ponytail"] --> B["Obscura browser"]
  end
  subgraph other["Separate agent"]
    C["Private configuration and workspace"]
  end
  A -. "Ask before access" .-> C
```

The diagram groups the components. Ponytail provides session guidance, RTK
runs before shell tools, and the browser runs only on request. The boundary
is a working agreement. OS permissions still apply.

## Verification

```bash
./scripts/run python3 scripts/verify.py
./scripts/run rtk ls scripts
./scripts/run rtk gain --history
```

Expected excerpts from the local checks, which need no account or API key.

```text
PASS global rules and RTK reference
PASS RTK registered
PASS RTK rewrite
PASS Ponytail policy
PASS RTK privacy settings
PASS Obscura JavaScript
PASS Obscura PNG
```

The check sends a sample event to RTK and runs an inline JavaScript page.
The direct RTK command tests local history. For a live check, ask a trusted
Codex session to run plain `git status` in your checkout. Look for
`rtk git status` in the execution event. Savings vary and a restrictive
sandbox may prevent history writes.

## Why change the defaults?

Use ordinary Codex if its defaults already fit. This profile makes review
and cleanup habits portable, keeps long routine command output smaller and
lets you test pages without opening your personal browser. The trade-offs
are extra startup instructions, a separate sign-in and about 221 MiB of disk.

## Undo

Close Fieldkit sessions and run `./scripts/undo`. It moves the profile from
`$HOME/.local/share/codex-fieldkit` to a private backup and prints the path.
This preserves edits and history. Space stays allocated until you remove
the backup yourself. See [profile scope and recovery](docs/design.md).

## Credits

The template is [MIT licensed](LICENSE). Upstream software is fetched separately.

- [RTK](https://github.com/rtk-ai/rtk/tree/v1.4.0) · [Apache-2.0](https://github.com/rtk-ai/rtk/blob/v1.4.0/LICENSE) for the OSS edition. No pipeline engine or proxy.
- [Ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) · [MIT](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/LICENSE).
- [Obscura](https://github.com/h4ckf0r0day/obscura/tree/v0.3.0) · [Apache-2.0](https://github.com/h4ckf0r0day/obscura/blob/v0.3.0/LICENSE).
