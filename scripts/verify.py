"""Run with scripts/run python3 scripts/verify.py. No API key required."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import tomllib

home = Path(os.environ["CODEX_HOME"])
root = home.parent


def require(ok, label):
    if not ok:
        raise SystemExit("FAIL " + label)
    print("PASS " + label, flush=True)


def run(*args, stdin=""):
    return subprocess.run(args, input=stdin, text=True, check=True,
                          stdout=subprocess.PIPE, timeout=30).stdout.strip()


for tool in ("rtk", "obscura", "obscura-worker"):
    require(shutil.which(tool) == str(root / "bin" / tool), tool + " path")

require(run("rtk", "--version") == "rtk 1.4.0", "RTK version")
require(run("obscura", "--version") == "obscura 0.3.0", "Obscura version")
rules = (home / "AGENTS.md").read_text()
require(f"@{home / 'RTK.md'}" in rules.splitlines() and
        "another agent's private workspace" in rules and
        "rtk bypass" in rules and "Obscura" in rules and
        (home / "RTK.md").is_file(), "global rules and RTK reference")
hooks = json.loads((home / "hooks.json").read_text())["hooks"]["PreToolUse"]
require(any(h["command"] == "rtk hook codex" for g in hooks for h in g["hooks"]),
        "RTK registered")
event = dict(hook_event_name="PreToolUse", permission_mode="default",
             tool_name="Bash", tool_input={"command": "git status"})
reply = json.loads(run("rtk", "hook", "codex", stdin=json.dumps(event)))
require(reply["hookSpecificOutput"]["updatedInput"]["command"] == "rtk git status",
        "RTK rewrite")
require(run("rtk", "bypass", "printf", "first\n\nlast") == "first\n\nlast",
        "RTK exact output")
plugin = home / "plugins/cache/ponytail/ponytail/5.4.0"
policy = plugin / "hooks/ponytail-instructions.js"
mode = run("node", "-e", "console.log(require(process.argv[1]).getPonytailInstructions('full'))",
           str(policy))
config = tomllib.loads((home / "config.toml").read_text())
require("PONYTAIL MODE ACTIVE" in mode and
        config["plugins"]["ponytail@ponytail"]["enabled"] is True, "Ponytail policy")
settings = tomllib.loads((root / "config/rtk/config.toml").read_text())
require(settings["telemetry"]["enabled"] is False and
        settings["retriever"]["mode"] == "disabled", "RTK privacy settings")
with tempfile.TemporaryDirectory() as tmp:
    png = Path(tmp) / "page.png"
    url = "data:text/html,<script>document.title=6*7</script><h1>Ready</h1>"
    require(run("obscura", "fetch", url, "--eval", "document.title") == "42",
            "Obscura JavaScript")
    form = ('data:text/html,<input><button>Apply</button><output></output>'
            '<script>document.querySelector("button").onclick=()=>{'
            'document.querySelector("output").textContent='
            'document.querySelector("input").value}</script>')
    click = ('(()=>{document.querySelector("input").value="Fieldkit";'
             'document.querySelector("button").click();'
             'return document.querySelector("output").textContent})()')
    require(run("obscura", "fetch", form, "--eval", click) == "Fieldkit",
            "Obscura DOM input and click")
    run("obscura", "fetch", url, "--screenshot", str(png))
    require(png.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), "Obscura PNG")
