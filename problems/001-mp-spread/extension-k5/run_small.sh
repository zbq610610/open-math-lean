#!/bin/bash
# k=5: for each n, exhaust all sequences with sp_5 <= T5(n) with $EXE (vgen, first solution only);
# if none is realizable, list the first realizable sequence at T5+1.
EXE=${EXE:-$(pwd)/vgen_first.sh}
for n in "$@"; do
  T=$(( (5*n+12+5)/6 ))
  echo "== n $n T5 $T"
  python3 allseq_k.py $n 5 $T $EXE
  if ! python3 allseq_k.py $n 5 $T $EXE first | grep -qv "labelled_solutions= 0"; then
    echo "-- none at T5; T5+1:"; python3 allseq_k.py $n 5 $((T+1)) $EXE first | tail -1
  fi
done
