#!/bin/bash
# k=6: for each n, exhaust all sequences with sp_6 <= T6(n) with $EXE (vgen, first solution only);
# if none is realizable, list the first realizable sequence at T6+1.
EXE=${EXE:-$(pwd)/vgen_first.sh}
for n in "$@"; do
  T=$(( (6*n+12+6)/7 ))
  echo "== n $n T6 $T"
  python3 allseq_k.py $n 6 $T $EXE
  if ! python3 allseq_k.py $n 6 $T $EXE first | grep -q "labelled_solutions= [1-9]"; then
    echo "-- none at T6; T6+1:"; python3 allseq_k.py $n 6 $((T+1)) $EXE first | tail -1
  fi
done
