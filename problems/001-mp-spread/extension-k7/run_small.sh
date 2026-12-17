#!/bin/bash
# k=7: for each n, exhaust all sequences with sp_7 <= T7(n) with $EXE (vgen, first solution only);
# if none is realizable, list the first realizable sequence at T7+1.  Run from extension-k7.
K6=$(cd ../extension-k6 && pwd)
EXE=${EXE:-$K6/vgen_first.sh}
for n in "$@"; do
  T=$(( (7*n+12+7)/8 ))
  echo "== n $n T7 $T"
  python3 $K6/allseq_k.py $n 7 $T $EXE
  if ! python3 $K6/allseq_k.py $n 7 $T $EXE first | grep -q "labelled_solutions= [1-9]"; then
    echo "-- none at T7; T7+1:"; python3 $K6/allseq_k.py $n 7 $((T+1)) $EXE first | tail -1
  fi
done
