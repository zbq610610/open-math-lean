#!/bin/bash
# k=14: for each n, exhaust all sequences with sp_14 <= T14(n) with $EXE (vgen, first solution only);
# if none is realizable, list the first realizable sequence at T14+1.  Run from extension-k14.
K6=$(cd ../extension-k6 && pwd)
EXE=${EXE:-$K6/vgen_first.sh}
for n in "$@"; do
  T=$(( (14*n+12+14)/15 ))
  echo "== n $n T14 $T"
  python3 $K6/allseq_k.py $n 14 $T $EXE
  if ! python3 $K6/allseq_k.py $n 14 $T $EXE first | grep -q "labelled_solutions= [1-9]"; then
    echo "-- none at T14; T14+1:"; python3 $K6/allseq_k.py $n 14 $((T+1)) $EXE first | tail -1
  fi
done
