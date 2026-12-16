#!/usr/bin/env python3
"""Coverage: every n >= 12, n != 13, has a graph with sp2 = T(n) + [n in X] among the witness files
and the tube families base_n0 + 6t (t >= 0).  Values are read from the data files (checked by check.py)."""
import json, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check
from seqs import T
X = {15, 16, 17, 19, 22}
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
wit, bases = {}, {}
for f in glob.glob(os.path.join(D, "*.json")):
    d = json.load(open(f))
    ok, msg, deg = check.check_triangulation([frozenset(x) for x in d["faces"]])
    assert ok
    n = len(deg); sp, _ = check.sp2_of(deg)
    (bases if "rings" in d else wit)[n] = sp
NMAX = 5000
bad = []
src = {}
for n in range(12, NMAX + 1):
    if n == 13:
        continue
    target = T(n) + (n in X)
    if wit.get(n) == target:
        src[n] = f"witness_n{n}"; continue
    fam = [b for b in bases if b <= n and (n - b) % 6 == 0 and bases[b] == T(b)]
    if fam and n not in X:
        src[n] = f"base_n{min(fam)}+6t"; continue
    bad.append(n)
print("witnesses:", sorted(wit.items()))
print("bases (n, sp2):", sorted(bases.items()))
print("uncovered n in [12,%d] (n != 13):" % NMAX, bad)
for n in range(12, 50):
    if n in src:
        print(n, T(n) + (n in X), src[n])
