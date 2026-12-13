#!/usr/bin/env bash
# Installs the Lean toolchain and the Mathlib build cache. Safe to run repeatedly.
# Works around two network limits of the cloud environment:
#   - releases.lean-lang.org is blocked -> download the toolchain from GitHub releases
#   - Reservoir is blocked             -> lakefile.toml requires Mathlib straight from GitHub
set -euo pipefail
cd "$(dirname "$0")/.."

command -v zstd >/dev/null || { apt-get install -y zstd >/dev/null 2>&1 || { apt-get update >/dev/null 2>&1 && apt-get install -y zstd >/dev/null 2>&1; }; }

if [ ! -x "$HOME/.elan/bin/elan" ]; then
  curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh | sh -s -- -y --default-toolchain none >/dev/null 2>&1
fi
export PATH="$HOME/.elan/bin:$PATH"

TC=$(cat lean-toolchain)            # e.g. leanprover/lean4:v4.37.0-rc2
VER=${TC#*:}                        # v4.37.0-rc2
DIR="$HOME/.elan/toolchains/$(echo "$TC" | sed 's|/|--|; s|:|---|')"
if [ ! -x "$DIR/bin/lean" ]; then
  TMP=$(mktemp -d)
  curl -sSfL -o "$TMP/lean.tar.zst" "https://github.com/leanprover/lean4/releases/download/$VER/lean-${VER#v}-linux.tar.zst"
  tar --zstd -xf "$TMP/lean.tar.zst" -C "$TMP"
  mkdir -p "$HOME/.elan/toolchains"; rm -rf "$DIR"; mv "$TMP/lean-${VER#v}-linux" "$DIR"; rm -rf "$TMP"
fi

lake exe cache get >/dev/null
echo "bootstrap ok: $(lean --version)"
