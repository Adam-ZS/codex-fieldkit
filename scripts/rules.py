"""Pick project instructions, print a prompt or build the offline picker."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
FILES = dict.fromkeys(
    ("agents", "codex", "opencode", "hermes", "copilot", "cline", "aider"), "AGENTS.md"
)
FILES.update(claude="CLAUDE.md", gemini="GEMINI.md")
START = b"<!-- fieldkit:start "
END = b"<!-- fieldkit:end -->"


def sections():
    full = (ROOT / "AGENTS.md").read_bytes().replace(b"\r\n", b"\n")
    pieces = re.split(rb"(?m)(?=^## )", full)
    result = {"core": pieces[0] + pieces[1]}
    for piece in pieces[2:]:
        name = piece.splitlines()[0][3:].decode().lower()
        result[name] = piece
    return result


def picker(parts):
    template = (ROOT / "scripts/picker.html.in").read_text(encoding="utf-8")
    data = {k: v.decode().replace("\r\n", "\n") for k, v in parts.items()}
    safe = json.dumps(data).replace("<", "\\u003c")
    return template.replace("__FIELDKIT_RULES__", safe).encode()


def digest(body):
    return hashlib.sha256(body.replace(b"\r\n", b"\n")).hexdigest().encode()


def plan(old, rules, merge, remove):
    """Two leading blank lines belong to the block. Leave surrounding bytes alone."""
    newline = b"\r\n" if b"\r\n" in old else b"\n"
    if old:
        if b"\0" in old:
            raise ValueError("Expected a UTF-8 Markdown file.")
        old.decode("utf-8")
        rules = rules.replace(b"\r\n", b"\n").replace(b"\n", newline)
    prefix = newline * 2 + START
    block = prefix + digest(rules) + b" -->" + newline + rules + END + newline
    if b"<!-- fieldkit:" in old:
        before, marker, tail = old.partition(prefix)
        tag, sep, contents = tail.partition(b" -->" + newline)
        body, end, after = contents.partition(END + newline)
        if not (marker and sep and end and old.count(b"<!-- fieldkit:") == 2
                and tag == digest(body)):
            raise ValueError("Edited or ambiguous Fieldkit block. Review it manually.")
        if remove:
            return before + after
        if body != rules and not merge:
            raise ValueError("Different rule selection. Preview with --merge --dry-run.")
        return before + block + after
    if remove:
        raise ValueError("No managed Fieldkit block to remove.")
    if old == rules:
        return old
    if merge:
        if b"# Fieldkit" in old:
            raise ValueError("Existing Fieldkit text found. Review it manually.")
        return old + block
    raise ValueError("Existing file preserved. Use --merge --dry-run to preview an addition.")


def save(path, old, new):
    if old is None:
        with path.open("xb") as out:
            out.write(new)
        return
    # Keep the original intact until a complete replacement is ready.
    out = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    temp = Path(out.name)
    try:
        with out:
            out.write(new)
        if path.is_symlink() or path.read_bytes() != old:
            raise ValueError("File changed during update. Retry after reviewing it.")
        temp.chmod(stat.S_IMODE(path.stat().st_mode))
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def main():
    parts = sections()
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("client", choices=[*FILES, "prompt", "picker"])
    parser.add_argument("project", nargs="?", type=Path, help="existing project directory")
    parser.add_argument("-f", "--focus", choices=parts, action="append",
                        help="include Core plus each selected topic (default: all)")
    parser.add_argument("--dry-run", action="store_true", help="preview without writing")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--check", action="store_true", help="fail if rules differ")
    action.add_argument("--merge", action="store_true", help="add or update a managed block")
    action.add_argument("--remove", action="store_true", help="remove an unedited managed block")
    args = parser.parse_args()
    if (args.check and args.dry_run) or (args.remove and args.focus):
        parser.error("use --check without --dry-run and --remove without --focus")
    rules = b"".join(v for k, v in parts.items()
                     if not args.focus or k == "core" or k in args.focus).rstrip() + b"\n"
    if args.client in ("prompt", "picker"):
        if args.project or args.check or args.dry_run or args.merge or args.remove:
            parser.error("stdout commands take no directory or file actions")
        if args.client == "picker" and args.focus:
            parser.error("choose topics in the picker")
        sys.stdout.buffer.write(rules if args.client == "prompt" else picker(parts))
        return
    if args.project is None or not args.project.is_dir():
        parser.error("provide an existing project directory")
    target = args.project / FILES[args.client]
    if target.is_symlink() or (target.exists() and not target.is_file()):
        parser.error(f"refusing a symlink or special file at {target}")
    old = target.read_bytes() if target.exists() else None
    if old is not None and target.stat().st_nlink > 1:
        raise ValueError("Refusing a hard-linked target.")
    if old is None and args.check:
        raise ValueError(f"Missing {target}")
    if old is None and not (args.merge or args.remove):
        new = rules
    else:
        new = plan(old or b"", rules, args.merge, args.remove)
    if old == new:
        print(f"Already current: {target}")
        return
    if args.check:
        raise ValueError(f"Rules differ in {target}")
    if args.dry_run:
        print(f"{target} | {len(old or b'')} -> {len(new)} bytes")
        if not args.remove:
            print(rules.decode(), end="")
        return
    save(target, old, new)
    print(f"{'Created' if old is None else 'Updated'} {target}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
