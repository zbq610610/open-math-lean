#!/bin/bash
# k=8: for each n, exhaust all sequences with sp_8 <= T8(n) with $EXE (vgen, first solution only);
# if none is realizable, list the first realizable sequence at T8+1.  Run from extension-k8.
K6=$(cd ../extension-k6 && pwd)
EXE=${EXE:-$K6/vgen_first.sh}
for n in "$@"; do
  T=$(( (8*n+12+8)/9 ))
  echo "== n $n T8 $T"
  python3 $K6/allseq_k.py $n 8 $T $EXE
  if ! python3 $K6/allseq_k.py $n 8 $T $EXE first | grep -q "labelled_solutions= [1-9]"; then
    echo "-- none at T8; T8+1:"; python3 $K6/allseq_k.py $n 8 $((T+1)) $EXE first | tail -1
  fi
done
