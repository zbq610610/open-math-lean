#!/bin/bash
# k=9: for each n, exhaust all sequences with sp_9 <= T9(n) with $EXE (vgen, first solution only);
# if none is realizable, list the first realizable sequence at T9+1.  Run from extension-k9.
K6=$(cd ../extension-k6 && pwd)
EXE=${EXE:-$K6/vgen_first.sh}
for n in "$@"; do
  T=$(( (9*n+12+9)/10 ))
  echo "== n $n T9 $T"
  python3 $K6/allseq_k.py $n 9 $T $EXE
  if ! python3 $K6/allseq_k.py $n 9 $T $EXE first | grep -q "labelled_solutions= [1-9]"; then
    echo "-- none at T9; T9+1:"; python3 $K6/allseq_k.py $n 9 $((T+1)) $EXE first | tail -1
  fi
done
