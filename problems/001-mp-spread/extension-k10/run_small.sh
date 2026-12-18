#!/bin/bash
# k=10: for each n, exhaust all sequences with sp_10 <= T10(n) with $EXE (vgen, first solution only);
# if none is realizable, list the first realizable sequence at T10+1.  Run from extension-k10.
K6=$(cd ../extension-k6 && pwd)
EXE=${EXE:-$K6/vgen_first.sh}
for n in "$@"; do
  T=$(( (10*n+12+10)/11 ))
  echo "== n $n T10 $T"
  python3 $K6/allseq_k.py $n 10 $T $EXE
  if ! python3 $K6/allseq_k.py $n 10 $T $EXE first | grep -q "labelled_solutions= [1-9]"; then
    echo "-- none at T10; T10+1:"; python3 $K6/allseq_k.py $n 10 $((T+1)) $EXE first | tail -1
  fi
done
