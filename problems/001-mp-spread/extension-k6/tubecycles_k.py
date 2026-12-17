"""Periodic tubes for general k: rings of length m (a multiple of k+1) with degree multiset {5^(km/(k+1)), (k+6)^(m/(k+1))}.
Directed graph on (u,d) classes of band patterns: P -> Q allowed when the ring between them, with degrees
2 + d_P + u_Q, has the target multiset.  Report the shortest cycles.  Usage: tubecycles_k.py k m"""
import sys
from collections import Counter, defaultdict
from bandpatterns import patterns
k = int(sys.argv[1]); m = int(sys.argv[2]); P = patterns(m); b = k + 6
UD = set()
for key in P:
    pairs = set()
    for tr in key:
        for p in tr:
            for q in tr:
                if p[0] == 'a' and q[0] == 'b': pairs.add((p[1], q[1]))
    u = tuple(sum(1 for (i, j) in pairs if i == v) for v in range(m))
    d = tuple(sum(1 for (i, j) in pairs if j == v) for v in range(m))
    UD.add((u, d))
UD = sorted(UD)
tgt = Counter({5: k * m // (k + 1), b: m // (k + 1)})
byu = defaultdict(list)
for i, (u, d) in enumerate(UD): byu[u].append(i)
adj = defaultdict(list)
import itertools
for i, (u1, d1) in enumerate(UD):
    # need u2 with 2+d1+u2 in {5,11} pointwise and multiset tgt
    opts = [(3 - a, b - 2 - a) for a in d1]
    for choice in itertools.product(*opts):
        if min(choice) < 0: continue
        r = tuple(2 + a + b for a, b in zip(d1, choice))
        if Counter(r) != tgt: continue
        for j in byu.get(tuple(choice), []): adj[i].append(j)
print('m', m, 'patterns', len(P), 'classes', len(UD), 'edges', sum(len(v) for v in adj.values()), flush=True)
# shortest cycle through each node by BFS
best = None
for s in list(adj):
    dist = {s: 0}; par = {s: None}; q = [s]; found = None
    while q and found is None:
        nq = []
        for x in q:
            for y in adj[x]:
                if y == s: found = x; break
                if y not in dist: dist[y] = dist[x] + 1; par[y] = x; nq.append(y)
            if found is not None: break
        q = nq
    if found is not None:
        L = dist[found] + 1
        if best is None or L < best[0]:
            cyc = []; x = found
            while x is not None: cyc.append(x); x = par[x]
            best = (L, cyc[::-1])
print('shortest cycle', best[0] if best else None)
if best:
    for i in best[1]: print(' u', UD[i][0], 'd', UD[i][1])
