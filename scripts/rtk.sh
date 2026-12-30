: "${archive:?Use scripts/install}" "${root:?Use scripts/install}"
check RTK 512
if [[ -n ${RTK_OSS_BIN:-} ]]; then
  [[ $RTK_OSS_BIN == /* ]] || { echo "Use an absolute RTK_OSS_BIN path" >&2; exit 1; }
  install -m 755 -- "$RTK_OSS_BIN" "$root/bin/rtk"
else
  fetch rtk-ai/rtk/releases/download/v1.4.0/rtk-oss-x86_64-unknown-linux-musl.tar.gz \
    73a40ba6c7a1c4d2dc92f59976dfb043203e52d714d20efc906297a254a7a838
  tar -xzf "$archive" -C "$root/bin" rtk
fi
if ! version=$("$root/bin/rtk" --version) || [[ $version != "rtk 1.4.0" ]]; then
  echo "RTK version or CPU probe failed. Supply a compatible OSS 1.4.0 RTK_OSS_BIN." >&2
  exit 1
fi
echo "$version"
"$root/bin/rtk" init -g --codex </dev/null
"$root/bin/rtk" telemetry disable
"$root/bin/rtk" config recall disabled
