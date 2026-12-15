"""Independent checker for MP(n,5,0) witnesses.

A witness is a list of darts [x, y, z]: the oriented triangle (x, y, z) is a face
and z = third vertex of the face containing the oriented edge (x, y).
We check, without trusting the search code:
  1. face consistency: (x,y)->z implies (y,z)->x and (z,x)->y;
  2. every oriented edge (x,y) has its reverse (y,x) (closed surface);
  3. no loops; vertices are exactly 0..n-1;
  4. the rotation around each vertex is a single cycle (the surface is a manifold);
  5. connected, and V - E + F = 2 (so the surface is a sphere);
  then the graph is a simple plane triangulation (a maximal planar graph).
  6. minimum degree >= 5 and the largest degree multiplicity rep(G);
  7. rep(G) == max(12, ceil((n+12)/3)), the lower bound.
"""
import json, sys
from collections import Counter

def check(darts):
    F = {}
    for x, y, z in darts:
        assert (x, y) not in F, "duplicate dart"
        F[(x, y)] = z
    for (x, y), z in F.items():
        assert x != y and y != z and z != x, "degenerate face"
        assert F.get((y, z)) == x and F.get((z, x)) == y, "inconsistent face"
        assert (y, x) in F, "edge on one face only"
    V = sorted({x for (x, _) in F})
    n = len(V)
    assert V == list(range(n)), "vertex labels"
    nbr = {v: set() for v in V}
    for (x, y) in F:
        nbr[x].add(y)
    E = len(F) // 2
    Fc = len(F) // 3
    # rotation system: around v, neighbour x is followed by F[(v,x)]
    for v in V:
        start = next(iter(nbr[v])); cur = start; seen = 0
        while True:
            cur = F[(v, cur)]; seen += 1
            if cur == start: break
            assert seen <= len(nbr[v])
        assert seen == len(nbr[v]), "vertex link not a single cycle"
    # connectivity
    st = [0]; vis = {0}
    while st:
        u = st.pop()
        for w in nbr[u]:
            if w not in vis: vis.add(w); st.append(w)
    assert len(vis) == n, "not connected"
    assert n - E + Fc == 2, "not a sphere"
    deg = [len(nbr[v]) for v in V]
    assert min(deg) >= 5, "minimum degree below 5"
    cnt = Counter(deg)
    rep = max(cnt.values())
    target = max(12, -(-(n + 12) // 3))
    assert rep == target, (rep, target)
    return n, dict(sorted(cnt.items())), rep

if __name__ == "__main__":
    for path in sys.argv[1:]:
        d = json.load(open(path))
        n, cnt, rep = check(d["darts"])
        print(f"{path}: n={n} degrees={cnt} rep={rep} OK")
