#!/bin/bash
# k=12: for each n, exhaust all sequences with sp_12 <= T12(n) with $EXE (vgen, first solution only);
# if none is realizable, list the first realizable sequence at T12+1.  Run from extension-k12.
K6=$(cd ../extension-k6 && pwd)
EXE=${EXE:-$K6/vgen_first.sh}
for n in "$@"; do
  T=$(( (12*n+12+12)/13 ))
  echo "== n $n T12 $T"
  python3 $K6/allseq_k.py $n 12 $T $EXE
  if ! python3 $K6/allseq_k.py $n 12 $T $EXE first | grep -q "labelled_solutions= [1-9]"; then
    echo "-- none at T12; T12+1:"; python3 $K6/allseq_k.py $n 12 $((T+1)) $EXE first | tail -1
  fi
done
