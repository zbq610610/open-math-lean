"""Referee-1 independent helpers (shares no code with ../*.py).
Band patterns, pattern graph Gamma for k=5, sphere test, sp_5, T5."""
import itertools
from collections import Counter, defaultdict

M = 6

def T5(n):
    return -(-(5 * n + 12) // 6)

def sp5(degs):
    c = Counter(degs)
    lo = min(c); hi = max(c)
    return max(sum(c.get(a + t, 0) for t in range(6)) for a in range(lo - 5, hi + 1))

def word_triangles(word, j0):
    """word: tuple of 'A'/'B' (6 each).  Return list of triangles on labels ('a',i),('b',j)."""
    i, j = 0, j0
    T = []
    for s in word:
        if s == 'A':
            T.append(frozenset([('a', i % M), ('a', (i + 1) % M), ('b', j % M)])); i += 1
        else:
            T.append(frozenset([('a', i % M), ('b', j % M), ('b', (j + 1) % M)])); j += 1
    return T

def is_annulus(T):
    """12 triangles form an annulus whose boundary is exactly the two 6-cycles a and b:
    each ring edge in exactly one triangle, every other edge in exactly two,
    the link of every vertex a path from its ring predecessor to its ring successor."""
    if len(set(T)) != 2 * M:
        return False
    ec = Counter()
    for t in T:
        for e in itertools.combinations(sorted(t), 2):
            ec[e] += 1
    ring = set()
    for c in 'ab':
        for i in range(M):
            ring.add(tuple(sorted([(c, i), (c, (i + 1) % M)])))
    for e in ring:
        if ec.get(e, 0) != 1:
            return False
    for e, k in ec.items():
        if e not in ring and k != 2:
            return False
    for c in 'ab':
        for i in range(M):
            x = (c, i)
            adj = defaultdict(list)
            for t in T:
                if x in t:
                    p, q = sorted(t - {x})
                    adj[p].append(q); adj[q].append(p)
            # walk from predecessor
            start, end = (c, (i - 1) % M), (c, (i + 1) % M)
            if len(adj.get(start, [])) != 1 or len(adj.get(end, [])) != 1:
                return False
            if any(len(v) > 2 for v in adj.values()):
                return False
            prev, cur, seen = None, start, 1
            while cur != end:
                nxt = [y for y in adj[cur] if y != prev]
                if len(nxt) != 1:
                    return False
                prev, cur = cur, nxt[0]; seen += 1
            if seen != len(adj):
                return False
    return True

def all_patterns(check_annulus=True):
    pats = {}
    for pos in itertools.combinations(range(2 * M), M):
        word = tuple('A' if k in pos else 'B' for k in range(2 * M))
        for j0 in range(M):
            T = word_triangles(word, j0)
            if len(set(T)) != 2 * M:
                continue
            if check_annulus and not is_annulus(T):
                continue
            pats.setdefault(frozenset(T), (word, j0))
    return pats

def ud(K):
    cross = set()
    for t in K:
        for p in t:
            for q in t:
                if p[0] == 'a' and q[0] == 'b':
                    cross.add((p[1], q[1]))
    u = tuple(sum(1 for (i, j) in cross if i == v) for v in range(M))
    d = tuple(sum(1 for (i, j) in cross if j == v) for v in range(M))
    return u, d

def pattern_graph(pats):
    keys = list(pats)
    U = [ud(K) for K in keys]
    target = Counter({5: 5, 11: 1})
    arcs = defaultdict(set)
    for a in range(len(keys)):
        da = U[a][1]
        for b in range(len(keys)):
            ub = U[b][0]
            if Counter(2 + x + y for x, y in zip(da, ub)) == target:
                arcs[a].add(b)
    return keys, U, arcs

def band_faces(K, lo, hi):
    return [tuple((lo if c == 'a' else hi)[i] for (c, i) in sorted(t)) for t in K]

def sphere_test(F):
    """Return degree dict if F is a simple triangulation of S^2, else (None, reason)."""
    F = [tuple(f) for f in F]
    if any(len(set(f)) != 3 for f in F):
        return None, 'degenerate face'
    fs = [frozenset(f) for f in F]
    if len(set(fs)) != len(fs):
        return None, 'repeated face'
    ec = Counter(); V = set()
    for f in fs:
        V |= f
        for e in itertools.combinations(sorted(f), 2):
            ec[e] += 1
    if any(k != 2 for k in ec.values()):
        return None, 'edge not in exactly two faces'
    if len(V) - len(ec) + len(fs) != 2:
        return None, 'euler'
    # connectivity
    adj = defaultdict(set)
    for (a, b) in ec:
        adj[a].add(b); adj[b].add(a)
    seen = {next(iter(V))}; st = list(seen)
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y); st.append(y)
    if len(seen) != len(V):
        return None, 'disconnected'
    # links single cycles
    for v in V:
        L = defaultdict(list)
        for f in fs:
            if v in f:
                p, q = sorted(f - {v})
                L[p].append(q); L[q].append(p)
        if any(len(x) != 2 for x in L.values()):
            return None, 'link not 2-regular'
        start = next(iter(L)); prev, cur, cnt = None, start, 0
        while True:
            nx = L[cur][0] if L[cur][0] != prev else L[cur][1]
            prev, cur = cur, nx; cnt += 1
            if cur == start:
                break
        if cnt != len(L) or set(L) != adj[v]:
            return None, 'link not a single cycle'
    return {v: len(adj[v]) for v in V}, 'ok'
