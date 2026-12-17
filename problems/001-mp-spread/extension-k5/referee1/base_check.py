"""Independent rebuild of the families of Lemma insert from ../bases/*.json and ../bases_plus1/*.json.
Uses only the face list, the two rings and walk[0] (the band pattern K_1) of each file; the pattern graph is
the referee's own (pg_check.py -> /tmp/r1_pg.pkl).  For j=0..J inserts (K',K_1)^j for EVERY K' with
K_1 -> K' -> K_1 (j=1) and for the first such K' (j=2..J)."""
import sys, json, glob, pickle, os
sys.path.insert(0, '.')
import r1lib as L
from collections import Counter
J = int(sys.argv[1]) if len(sys.argv) > 1 else 3
keys, U, arcs, oncyc = pickle.load(open('/tmp/r1_pg.pkl', 'rb'))
idx = {K: i for i, K in enumerate(keys)}

def fmt(c): return ' '.join('%d^%d' % (d, c[d]) if c[d] > 1 else '%d' % d for d in sorted(c))

def check(F, slack):
    deg, why = L.sphere_test(F)
    if deg is None: return None, why
    degs = list(deg.values())
    if min(degs) < 5: return None, 'min degree'
    n = len(degs); sp = L.sp5(degs); W = sum(1 for d in degs if 5 <= d <= 10)
    if sp != L.T5(n) + slack: return None, 'sp5 %d T5 %d' % (sp, L.T5(n))
    if W != sp: return None, 'window [5,10] does not attain sp5'
    return Counter(degs), 'ok'

tot = bad = 0
summary = {}
for slack, pat in ((0, '../bases/*.json'), (1, '../bases_plus1/*.json')):
    for f in sorted(glob.glob(pat), key=lambda s: int(s.split('_n')[1].split('.')[0])):
        w = json.load(open(f)); F = [tuple(x) for x in w['faces']]; R0, R1 = w['rings'][0], w['rings'][1]
        K1 = frozenset(frozenset(tuple(x) for x in t) for t in w['walk'][0])
        n0 = len({v for fc in F for v in fc})
        msg = []
        if K1 not in idx: print(f, 'K_1 not a band pattern'); bad += 1; continue
        k = idx[K1]
        Fs = {frozenset(x) for x in F}
        bandF = L.band_faces(K1, R0, R1)
        if not all(frozenset(x) in Fs for x in bandF): print(f, 'band faces missing'); bad += 1; continue
        if len(set(R0) | set(R1)) != 12: print(f, 'rings not disjoint'); bad += 1; continue
        partners = sorted(b for b in arcs.get(k, ()) if k in arcs.get(b, ()))
        if not partners: print(f, 'K_1 not on a 2-cycle'); bad += 1; continue
        rest = [x for x in F if frozenset(x) not in {frozenset(y) for y in bandF}]
        nxt = max(v for fc in F for v in fc) + 1
        c0, why = check(F, slack)
        if c0 is None: print(f, 'j=0 FAIL', why); bad += 1; continue
        tot += 1
        seq0 = c0
        for j in range(1, J + 1):
            for Kp in (partners if j == 1 else partners[:1]):
                seq = [k] + [Kp, k] * j
                rings = [R0] + [list(range(nxt + 6 * r, nxt + 6 * r + 6)) for r in range(2 * j)] + [R1]
                G = list(rest)
                for i, kk in enumerate(seq): G += L.band_faces(keys[kk], rings[i], rings[i + 1])
                c, why = check(G, slack); tot += 1
                exp = seq0 + Counter({5: 10 * j, 11: 2 * j})
                if c is None or c != exp:
                    bad += 1; print(f, 'j', j, 'FAIL', why)
        n = n0
        summary[(slack, n0)] = seq0
        print('%s n0=%d slack=%d seq %s  T5=%d sp5=%d  #K\' with K1->K\'->K1: %d  ok j<=%d'
              % (os.path.basename(f), n0, slack, fmt(seq0), L.T5(n0), L.T5(n0) + slack, len(partners), J), flush=True)
print('graphs checked', tot, 'bad', bad)
pickle.dump(summary, open('/tmp/r1_bases.pkl', 'wb'))
