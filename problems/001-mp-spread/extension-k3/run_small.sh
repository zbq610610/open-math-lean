#!/bin/bash
# For each n: exhaust all sequences with sp_3 <= T3(n); if none realizable, find first realizable at T3+1.
for n in "$@"; do
  T=$(( (3*n+12+3)/4 ))
  echo "== n $n T3 $T"
  python3 allseq_k.py $n 3 $T /tmp/k1/tri_seq
  if ! python3 allseq_k.py $n 3 $T /tmp/k1/tri_seq first | grep -qv "labelled_solutions= 0"; then
    echo "-- none at T3; T3+1:"; python3 allseq_k.py $n 3 $((T+1)) /tmp/k1/tri_seq first | tail -1
  fi
done
