# Independent verifier for simplicial sphere triangulations given by triangle lists.
import json
from collections import defaultdict, Counter

def load(path):
    if path.endswith('.json'):
        d = json.load(open(path))
        seen = set(); tris = []
        for a, b, c in d['darts']:
            r = min((a,b,c),(b,c,a),(c,a,b))
            if r in seen: continue
            seen.add(r); tris.append((a,b,c))
        return tris, d['n']
    line = open(path).readline().split()
    tris = [tuple(map(int, x.split(','))) for x in line]
    return tris, None

def verify(tris, n_expected=None):
    """Return degree list; raise AssertionError on any failure."""
    for t in tris:
        assert len(set(t)) == 3, ('degenerate face', t)
    U = [frozenset(t) for t in tris]
    assert len(set(U)) == len(U), 'duplicate face (as vertex set)'
    V = sorted(set(v for t in tris for v in t))
    n = len(V)
    if n_expected is not None: assert n == n_expected, ('n', n, n_expected)
    assert V == list(range(n)), 'labels not 0..n-1'
    edgefaces = defaultdict(list)
    for i, t in enumerate(U):
        a, b, c = sorted(t)
        for e in ((a,b),(a,c),(b,c)): edgefaces[e].append(i)
    bad = [e for e, l in edgefaces.items() if len(l) != 2]
    assert not bad, ('edge not in exactly 2 faces', bad[:5])
    E = len(edgefaces); F = len(U)
    assert n - E + F == 2, ('euler', n, E, F)
    nbr = defaultdict(set)
    for a, b in edgefaces: nbr[a].add(b); nbr[b].add(a)
    # links: for v, graph on nbr[v] with edges {x,y} for faces {v,x,y}
    link = defaultdict(lambda: defaultdict(set))
    for t in U:
        for v in t:
            x, y = sorted(t - {v})
            link[v][x].add(y); link[v][y].add(x)
    for v in V:
        L = link[v]
        assert set(L) == nbr[v], ('link vertex set', v)
        assert all(len(s) == 2 for s in L.values()), ('link not 2-regular', v)
        # connected single cycle
        start = next(iter(L)); seen = {start}; st = [start]
        while st:
            x = st.pop()
            for y in L[x]:
                if y not in seen: seen.add(y); st.append(y)
        assert len(seen) == len(L), ('link not a single cycle', v)
    # graph connectivity
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for y in nbr[x]:
            if y not in seen: seen.add(y); st.append(y)
    assert len(seen) == n, 'disconnected'
    # closed connected surface with chi=2 => sphere (orientable automatically)
    return [len(nbr[v]) for v in range(n)]

def sp1(deg):
    c = Counter(deg)
    return max(c.get(d,0) + c.get(d+1,0) for d in range(min(c), max(c)+1))

def T(n): return -(-(n+12)//2)
