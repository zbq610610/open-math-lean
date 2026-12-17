#!/bin/bash
# vgen (../extension-k5/vgen64.c, MAXN 64) stopping at the first solution: existence only.
VGEN=${VGEN:-/tmp/k1/vg/vgen64}
exec "$VGEN" "$@" -1
