#!/usr/bin/env python3
"""Referee 2: base graphs.  For each base file: the file's pattern equals the printed P8 (as a set of triples),
its lambda field equals lambda computed from P8, no cap face meets R1, whether a cap face meets both R0 and R2,
and G_t (built here from the definition in Section 3) is a sphere triangulation with the predicted degree
multiset and sp3 = T3 + e for t <= TMAX.  Uses check2.py's sphere check."""
import json, sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from check2 import P8, check_sphere, sp3, T3

def sym(s): return (s[0], int(s[1:]))
P8set = {frozenset(sym(s) for s in t) for t in P8}

def lam():
    u = Counter(); d = Counter()
    for t in P8:
        A = [int(s[1:]) for s in t if s[0] == "a"]; B = [int(s[1:]) for s in t if s[0] == "b"]
        for i in A:
            for j in B: pass
    pairs = set()
    for t in P8:
        for x in t:
            for y in t:
                if x[0] == "a" and y[0] == "b": pairs.add((int(x[1:]), int(y[1:])))
    for i, j in pairs: u[i] += 1; d[j] += 1
    return [u[i] for i in range(8)], [d[i] for i in range(8)], [2 + u[i] + d[i] for i in range(8)]

def band(R, S):
    return [frozenset((R if s[0] == "a" else S)[int(s[1:])] for s in t) for t in P8]

def main():
    TMAX = int(sys.argv[1])
    U, D, L = lam()
    print("P8: u =", U, "d =", D, "lambda =", L)
    for path in sys.argv[2:]:
        dd = json.load(open(path))
        F = {frozenset(f) for f in dd["faces"]}
        n0, adj, _ = check_sphere(dd["faces"])
        deg0 = {v: len(adj[v]) for v in adj}
        e = sp3(deg0) - T3(n0)
        filepat = {frozenset((s[0], int(s[1])) for s in t) for t in dd["pattern"]}
        R0, R1, R2 = dd["rings"]
        bands = set(band(R0, R1)) | set(band(R1, R2))
        assert bands <= F and len(set(R0 + R1 + R2)) == 24
        cap = F - bands
        meetR1 = any(f & set(R1) for f in cap)
        meet02 = sum(1 for f in cap if f & set(R0) and f & set(R2))
        ok = True
        for t in range(TMAX + 1):
            nxt = max(adj) + 1
            rings = [R0, R1, R2] + [[nxt + 8 * k + i for i in range(8)] for k in range(t)]
            last = rings[-1]
            phi = {R2[i]: last[i] for i in range(8)} if t > 0 else {}
            Ft = {frozenset(phi.get(x, x) for x in f) for f in cap}
            for k in range(len(rings) - 1): Ft |= set(band(rings[k], rings[k + 1]))
            n, adjt, _ = check_sphere([sorted(f) for f in Ft])
            degt = {v: len(adjt[v]) for v in adjt}
            exp = Counter(deg0.values()) + Counter({x: t * c for x, c in Counter(L).items()})
            if n != n0 + 8 * t or Counter(degt.values()) != exp or min(degt.values()) < 5 or sp3(degt) != T3(n) + e:
                ok = False; break
        print(path.split("/")[-1], "n0=%d e=%d" % (n0, e), "file_pattern==P8:", filepat == P8set,
              "file_lambda==lambda:", dd.get("lambda") == L, "cap_meets_R1:", meetR1,
              "cap_faces_meeting_R0_and_R2:", meet02, "G_t ok for t<=%d:" % TMAX, ok)

main()
