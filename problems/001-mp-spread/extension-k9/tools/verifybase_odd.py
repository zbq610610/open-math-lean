"""Like extension-k6/verifybase_k.py, but inserts two closed walks of the pattern graph through the first band K0 of
each base: a shortest one of even length (C2) and a shortest one of odd length (Codd), if there is one.  For j = 0..J
and i = 0, 1 it inserts j copies of C2 followed by i copies of Codd (all closed walks at K0, so the concatenation is
a closed walk at K0), rebuilds the faces and checks with lib_k.charcheck: sphere triangulation, minimum degree >= 5,
sp_k = T_k(n) + SLACK.  With |C2| = 2 and |Codd| = l, the orders n0 + (k+1)t for every t = 0, 2, 4, ... and
t = l, l+2, ... occur, i.e. every t >= l - 1.
Usage: KWIN=k python3 verifybase_odd.py J bases/*.json"""
import sys, os, json
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'extension-k6'))
import lib_k as L
J = int(sys.argv[1]); SLACK = int(os.environ.get('SLACK', '0')); bad = tot = 0
def shortest_closed(s, parity):
    # BFS on (pattern, parity of length) inside the patterns on cycles
    start = (s, 0); prev = {start: None}; q = [start]
    while q:
        nq = []
        for x in q:
            for y in L.E.get(x[0], ()):
                if y not in L.ON: continue
                st = (y, (x[1] + 1) % 2)
                if y == s and st[1] == parity:
                    path = [y]; z = x
                    while z is not None: path.append(z[0]); z = prev[z]
                    return path[::-1]
                if st not in prev: prev[st] = x; nq.append(st)
        q = nq
    return None
for f in sys.argv[2:]:
    w = json.load(open(f)); F = [tuple(x) for x in w['faces']]; R = w['rings']
    K0 = L.key_of(w['walk'][0]); c2 = shortest_closed(K0, 0); co = shortest_closed(K0, 1)
    R0, R1 = R[0], R[1]; S = set(R0) | set(R1)
    rest = [fc for fc in F if not set(fc) <= S]
    assert len(rest) == len(F) - len(L.band(L.P[K0], R0, R1)), f
    nxt = max(max(fc) for fc in F) + 1; ns = []
    for j in range(J + 1):
        for i in ((0, 1) if co else (0,)):
            seq = [K0] + [x for _ in range(j) for x in c2[1:]] + [x for _ in range(i) for x in co[1:]]
            rings = [R0]; v = nxt
            for _ in range(len(seq) - 1):
                rings.append(list(range(v, v + L.m))); v += L.m
            rings.append(R1)
            G = list(rest)
            for t, K in enumerate(seq): G += L.band(L.P[K], rings[t], rings[t + 1])
            deg = L.charcheck(G); tot += 1
            ok = deg is not None and min(deg.values()) >= 5
            if ok:
                n = len(deg); ns.append(n); ok = L.spread(Counter(deg.values())) == L.T(n) + SLACK
            if not ok: bad += 1; print('BAD', f, j, i)
    print(os.path.basename(f), 'n0', len(set(v for fc in F for v in fc)), 'even', len(c2) - 1,
          'odd', (len(co) - 1) if co else None, 'orders', sorted(ns), flush=True)
print('checked', tot, 'bad', bad)
