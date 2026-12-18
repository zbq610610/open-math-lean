"""Low-memory version of extension-k6/tubecycles_k.py: stream the band patterns of ring length m
(same generator as extension-k6/bandpatterns.py) and keep only their (u,d) classes, then build the directed
graph P -> Q (ring 2 + d_P + u_Q has multiset {5^(km/(k+1)), (k+6)^(m/(k+1))}) and report its cycle structure.
Usage: python3 tubecycles_lean.py k m"""
import sys, itertools
from collections import Counter, defaultdict
k = int(sys.argv[1]); m = int(sys.argv[2]); b = k + 6
UD = set(); npat = 0; seen = set()
for pos in itertools.combinations(range(2 * m), m):
    w = ['B'] * (2 * m)
    for p in pos: w[p] = 'A'
    for off in range(m):
        i = 0; j = off; P = []
        for s in w:
            if s == 'A': P.append(frozenset((('a', i % m), ('a', (i + 1) % m), ('b', j % m)))); i += 1
            else: P.append(frozenset((('a', i % m), ('b', j % m), ('b', (j + 1) % m)))); j += 1
        if len(set(P)) != 2 * m: continue
        ok = True
        for c in 'ab':
            for v in range(m):
                x = (c, v); edges = [tuple(t - {x}) for t in P if x in t]
                adj = {}
                for p, q in edges: adj.setdefault(p, []).append(q); adj.setdefault(q, []).append(p)
                ends = sorted(u for u in adj if len(adj[u]) == 1)
                want = sorted([(c, (v - 1) % m), (c, (v + 1) % m)])
                if ends != want or any(len(a) > 2 for a in adj.values()) or len(adj) != len(edges) + 1:
                    ok = False; break
            if not ok: break
        if not ok: continue
        h = hash(frozenset(P))
        if h in seen: continue
        seen.add(h); npat += 1
        pairs = set()
        for t in P:
            for p in t:
                for q in t:
                    if p[0] == 'a' and q[0] == 'b': pairs.add((p[1], q[1]))
        u = tuple(sum(1 for (i2, j2) in pairs if i2 == v) for v in range(m))
        d = tuple(sum(1 for (i2, j2) in pairs if j2 == v) for v in range(m))
        UD.add((u, d))
UD = sorted(UD)
tgt = Counter({5: k * m // (k + 1), b: m // (k + 1)})
byu = defaultdict(list)
for i, (u, d) in enumerate(UD): byu[u].append(i)
adj = defaultdict(list)
for i, (u1, d1) in enumerate(UD):
    # the ring 2 + d1 + u2 must have exactly m/(k+1) entries b and the rest 5
    for big in itertools.combinations(range(m), m // (k + 1)):
        choice = tuple((b - 2 - a) if t in big else (3 - a) for t, a in enumerate(d1))
        if min(choice) < 0: continue
        for j in byu.get(choice, []): adj[i].append(j)
print('m', m, 'patterns (hash-distinct)', npat, 'classes', len(UD), 'edges', sum(len(v) for v in adj.values()), flush=True)
loops = [i for i in adj if i in adj[i]]
two = set(i for i in adj for j in adj[i] if i != j and i in adj.get(j, ()))
print('classes with a loop', len(loops), 'classes on a 2-cycle', len(two))
# shortest cycle length overall and per node (BFS, capped)
best = Counter()
for s in list(adj):
    dist = {s: 0}; q = [s]; L = None
    while q and L is None and dist[q[0]] < 12:
        nq = []
        for x in q:
            for y in adj[x]:
                if y == s: L = dist[x] + 1; break
                if y not in dist: dist[y] = dist[x] + 1; nq.append(y)
            if L: break
        q = nq
    if L: best[L] += 1
print('shortest cycle through a class: length -> number of classes', dict(sorted(best.items())))
