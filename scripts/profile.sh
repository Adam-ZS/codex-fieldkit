# Sourced by install, run and undo. Scope these settings to the child process.
[[ ${HOME:-} == /* && $HOME != / ]] || { echo "Set an absolute HOME" >&2; exit 1; }
unset RTK_DB_PATH
root="$HOME/.local/share/codex-fieldkit"
export CODEX_HOME="$root/codex" PATH="$root/bin:$PATH"
export XDG_CONFIG_HOME="$root/config" XDG_DATA_HOME="$root/data"
export RTK_TELEMETRY_DISABLED=1
umask 077
