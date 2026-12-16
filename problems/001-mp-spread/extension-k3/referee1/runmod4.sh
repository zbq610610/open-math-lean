#!/bin/bash
# referee1: all-degrees-=1 (mod 4) sequences n<=32 (from enumseq.py), vgen and vgen_ng, plus tri_seq with 600 s cap for n<=28
while read n s; do
  r1=$(timeout 900 ./vgen $n $s | grep -o 'labelled_solutions=[0-9]* nodes=[0-9]*')
  r2=$(timeout 900 ./vgen_ng $n $s | grep -o 'labelled_solutions=[0-9]* nodes=[0-9]*')
  if [ $n -le 28 ]; then r3=$(timeout 600 ./tri_seq $n $s 2>&1 | grep -o 'labelled_solutions=[0-9]*'); else r3=skipped; fi
  echo "$n $s | vgen $r1 | vgen_ng $r2 | tri_seq ${r3:-timeout}"
done <<'L'
16 5:15 9:1
20 5:19 13:1
20 5:18 9:2
24 5:23 17:1
24 5:22 9:1 13:1
24 5:21 9:3
28 5:27 21:1
28 5:26 9:1 17:1
28 5:26 13:2
28 5:25 9:2 13:1
28 5:24 9:4
32 5:31 25:1
32 5:30 9:1 21:1
32 5:30 13:1 17:1
32 5:29 9:2 17:1
32 5:29 9:1 13:2
32 5:28 9:3 13:1
32 5:27 9:5
L
