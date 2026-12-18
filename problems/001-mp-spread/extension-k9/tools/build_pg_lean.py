"""Low-memory pattern graph pg<k>.pkl for lib_k (KWIN=k): same (P, UD, E, oncyc) as lib_k._build(), but P keeps only
the band patterns that lie on a cycle of the pattern graph (the only ones capbuild_k / verifybase_k use), re-indexed.
Two streaming passes over the patterns of ring length k+1.  Usage: python3 build_pg_lean.py k out.pkl"""
import sys, itertools, pickle
from collections import Counter, defaultdict
k = int(sys.argv[1]); m = k + 1; b = k + 6
def stream():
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
            if ok: yield frozenset(P)
def ud(key):
    pairs = set()
    for tr in key:
        for p in tr:
            for q in tr:
                if p[0] == 'a' and q[0] == 'b': pairs.add((p[1], q[1]))
    return (tuple(sum(1 for (i, j) in pairs if i == v) for v in range(m)),
            tuple(sum(1 for (i, j) in pairs if j == v) for v in range(m)))
def succ(d, byu):
    for big in range(m):
        ch = tuple((b - 2 - a) if t == big else (3 - a) for t, a in enumerate(d))
        if min(ch) >= 0: yield from byu.get(ch, ())
# pass 1: classes and the class graph
classes = set(); seenh = set()
for K in stream():
    h = hash(K)
    if h in seenh: continue
    seenh.add(h); classes.add(ud(K))
del seenh
classes = sorted(classes); cid = {c: i for i, c in enumerate(classes)}
byu = defaultdict(list)
for i, (u, d) in enumerate(classes): byu[u].append(i)
CE = {i: sorted(set(succ(d, byu))) for i, (u, d) in enumerate(classes)}
# SCCs (iterative Tarjan); classes on a cycle
index = {}; low = {}; onst = set(); st = []; comp = {}; cnt = 0; ncomp = 0
for s in range(len(classes)):
    if s in index: continue
    work = [(s, iter(CE[s]))]; index[s] = low[s] = cnt; cnt += 1; st.append(s); onst.add(s)
    while work:
        v, it = work[-1]; adv = False
        for w in it:
            if w not in index:
                index[w] = low[w] = cnt; cnt += 1; st.append(w); onst.add(w); work.append((w, iter(CE[w]))); adv = True; break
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
oncls = set(i for i in comp if size[comp[i]] > 1 or i in CE[i])
print('classes', len(classes), 'class edges', sum(map(len, CE.values())), 'classes on cycles', len(oncls), flush=True)
# pass 2: keep the patterns whose class is on a cycle
P = []; seen = set()
for K in stream():
    if K in seen: continue
    if cid[ud(K)] in oncls: seen.add(K); P.append(K)
UD = [ud(K) for K in P]
pbyu = defaultdict(list)
for i, (u, d) in enumerate(UD): pbyu[u].append(i)
E = defaultdict(set)
for i, (u, d) in enumerate(UD):
    for j in succ(d, pbyu): E[i].add(j)
oncyc = list(range(len(P)))
print('patterns kept', len(P), 'edges', sum(map(len, E.values())), flush=True)
pickle.dump((P, UD, dict(E), oncyc), open(sys.argv[2], 'wb'))
