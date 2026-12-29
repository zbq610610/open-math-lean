#!/bin/bash
# k=13: for each n, exhaust all sequences with sp_13 <= T13(n) with $EXE (vgen, first solution only);
# if none is realizable, list the first realizable sequence at T13+1.  Run from extension-k13.
K6=$(cd ../extension-k6 && pwd)
EXE=${EXE:-$K6/vgen_first.sh}
for n in "$@"; do
  T=$(( (13*n+12+13)/14 ))
  echo "== n $n T13 $T"
  python3 $K6/allseq_k.py $n 13 $T $EXE
  if ! python3 $K6/allseq_k.py $n 13 $T $EXE first | grep -q "labelled_solutions= [1-9]"; then
    echo "-- none at T13; T13+1:"; python3 $K6/allseq_k.py $n 13 $((T+1)) $EXE first | tail -1
  fi
done
