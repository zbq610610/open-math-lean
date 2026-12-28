"""Strongly connected components of the pattern graph (lib_k, KWIN=k), their sizes, periods (gcd of cycle
lengths) and loops, and the component of the first band of each base given as argument.
Usage: KWIN=k python3 scc_k.py bases/*.json"""
import sys, json, glob, os
os.environ.setdefault('KWIN', '12')
sys.path.insert(0, '/home/user/open-math-lean/problems/001-mp-spread/extension-k6')
import lib_k as L
E = L.E; nodes = list(E)
# Tarjan (iterative)
idx = {}; low = {}; st = []; on = set(); comp = {}; c = 0; i = 0
for v0 in nodes:
    if v0 in idx: continue
    work = [(v0, iter(E.get(v0, ())))]; idx[v0] = low[v0] = i; i += 1; st.append(v0); on.add(v0)
    while work:
        v, it = work[-1]; adv = False
        for w in it:
            if w not in idx:
                idx[w] = low[w] = i; i += 1; st.append(w); on.add(w); work.append((w, iter(E.get(w, ())))); adv = True; break
            elif w in on: low[v] = min(low[v], idx[w])
        if adv: continue
        work.pop()
        if work: low[work[-1][0]] = min(low[work[-1][0]], low[v])
        if low[v] == idx[v]:
            while True:
                w = st.pop(); on.discard(w); comp[w] = c
                if w == v: break
            c += 1
from collections import Counter, defaultdict
size = Counter(comp.values()); loops = Counter(comp[v] for v in E if v in E[v])
print('components', c, 'sizes', sorted(size.values(), reverse=True), 'components with loops', len(loops), 'their sizes', sorted(size[x] for x in loops), 'loops', sum(loops.values()))
# period of each component (gcd of cycle lengths) via BFS levels
from math import gcd
per = {}
members = defaultdict(list)
for v, cc in comp.items(): members[cc].append(v)
for cc, vs in members.items():
    S = set(vs); lev = {vs[0]: 0}; q = [vs[0]]; g = 0
    while q:
        v = q.pop()
        for w in E.get(v, ()):
            if w not in S: continue
            if w not in lev: lev[w] = lev[v] + 1; q.append(w)
            else: g = gcd(g, lev[v] + 1 - lev[w])
    per[cc] = g
print('periods', Counter(per[comp[v]] for v in comp))
for f in sorted(sys.argv[1:]):
    w = json.load(open(f)); K0 = L.key_of(w['walk'][0])
    print(w['n'], 'comp', comp[K0], 'size', size[comp[K0]], 'period', per[comp[K0]], 'loops in comp', loops.get(comp[K0], 0))
