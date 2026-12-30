![Fieldkit — one rulebook, any model](docs/banner.svg)

**Less AI slop. Smaller diffs. Answers you can check.**

[![License MIT](https://img.shields.io/badge/license-MIT-204943)](LICENSE)
[![Core 198 words](https://img.shields.io/badge/core-198_words-204943)](#choose-your-context)
[![Offline picker](https://img.shields.io/badge/rule_picker-offline-204943)](#quickstart)
[![Optional tools](https://img.shields.io/badge/Codex_tools-Linux_x86--64-946315)](#optional-codex-profile)

Fieldkit gives coding agents a short set of project instructions. It borrows
a few [Claude Code practices](https://code.claude.com/docs/en/best-practices)
you can use across models. Read the relevant code, make a focused change,
exercise the feature and say what remains uncertain.

**[Download the offline picker](../../releases/latest/download/fieldkit.html)** ·
[CLI](#terminal) · [Clients](#client-guide) · [Existing project](#existing-instructions) · [Codex profile](#optional-codex-profile)

## Quickstart

Open **fieldkit.html** from the latest release in your browser.
Pick your instruction filename and topics. Click **Download file** and move
the result into the project root, or **Copy prompt** into a chat.
The picker runs locally with no accounts, API keys or network calls.

![Offline picker with Core, Android and Design selected for CLAUDE.md](docs/picker.png)

Already have instructions? Keep your original file and follow
[the merge steps](#existing-instructions). You can also read the
[complete rules](AGENTS.md) directly.

## Terminal

The portable helper uses Python 3.9+ and its standard library. Clone
the repository using the URL from GitHub's **Code** menu.

```bash
read -r -p 'Fieldkit clone URL? ' repo
git clone "$repo" fieldkit
cd fieldkit
python3 scripts/rules.py prompt -f core
```

Choose one client and an existing project directory. This example writes
`AGENTS.md` with the core rules plus Android and design guidance.

```bash
project=/path/to/project
python3 scripts/rules.py opencode "$project" -f android -f design --dry-run
python3 scripts/rules.py opencode "$project" -f android -f design
python3 scripts/rules.py opencode "$project" -f android -f design --check
```

A plain export creates a file or reports an exact match. It refuses to
overwrite different text. For a one-off task, use `prompt` without a directory.

## Choose your context

Core covers scope, disagreement, evidence, privacy, tests and concise replies.
Use `-f core` by itself or repeat `-f` for the topics you want. Every selection
includes Core once. Omit `-f` to get the complete rulebook.

| Example | Flags | Words | UTF-8 bytes |
| --- | --- | ---: | ---: |
| Small fix | `-f core` | 198 | 1,319 |
| Web feature | `-f systems -f design` | 282 | 1,896 |
| Defensive review | `-f security` | 299 | 1,977 |
| Mobile interface | `-f android -f design` | 361 | 2,365 |
| All topics | none | 741 | 4,898 |

Other topics include `linux`, `games`, `media`, `files` and `research`.
The counts describe the exported text in this release. Core uses **73% fewer
words** than the full file. Actual token use depends on your model, client
and task. Instructions cannot change model weights or enforce OS permissions.

## Existing instructions

Make a backup or start with a clean working tree. Preview before applying.

```bash
python3 scripts/rules.py claude "$project" -f systems --merge --dry-run
python3 scripts/rules.py claude "$project" -f systems --merge
python3 scripts/rules.py claude "$project" -f systems --check
```

`--merge` adds one marked section. Run it with a different focus to update
that section. Keep your own edits outside the markers. An edited or ambiguous
block stops the update. `--check` exits nonzero on a mismatch without writing.

To remove just the managed section, run the following.

```bash
python3 scripts/rules.py claude "$project" --remove
```

A plain export has no markers. To undo one, remove only the file you created
after checking for later edits. [Details and recovery](docs/design.md)

## Client guide

| Tool | CLI choice | Destination |
| --- | --- | --- |
| [Codex CLI](https://developers.openai.com/codex/guides/agents-md/) | `codex` | `AGENTS.md` |
| [OpenCode](https://opencode.ai/docs/instructions) | `opencode` | `AGENTS.md` |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/context-files.md) | `hermes` | `AGENTS.md` |
| [Claude Code](https://code.claude.com/docs/en/memory) | `claude` | `CLAUDE.md` |
| [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) | `gemini` | `GEMINI.md` |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions) | `copilot` | `AGENTS.md` |
| [Cline](https://docs.cline.bot/customization/cline-rules) | `cline` | `AGENTS.md` |
| [Aider](https://aider.chat/docs/usage/conventions.html) | `aider` | `AGENTS.md`, then run `aider --read AGENTS.md` |
| Other [AGENTS.md](https://agents.md/) readers | `agents` | `AGENTS.md` |
| Any prompt box | `prompt` | Standard output |

Clients that share a filename need only one export. Choose the app hosting
the model. For [DeepSeek in Claude Code](https://api-docs.deepseek.com/quick_start/agent_integrations/claude_code/)
choose `claude`. For DeepSeek in OpenCode choose `opencode`.
For Asta or any app without a verified file convention, paste the prompt
where the app accepts custom instructions.

Start a new session in the project. Check for higher-priority instructions
like `AGENTS.override.md` or Hermes's `.hermes.md` if your rules aren't picked up.
The tests verify the files we generate. Each client controls how it loads them.

## What changes in practice?

![Example diff replacing logical OR with nullish coalescing so a zero timeout survives](docs/example.svg)

For this example, a useful answer says which line changed and which cases
passed. No new configuration library, generated dashboard or unsolicited rewrite.

| Habit | What to look for |
| --- | --- |
| Read less | Search for the failing symbol before reading whole files. |
| Make the smallest complete fix | Match the surrounding code and check affected callers. |
| Design for the product | Reuse its components and vocabulary. Skip decorative filler. |
| Keep evidence | Quote the failing assertion. Summarize repeated log lines. |
| Stay in scope | Ask before crossing another agent's private workspace. |

If a premise is wrong, the agent should explain why and offer a better approach.
If the evidence is incomplete, it should say what remains unknown.

### Checks by task

| Task | What to verify |
| --- | --- |
| Code and systems | Read callers first. Run the feature, exercise errors and review the diff. |
| Android | Check the target OS, ABI and screen. Test upgrades and inspect screenshots. |
| Debloating and cleanup | Show size, purpose, risks and recovery steps first. Wait for approval. |
| Linux | Check CPU compatibility and disk space. Back up system files before edits. |
| Security and forensics | Confirm scope, preserve originals and tie findings to evidence. |
| Design, games and media | Inspect real output, test controls and check playback on the target. |
| Documents and research | Reopen files, compare layout and verify claims against primary sources. |

## Check it

Run the offline export tests and generate the standalone HTML picker locally.

```bash
python3 scripts/test_rules.py
python3 scripts/rules.py picker > fieldkit.html
```

Then ask a new session in the target project, “Without tools, what are the
rules for noisy logs, failed tests and answer length?” Look for a summary
that preserves evidence, refuses to weaken tests and defaults to three lines.
Use a real task to compare diff size, test results and token usage with the
same model and settings.

## Optional Codex profile

The Linux installer adds RTK, Ponytail and Obscura to a separate Codex
home. Skip this section if you only want the portable rules. Other clients
do not inherit these hooks.

Use **Linux x86-64 with glibc 2.35+**, 512 MiB free on your home filesystem,
Bash, GNU core utilities, awk, grep, Git, curl, tar, gzip, Python 3.11+ and Node.js.
Install Codex CLI with plugin marketplace and hook support first. The reference
setup used Codex CLI 0.179.0 and Node.js 24. Downloads require GitHub access.

Each component reports free space and AVX2 availability. The published RTK
binary can crash on older CPUs. If you already have a compatible Apache-only
RTK 1.4.0 binary, use the alternative install command below.

```bash
./scripts/install -f core
./scripts/run python3 scripts/verify.py
./scripts/run
```

Select topics just like the portable helper. Omit the flags for the full rules.
Sign in to the new profile if prompted. In Codex, open `/hooks`, inspect RTK's
PreToolUse command and Ponytail's SessionStart, UserPromptSubmit and SubagentStart
hooks. Trust only the commands you reviewed. Start a fresh thread after approval.

Use the absolute path to `scripts/run` from another project to work there.
Running plain `codex` still selects your usual environment.

### Older CPUs

Instead of downloading RTK, supply an absolute path to a binary you trust.

```bash
RTK_OSS_BIN=/absolute/path/to/rtk ./scripts/install -f core
```

The installer checks the local binary's version and behavior. You must verify
its origin and license. No compiler or automatic source build is involved.
An unsuccessful CPU probe stops installation and cleans up the new profile.
A pre-existing profile blocks installation.

### Components

Approximate installed sizes from one test run, excluding prerequisites,
future sessions, backups and temporary downloads.

| Component | Role | Disk |
| --- | --- | ---: |
| [AGENTS.md](AGENTS.md) | Global working agreements inside this profile | 1.5–5.1 KiB |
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

### Codex verification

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
PASS RTK exact output
PASS Ponytail policy
PASS RTK privacy settings
PASS Obscura JavaScript
PASS Obscura DOM input and click
PASS Obscura PNG
```

The check sends a sample event to RTK and runs an inline JavaScript page.
The direct RTK command tests local history. For a live check, ask a trusted
Codex session to run plain `git status` in your checkout. Look for
`rtk git status` in the execution event. Savings vary and a restrictive
sandbox may prevent history writes.

### Why change the defaults?

Use ordinary Codex if its defaults already fit. This profile makes review
and cleanup habits portable, keeps long routine command output smaller and
lets you test pages without opening your personal browser. The trade-offs
are extra startup instructions, a separate sign-in and about 221 MiB of disk.

### Undo the Codex profile

Close Fieldkit sessions and run `./scripts/undo`. It moves the profile from
`$HOME/.local/share/codex-fieldkit` to a private backup and prints the path.
This preserves edits and history. Space stays allocated until you remove
the backup yourself. See [profile scope and recovery](docs/design.md).

## Credits

The template is [MIT licensed](LICENSE). Upstream software is fetched separately.

- [RTK](https://github.com/rtk-ai/rtk/tree/v1.4.0) · [Apache-2.0](https://github.com/rtk-ai/rtk/blob/v1.4.0/LICENSE) for the OSS edition. No pipeline engine or proxy.
- [Ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) · [MIT](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/LICENSE).
- [Obscura](https://github.com/h4ckf0r0day/obscura/tree/v0.3.0) · [Apache-2.0](https://github.com/h4ckf0r0day/obscura/blob/v0.3.0/LICENSE).

## Topics

[AI coding agents](https://github.com/topics/ai-coding-agents) ·
[AGENTS.md](https://github.com/topics/agents-md) ·
[Context engineering](https://github.com/topics/context-engineering) ·
[Token efficiency](https://github.com/topics/token-efficiency) ·
[Developer tools](https://github.com/topics/developer-tools)
