#!/usr/bin/env bash
# Installs the Lean toolchain and the Mathlib *source* (for grepping lemma names). Safe to run repeatedly.
# Works around network limits of the Claude Duet cloud environment:
#   - releases.lean-lang.org is blocked -> download the toolchain from GitHub releases
#   - Reservoir is blocked             -> lakefile.toml requires Mathlib straight from GitHub
#   - cache.mathlib.org is blocked     -> no compiled Mathlib here, so `lake build` cannot run locally.
#     Lean is checked on GitHub's side instead: push, then `bash scripts/ci_wait.sh`.
#     (Set MATHLIB_CACHE=1 to try `lake exe cache get` in an environment where the cache is reachable.)
# Takes about 1 minute. Do not try to reach the Mathlib cache through any other route.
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

lake env true >/dev/null 2>&1   # fetches Mathlib and its dependencies as source from GitHub (~20 s)
if [ "${MATHLIB_CACHE:-0}" = 1 ]; then
  lake exe cache get >/dev/null && echo "Mathlib cache ok: local lake build available"
else
  echo "Mathlib cache skipped (blocked here): check Lean via CI -> bash scripts/ci_wait.sh"
fi
echo "bootstrap ok: $(lean --version); Mathlib source at .lake/packages/mathlib"
