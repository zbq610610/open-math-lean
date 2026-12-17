"""Check the infinite families built on the bases of capbuild_k.py (KWIN=k).  For each base insert j = 0..J
copies of a shortest closed walk of the pattern graph through the first band (between the first two rings),
rebuild the face list and check with lib_k.charcheck: a triangulation of the sphere (simple, every edge in two
faces, Euler characteristic 2, connected, every vertex link one cycle), minimum degree >= 5, and
sp_k = T_k(n) + SLACK.  Usage: KWIN=k python3 verifybase_k.py J bases/capbase<k>_n*.json"""
import sys, os, json
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib_k as L
J = int(sys.argv[1]); bad = 0; tot = 0; SLACK = int(os.environ.get('SLACK', '0'))
for f in sys.argv[2:]:
    w = json.load(open(f)); F = [tuple(x) for x in w['faces']]; R = w['rings']
    K0 = L.key_of(w['walk'][0]); cyc = L.shortest_cycle(K0)
    R0, R1 = R[0], R[1]; S = set(R0) | set(R1)
    rest = [fc for fc in F if not set(fc) <= S]
    assert len(rest) == len(F) - len(L.band(L.P[K0], R0, R1)), f
    nxt = max(max(fc) for fc in F) + 1
    for j in range(J + 1):
        seq = [K0] + [x for _ in range(j) for x in cyc[1:]]
        rings = [R0]; v = nxt
        for _ in range(len(seq) - 1):
            rings.append(list(range(v, v + L.m))); v += L.m
        rings.append(R1)
        G = list(rest)
        for i, K in enumerate(seq): G += L.band(L.P[K], rings[i], rings[i + 1])
        deg = L.charcheck(G); tot += 1
        ok = deg is not None and min(deg.values()) >= 5
        if ok:
            n = len(deg); ok = L.spread(Counter(deg.values())) == L.T(n) + SLACK
        if not ok: bad += 1; print('BAD', f, j)
    print(f, 'n0', len(set(v for fc in F for v in fc)), 'cycle length', len(cyc) - 1, 'checked j<=%d' % J, flush=True)
print('checked', tot, 'bad', bad)
