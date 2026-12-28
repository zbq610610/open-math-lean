"""Shared code for general k (window of k+1 consecutive degrees, minimum degree 5).
Tubes have rings of length m = k+1 with degrees {5^k, b} where b = k+6.  The pattern graph has the band patterns
of ring length m as nodes and K -> K' when the ring between them gets degrees {5^k, b}.  Set K by the environment
variable KWIN (default 6).  Pattern graph cached in pg<k>.pkl."""
import os, sys, pickle, itertools
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bandpatterns import patterns
k = int(os.environ.get('KWIN', '6')); m = k + 1; b = k + 6
def c(d): return d - 5 if d <= 5 + k else d - 6 - k
def T(n): return -(-(k * n + 12) // (k + 1))
def spread(cnt): return max(sum(cnt.get(a + j, 0) for j in range(k + 1)) for a in range(5, 200))
def _ud(key):
    pairs = set()
    for tr in key:
        for p in tr:
            for q in tr:
                if p[0] == 'a' and q[0] == 'b': pairs.add((p[1], q[1]))
    return (tuple(sum(1 for (i, j) in pairs if i == v) for v in range(m)),
            tuple(sum(1 for (i, j) in pairs if j == v) for v in range(m)))
def _build():
    P = list(patterns(m)); UD = [_ud(K) for K in P]
    tgt = Counter({5: k, b: 1}); byu = defaultdict(list)
    for i, (u, d) in enumerate(UD): byu[u].append(i)
    E = defaultdict(set)
    for i, (u, d) in enumerate(UD):
        for ch in itertools.product(*[(3 - a, b - 2 - a) for a in d]):
            if min(ch) < 0 or Counter(2 + a + x for a, x in zip(d, ch)) != tgt: continue
            for j in byu.get(tuple(ch), []): E[i].add(j)
    # nodes on cycles: strongly connected components (iterative Tarjan) with a cycle
    index = {}; low = {}; onst = set(); st = []; comp = {}; cnt = [0]; ncomp = 0
    for s in list(E):
        if s in index: continue
        work = [(s, iter(sorted(E[s])))]; index[s] = low[s] = cnt[0]; cnt[0] += 1; st.append(s); onst.add(s)
        while work:
            v, it = work[-1]; adv = False
            for w in it:
                if w not in index:
                    index[w] = low[w] = cnt[0]; cnt[0] += 1; st.append(w); onst.add(w)
                    work.append((w, iter(sorted(E.get(w, ()))))); adv = True; break
                elif w in onst: low[v] = min(low[v], index[w])
            if adv: continue
            work.pop()
            if work: low[work[-1][0]] = min(low[work[-1][0]], low[v])
            if low[v] == index[v]:
                while True:
                    w = st.pop(); onst.discard(w); comp[w] = ncomp
                    if w == v: break
                ncomp += 1
    size = Counter(comp.values())
    oncyc = [i for i in comp if size[comp[i]] > 1 or i in E[i]]
    return P, UD, dict(E), oncyc
_pk = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pg%d.pkl' % k)
if os.path.exists(_pk): P, UD, E, oncyc = pickle.load(open(_pk, 'rb'))
else:
    P, UD, E, oncyc = _build(); pickle.dump((P, UD, E, oncyc), open(_pk, 'wb'))
ON = set(oncyc)
def band(K, lo, hi): return [tuple((lo if t == 'a' else hi)[i] for t, i in tr) for tr in K]
def key_of(walk0):
    want = frozenset(frozenset((t, i) for t, i in tr) for tr in walk0)
    for i, K in enumerate(P):
        if K == want: return i
    raise KeyError
def shortest_cycle(s):
    dist = {s: [s]}; q = [s]
    while q:
        nq = []
        for x in q:
            for y in E.get(x, ()):
                if y == s: return dist[x] + [s]
                if y not in dist: dist[y] = dist[x] + [y]; nq.append(y)
        q = nq
    return None
def charcheck(F):
    """degree Counter if F is a triangulation of the sphere (simple, every edge in two faces, Euler 2, connected,
    every vertex link one cycle), else None."""
    F = [frozenset(f) for f in F]
    if any(len(f) != 3 for f in F) or len(set(F)) != len(F): return None
    Ec = Counter(); V = set()
    for f in F:
        a, bb, cc = sorted(f, key=str); V |= f; Ec[(a, bb)] += 1; Ec[(a, cc)] += 1; Ec[(bb, cc)] += 1
    if any(v != 2 for v in Ec.values()): return None
    if len(V) - len(Ec) + len(F) != 2: return None
    G = defaultdict(set)
    for (x, y) in Ec: G[x].add(y); G[y].add(x)
    s0 = next(iter(V)); seen = {s0}; st = [s0]
    while st:
        x = st.pop()
        for y in G[x]:
            if y not in seen: seen.add(y); st.append(y)
    if len(seen) != len(V): return None
    L = defaultdict(list)
    for f in F:
        for v in f: L[v].append(tuple(f - {v}))
    for v, es in L.items():
        g = defaultdict(list)
        for x, y in es: g[x].append(y); g[y].append(x)
        if any(len(x) != 2 for x in g.values()): return None
        start = es[0][0]; prev = None; cur = start; cnt = 0
        while True:
            nx = g[cur][0] if g[cur][0] != prev else g[cur][1]
            prev, cur = cur, nx; cnt += 1
            if cur == start: break
        if cnt != len(g): return None
    return Counter({v: len(G[v]) for v in V})
def caps_of(F, L=None):
    """sides of chordless separating cycles of length L (default m) of the triangulation F."""
    L = L or m
    G = defaultdict(set)
    for a, bb, cc in F: G[a] |= {bb, cc}; G[bb] |= {a, cc}; G[cc] |= {a, bb}
    V = sorted(G); seen = set(); out = []
    def dfs(s, p):
        if len(p) == L:
            if s in G[p[-1]]: yield list(p)
            return
        last = len(p) + 1 == L
        for w in G[p[-1]]:
            if w > s and w not in p:
                # chordless: w may not be adjacent to p[0..-2], except to p[0] when w closes the cycle
                if any(p[j] in G[w] for j in range(1 if last else 0, len(p) - 1)): continue
                yield from dfs(s, p + [w])
    for s in V:
        for cyc in dfs(s, [s]):
            kk = frozenset(cyc)
            if kk in seen: continue
            seen.add(kk)
            if any(cyc[j] in G[cyc[i]] for i in range(L) for j in range(i + 2, L) if not (i == 0 and j == L - 1)): continue
            rest = set(V) - kk; comps = []
            while rest:
                s0 = rest.pop(); comp = {s0}; st = [s0]
                while st:
                    x = st.pop()
                    for y in G[x]:
                        if y in rest: rest.discard(y); comp.add(y); st.append(y)
                comps.append(comp)
            if len(comps) != 2: continue
            for S in comps:
                faces = [f for f in F if set(f) <= S | kk and set(f) & S]
                x = tuple(len(G[v] & S) for v in cyc)
                ideg = {v: len(G[v]) for v in S}
                out.append((cyc, S, faces, x, ideg))
    return out
def orients(cyc):
    L = len(cyc)
    for r in range(L):
        cc = cyc[r:] + cyc[:r]; yield cc; yield [cc[0]] + cc[1:][::-1]
