#!/usr/bin/env bash
# Strict checks for the formal part. Used locally and in CI.
set -euo pipefail
cd "$(dirname "$0")/.."
export PATH="$HOME/.elan/bin:$PATH"
fail=0
# 1. Forbidden constructs in the official library (Drafts/ is excluded on purpose).
if grep -rnE '\bsorry\b|\badmit\b|^\s*axiom\s|native_decide|\bunsafe\b|implemented_by|extern' OpenMath OpenMath.lean --include=*.lean; then
  echo "FAIL: forbidden construct found above"; fail=1
fi
# 2. Build.
lake build || { echo "FAIL: lake build"; exit 1; }
# 3. Axiom audit: every axiom printed must be one of the three standard ones.
out=$(lake env lean OpenMath/Audit.lean 2>&1)
echo "$out"
bad=$(echo "$out" | grep -oE "depends on axioms: \[[^]]*\]" | tr -d '[]' | sed 's/depends on axioms: //' | tr ',' '\n' | sed 's/ //g' | grep -vE '^(propext|Classical\.choice|Quot\.sound|)$' || true)
if [ -n "$bad" ]; then echo "FAIL: non-standard axioms: $bad"; fail=1; fi
if echo "$out" | grep -q "error"; then echo "FAIL: Audit.lean has errors"; fail=1; fi
[ $fail -eq 0 ] && echo "ALL CHECKS PASSED"
exit $fail
