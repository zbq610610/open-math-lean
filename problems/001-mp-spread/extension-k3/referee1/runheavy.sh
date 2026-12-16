#!/bin/bash
for cmd in "./vgen_ng 33 5:27 6:1 9:5 -s 5" "./vgen_ng 33 5:27 6:1 9:5 -s 6" "./vgen_ng 33 5:28 9:4 10:1 -s 5" "./vgen_ng 33 5:28 9:4 10:1 -s 10" "./tri_seq 32 5:27 9:5"; do
  s=$(date +%s); r=$(timeout 3600 $cmd 2>&1 | tail -1); e=$(( $(date +%s)-s ))
  echo "$cmd => ${r:-TIMEOUT} (${e}s)"
done
