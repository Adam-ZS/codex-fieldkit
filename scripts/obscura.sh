: "${archive:?Use scripts/install}" "${root:?Use scripts/install}"
check Obscura 300
fetch h4ckf0r0day/obscura/releases/download/v0.3.0/obscura-x86_64-linux.tar.gz \
  ec768f4ebe0148c32985e62114397a86974691e9f0364d14b24057aab4df1bdd
tar -xzf "$archive" -C "$root/bin" obscura obscura-worker
