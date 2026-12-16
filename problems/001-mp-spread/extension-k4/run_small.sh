#!/bin/bash
# k=4: for each n, exhaust all sequences with sp_4 <= T4(n) with the program $EXE (default: vgen built with MAXN 64);
# if none is realizable, list the first realizable sequence at T4+1.
EXE=${EXE:-$(pwd)/vgen_first.sh}
for n in "$@"; do
  T=$(( (4*n+12+4)/5 ))
  echo "== n $n T4 $T"
  python3 allseq_k.py $n 4 $T $EXE
  if ! python3 allseq_k.py $n 4 $T $EXE first | grep -qv "labelled_solutions= 0"; then
    echo "-- none at T4; T4+1:"; python3 allseq_k.py $n 4 $((T+1)) $EXE first | tail -1
  fi
done
