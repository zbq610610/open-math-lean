"""Rebuild band patterns and Gamma independently; compare with ../pg6.pkl."""
import sys, pickle, time
sys.path.insert(0, '.')
import r1lib as L
from collections import Counter
t = time.time()
loose = L.all_patterns(check_annulus=False)
pats = L.all_patterns(check_annulus=True)
print('words with 12 distinct triangles (distinct triangle sets):', len(loose))
print('of which triangulate an annulus with boundary a,b:', len(pats))
bad = [K for K in loose if K not in pats]
if bad:
    w, j0 = loose[bad[0]]
    print('example of distinct-triangle word that is NOT an annulus:', ''.join(w), 'offset', j0)
keys, U, arcs = L.pattern_graph(pats)
# vertices on directed cycles: v with v reachable from a successor
def reach(s):
    seen = set(); st = [s]
    while st:
        x = st.pop()
        for y in arcs.get(x, ()):
            if y not in seen:
                seen.add(y); st.append(y)
    return seen
R = {v: reach(v) for v in range(len(keys))}
oncyc = [v for v in range(len(keys)) if v in R[v]]
two = [v for v in oncyc if any(v in arcs.get(w, ()) for w in arcs.get(v, ()))]
print('patterns', len(keys), 'arcs', sum(len(s) for s in arcs.values()))
print('on directed cycles', len(oncyc), 'on a 2-cycle', len(two))
selfloops = [v for v in oncyc if v in arcs.get(v, ())]
print('self-loops', len(selfloops))
# gcd of cycle lengths
import math
g = 0
for v in oncyc:
    dist = {v: 0}; q = [v]
    while q:
        nq = []
        for x in q:
            for y in arcs.get(x, ()):
                if y == v: g = math.gcd(g, dist[x] + 1)
                if y not in dist: dist[y] = dist[x] + 1; nq.append(y)
        q = nq
print('gcd of closed-walk lengths through cycle vertices (BFS lower bound):', g)
# degree multisets of the two rings of a 2-cycle are 5^5 11 by construction; check odd cycles exist?
# bipartite check of the subgraph on oncyc
col = {}
odd = False
for s in oncyc:
    if s in col: continue
    col[s] = 0; st = [s]
    while st:
        x = st.pop()
        for y in arcs.get(x, ()):
            if y not in R[x] and x not in R[y]: pass
            if y in R[y] and x in R[y]:  # same SCC
                if y not in col: col[y] = 1 - col[x]; st.append(y)
                elif col[y] == col[x]: odd = True
print('some cycle of odd length exists:', odd)
# compare with pg6.pkl
P6, UD, E, oc = pickle.load(open('../pg6.pkl', 'rb'))
def norm(K): return frozenset(frozenset(tuple(x) for x in t) for t in K)
mine = {norm(K): i for i, K in enumerate(keys)}
theirs = [norm(K) for K in P6]
print('pg6.pkl patterns', len(P6), 'same set as mine:', set(theirs) == set(mine))
m2 = {i: mine[theirs[i]] for i in range(len(P6))}
E2 = {(m2[a], m2[b]) for a, s in E.items() for b in s}
E1 = {(a, b) for a, s in arcs.items() for b in s}
print('pg6 arcs', len(E2), 'same arc set:', E1 == E2)
print('pg6 oncyc', len(oc), 'same set:', {m2[i] for i in oc} == set(oncyc))
print('time %.1fs' % (time.time() - t))
pickle.dump((keys, U, dict(arcs), oncyc), open('/tmp/r1_pg.pkl', 'wb'))
