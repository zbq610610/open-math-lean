"""List band patterns of ring length m (cyclic word in A/B with offset, as in extension-k1/referee5/gen_m.py)
and their degree vectors lambda_P(i) = 2 + d_P(i) + u_P(i). Usage: python3 bandpatterns.py m [target multiset like 5,5,8]"""
import sys, itertools
from collections import Counter
def patterns(m):
    import os, pickle
    cache = os.environ.get('PATCACHE', '/tmp/k1/patcache_%d.pkl' % m)
    if os.path.exists(cache):
        return pickle.load(open(cache, 'rb'))
    out = _patterns(m)
    try: pickle.dump(out, open(cache, 'wb'))
    except OSError: pass
    return out
def _patterns(m):
    out = {}
    for pos in itertools.combinations(range(2 * m), m):
        w = ['B'] * (2 * m)
        for p in pos: w[p] = 'A'
        for off in range(m):
            i = 0; j = off; P = []
            for s in w:
                if s == 'A': P.append(frozenset((('a', i % m), ('a', (i + 1) % m), ('b', j % m)))); i += 1
                else: P.append(frozenset((('a', i % m), ('b', j % m), ('b', (j + 1) % m)))); j += 1
            if len(set(P)) != 2 * m: continue
            key = frozenset(P)
            if key in out: continue
            # links must be paths with the right ends; check vertex links
            ok = True; lam = []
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
            if not ok: continue
            d = Counter(); u = Counter()
            for t in P:
                for p in t:
                    for q in t:
                        if p[0] == 'a' and q[0] == 'b': u[(p[1], q[1])] = 1
            ui = [sum(1 for (i, j) in u if i == v) for v in range(m)]
            di = [sum(1 for (i, j) in u if j == v) for v in range(m)]
            out[key] = tuple(2 + di[v] + ui[v] for v in range(m))
    return out
if __name__ == '__main__':
    m = int(sys.argv[1]); pats = patterns(m)
    tgt = Counter(map(int, sys.argv[2].split(','))) if len(sys.argv) > 2 else None
    vecs = Counter(sorted(v) and tuple(sorted(v)) for v in pats.values())
    print('m', m, 'patterns', len(pats))
    for v, c in sorted(vecs.items()):
        if tgt is None or Counter(v) == tgt: print(' lambda multiset', v, 'count', c)
    if tgt:
        for P, lam in pats.items():
            if Counter(lam) == tgt:
                print(' example', lam, sorted(''.join(c + str(i) for c, i in sorted(t)) for t in P)); break
