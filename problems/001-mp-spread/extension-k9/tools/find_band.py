"""Look for a band inside a stored triangulation: two disjoint m-cycles R0, R1 (m = k+1) such that the faces with
all vertices in R0 u R1 are exactly the 2m triangles of a band K(R0,R1) with K on a cycle of the pattern graph
(lib_k, KWIN=k).  Writes the graph as a base file (format of capbuild_k.py) for verifybase_k.py.
Usage: KWIN=k python3 find_band.py graph.json out.json"""
import sys, os, json
from collections import Counter, defaultdict
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'extension-k6'))
import lib_k as L
m, k = L.m, L.k
w = json.load(open(sys.argv[1])); F = [tuple(x) for x in w['faces']]
idx = {K: i for i, K in enumerate(L.P)}
G = defaultdict(set)
for a, b, c in F: G[a] |= {b, c}; G[b] |= {a, c}; G[c] |= {a, b}
Fset = [frozenset(f) for f in F]
seen = set(); found = None
for cyc, S, faces, x, ideg in L.caps_of(F):
    N = [v for v in S if G[v] & set(cyc)]
    if len(N) != m: continue
    # order N as a cycle
    NS = set(N); start = N[0]; order = [start]; prev = None
    ok = True
    while len(order) < m:
        nx = [u for u in G[order[-1]] & NS if u != prev and u not in order[1:]]
        nx = [u for u in nx if u != order[0] or len(order) == m]
        if not nx: ok = False; break
        prev = order[-1]; order.append(nx[0])
    if not ok or order[0] not in G[order[-1]]: continue
    U = set(cyc) | NS
    band = [f for f in Fset if f <= U]
    if len(band) != 2 * m: continue
    for o0 in L.orients(list(cyc)):
        for o1 in L.orients(order):
            lab = {v: ('a', i) for i, v in enumerate(o0)}; lab.update({v: ('b', j) for j, v in enumerate(o1)})
            key = frozenset(frozenset(lab[v] for v in f) for f in band)
            if key in idx:
                found = (list(o0), list(o1), idx[key]); break
        if found: break
    if found: break
if not found: print(sys.argv[1], 'no band'); sys.exit(0)
R0, R1, Ki = found
deg = L.charcheck(F); c = Counter(deg.values())
seq = ' '.join('%d^%d' % kv for kv in sorted(c.items()))
json.dump({'k': k, 'seq': seq, 'n': len(deg), 'faces': [list(f) for f in F],
           'walk': [sorted([sorted(map(list, tr)) for tr in L.P[Ki]])], 'rings': [R0, R1],
           'capA': os.path.basename(sys.argv[1]), 'capB': os.path.basename(sys.argv[1])}, open(sys.argv[2], 'w'))
print(sys.argv[1], 'band found, pattern', Ki, 'n', len(deg), seq, 'sp-T', L.spread(c) - L.T(len(deg)))
