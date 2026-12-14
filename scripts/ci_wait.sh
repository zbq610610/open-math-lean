#!/usr/bin/env bash
# Wait for the "Lean strict check" CI run of a pushed commit and print the result.
# Usage: bash scripts/ci_wait.sh [<commit-sha>] [<timeout-seconds>]
#   default sha: HEAD (must already be pushed); default timeout: 900 s.
# Exit code: 0 = CI passed, 1 = CI failed (errors printed), 2 = no result in time / API trouble.
# This replaces local `lake build` in the Claude Duet cloud environment, where the
# Mathlib cache (cache.mathlib.org) is blocked. See docs/DUET_WORKFLOW.md.
set -uo pipefail
cd "$(dirname "$0")/.."
REPO=${CI_REPO:-zbq610610/open-math-lean}
SHA=$(git rev-parse "${1:-HEAD}")
TIMEOUT=${2:-900}
start=$(date +%s)
run=""
while :; do
  now=$(date +%s); [ $((now - start)) -gt "$TIMEOUT" ] && { echo "CI: no finished run for $SHA after ${TIMEOUT}s (run: ${run:-none})"; exit 2; }
  line=$(gh api "repos/$REPO/actions/runs?head_sha=$SHA&per_page=5" \
    --jq '[.workflow_runs[] | select(.name=="Lean strict check")] | first | select(. != null) | [.id,.status,(.conclusion // ""),.html_url] | @tsv' 2>/dev/null)
  if [ -n "$line" ]; then
    IFS=$'\t' read -r run status concl url <<<"$line"
    if [ "$status" = "completed" ]; then break; fi
  fi
  sleep 15
done
echo "CI run $run for ${SHA:0:7}: $concl ($(( $(date +%s) - start ))s waited)  $url"
job=$(gh api "repos/$REPO/actions/runs/$run/jobs" --jq '.jobs[0].id')
gh api "repos/$REPO/actions/runs/$run/jobs" --jq '.jobs[0].steps[] | "  step: \(.name) -> \(.conclusion)"'
log=$(gh api "repos/$REPO/actions/jobs/$job/logs" 2>/dev/null | sed -E 's/^[0-9T:.-]+Z //' \
  | sed '/^Post job cleanup/,$d' | grep -vE '^trace:|designed for use with the module system')
if [ "$concl" = "success" ]; then
  echo "$log" | grep -E "depends on axioms|ALL CHECKS PASSED|warning:" | head -40
  exit 0
fi
echo "---- errors / failures from the CI log ----"
echo "$log" | grep -E -A8 "error:|FAIL|✖|sorry|\.lean:[0-9]+:[0-9]+" | grep -vE '^\s*$|^⚠|^--$' | head -150
exit 1
