#!/bin/bash
# k=11: for each n, exhaust all sequences with sp_11 <= T11(n) with $EXE (vgen, first solution only);
# if none is realizable, list the first realizable sequence at T11+1.  Run from extension-k11.
K6=$(cd ../extension-k6 && pwd)
EXE=${EXE:-$K6/vgen_first.sh}
for n in "$@"; do
  T=$(( (11*n+12+11)/12 ))
  echo "== n $n T11 $T"
  python3 $K6/allseq_k.py $n 11 $T $EXE
  if ! python3 $K6/allseq_k.py $n 11 $T $EXE first | grep -q "labelled_solutions= [1-9]"; then
    echo "-- none at T11; T11+1:"; python3 $K6/allseq_k.py $n 11 $((T+1)) $EXE first | tail -1
  fi
done
