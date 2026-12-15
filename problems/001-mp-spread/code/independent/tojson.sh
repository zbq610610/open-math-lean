#!/bin/sh
# usage: tojson.sh file.json -> plain "declared_n num_darts" + triples
python3 -I -c '
import json,sys
d=json.load(open(sys.argv[1])); t=d["darts"]
print(d.get("n",-1), len(t))
for x in t: print(*x)
' "$1"
