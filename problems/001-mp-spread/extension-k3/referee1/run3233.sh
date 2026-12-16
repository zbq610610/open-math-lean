#!/bin/bash
for cmd in "./vgen 33 5:27 6:1 9:5" "./vgen 33 5:28 9:4 10:1" "./vgen_ng 33 5:27 6:1 9:5" "./vgen_ng 33 5:28 9:4 10:1" "./vgen 32 5:27 9:5 -s 5"; do
  s=$(date +%s); r=$(timeout 3600 $cmd 2>&1 | tail -1); e=$(( $(date +%s)-s ))
  echo "$cmd => ${r:-TIMEOUT} (${e}s)"
done
