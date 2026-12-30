: "${archive:?Use scripts/install}" "${root:?Use scripts/install}"
check Ponytail 384
ref=c01848810e995f356b91dfcf5d1d24fa8c5dda67
codex plugin marketplace add DietrichGebert/ponytail --ref "$ref"
codex plugin add ponytail@ponytail
test -f "$CODEX_HOME/plugins/cache/ponytail/ponytail/5.4.0/.codex-plugin/plugin.json"
