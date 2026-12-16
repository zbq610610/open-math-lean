#!/bin/bash
# vgen (MAXN 64, with planarity pruning) stopping at the first solution: existence only.
# Source: ../extension-k2/referee1/vgen.c. Build once with
#   gcc -O2 -o vgen64 ../extension-k2/referee1/vgen.c
# (MAXN is 40 in vgen.c, enough for n <= 30; raise it for larger n) and set VGEN to the binary.
VGEN=${VGEN:-./vgen64}
exec "$VGEN" "$@" -1
