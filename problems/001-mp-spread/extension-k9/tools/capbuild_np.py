"""Lower-memory copy of extension-k6/capbuild_k.py (same search, same output): the compatibility tables keep
(cap index, orientation index) instead of (cap, orientation, ring), and the dedup sets keep hashes.
capbuild_np: as capbuild_lean2, with the scan over patterns vectorised by numpy.
capbuild_lean2: in addition, a first pass records only which (cap size, excess) pairs occur on each side of each
pattern; the tables then keep only the caps whose pair can be completed to an admissible order (TARGET, NMIN,
NMAX, spread condition) for some walk of length <= TMAX.
Run with the same arguments and environment as capbuild_k.py; LOOPCOMP=1 restricts the walks to the strongly
connected components of the pattern graph that contain a loop.

Bases for general k (lib_k.py, KWIN=k) from caps cut out of known triangulations.
A cap is one side of a chordless separating m-cycle (m = k+1) of a triangulation.  A base is
capA - band K1 - ring - ... - band Kt - capB with every Ki on a cycle of the pattern graph.  Inserting a closed
walk of length L adds L rings with degrees {5^k, k+6}, i.e. (k+1)L vertices, and raises sp_k and T_k by kL.
Writes the first base with sp_k = T_k + SLACK found for each n to bases/capbase<k>_n<n>.json.
Usage: KWIN=k python3 capbuild_k.py TMAX source.json [...]   (sources: any triangulations with 'faces')"""
import sys, os, json, itertools
from collections import Counter, defaultdict
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'extension-k6'))
import lib_k as L
TMAX = int(sys.argv[1]); SLACK = int(os.environ.get('SLACK', '0')); NMAX = int(os.environ.get('NMAX', '400')); NMIN = int(os.environ.get('NMIN', '0'))
MODT = int(os.environ.get('MODT', '1')); TGT = set(map(int, os.environ['TARGET'].split(','))) if os.environ.get('TARGET') else None
m, k, b = L.m, L.k, L.b
caps = []; seencap = set()
for f in sys.argv[2:]:
    if os.path.getsize(f) == 0: continue
    try: w = json.load(open(f))
    except Exception: continue
    if 'faces' not in w: continue
    F = [tuple(x) for x in w['faces']]
    if not F or min(Counter(v for fc in F for v in fc).values()) < 3: continue
    for cp in L.caps_of(F):
        cyc, S, faces, x, ideg = cp
        sig = (len(S), tuple(sorted(Counter(ideg.values()).items())), tuple(sorted(x)))
        if min(ideg.values()) < 5: continue
        caps.append((f,) + cp)
print('caps', len(caps), flush=True)
bot = defaultdict(list); top = defaultdict(list); seenb = defaultdict(set); seent = defaultdict(set)
byU = defaultdict(list); byD = defaultdict(list)
def _rings():
    vals = [(d, L.c(d)) for d in range(5, b + k + 1)]
    out = []
    def rec(i, acc, cs):
        if i == m: out.append(tuple(acc)); return
        for d, cd in vals:
            if cs + cd <= k: rec(i + 1, acc + [d], cs + cd)
    rec(0, [], 0); return out
if os.environ.get('LOOPCOMP'):
    # LOOPCOMP=1: use only the patterns in strongly connected components that contain a loop (period 1)
    _rev = {}
    for _a in L.ON:
        for _b in L.E.get(_a, ()):
            if _b in L.ON: _rev.setdefault(_b, set()).add(_a)
    def _reach(start, adj):
        seen = {start}; st = [start]
        while st:
            x = st.pop()
            for y in adj.get(x, ()):
                if y in L.ON and y not in seen: seen.add(y); st.append(y)
        return seen
    _keep = set()
    for _a in L.ON:
        if _a in L.E.get(_a, ()) and _a not in _keep:
            _keep |= _reach(_a, L.E) & _reach(_a, _rev)
    L.ON = _keep if isinstance(L.ON, set) else type(L.ON)(_keep)
    print('LOOPCOMP patterns', len(_keep), flush=True)
UDu = {K: L.UD[K][0] for K in L.ON}; UDd = {K: L.UD[K][1] for K in L.ON}
import numpy as np
_side = []
for UDx in (UDu, UDd):
    Ks = list(UDx); _side.append((Ks, np.array([UDx[K] for K in Ks], dtype=np.int64).reshape(len(Ks), m)))
def scan(keep):
    """keep is None: return the (size, excess) pairs per side and pattern; otherwise fill bot/top for wanted pairs."""
    capsig = set(); pairs = (defaultdict(set), defaultdict(set))
    lim = k + SLACK * (k + 1)
    for ci, (f, cyc, S, faces, x, ideg) in enumerate(caps):
        dsum = tuple(sorted(Counter(ideg.values()).items()))
        cint = sum(L.c(d) * n for d, n in dsum)
        if cint > lim: continue
        for oi, o in enumerate(L.orients(cyc)):
            xo = tuple(x[cyc.index(v)] for v in o)
            sig = (xo, len(S), dsum)
            if sig in capsig: continue
            capsig.add(sig)
            xa = np.array(xo, dtype=np.int64)
            for side, tab, seen in ((0, bot, seenb), (1, top, seent)):
                Ks, U = _side[side]
                R = 2 + xa[None, :] + U
                cs_ = np.where(R <= 5 + k, R - 5, R - 6 - k).sum(axis=1) + cint
                ok = np.nonzero((R.min(axis=1) >= 5) & (cs_ <= lim))[0]
                for r in ok:
                    K = Ks[r]; pk = (len(S), int(cs_[r]))
                    if keep is None: pairs[side][K].add(pk); continue
                    if pk not in keep[side].get(K, ()): continue
                    ring = tuple(int(v) for v in R[r])
                    key = hash((ring, len(S), dsum))
                    if key not in seen[K]: seen[K].add(key); tab[K].append((ci, oi))
    return pairs
pairs = scan(None)
def _walks(t):
    if t == 1:
        for K in L.ON: yield (K,)
        return
    for w in _walks(t - 1):
        for K2 in L.E.get(w[-1], ()):
            if K2 in L.ON: yield w + (K2,)
keep = (defaultdict(set), defaultdict(set))
for t in range(1, TMAX + 1):
    for Wk in _walks(t):
        PA = pairs[0].get(Wk[0]); PB = pairs[1].get(Wk[-1])
        if not PA or not PB: continue
        inner = m * (t - 1)
        for (sa, xa) in PA:
            for (sb, xb) in PB:
                nn = sa + sb + 2 * m + inner
                if nn > NMAX or nn < NMIN: continue
                if TGT is not None and nn % MODT not in TGT: continue
                if xa + xb != (k + 1) * (L.T(nn) + SLACK) - k * nn - 12: continue
                keep[0][Wk[0]].add((sa, xa)); keep[1][Wk[-1]].add((sb, xb))
del pairs
print('wanted pairs', sum(map(len, keep[0].values())), sum(map(len, keep[1].values())), flush=True)
scan(keep)
del seenb, seent
def full(e, K, UDx):
    ci, oi = e; cyc = caps[ci][1]; x = caps[ci][4]
    o = list(L.orients(cyc))[oi]
    xo = tuple(x[cyc.index(v)] for v in o)
    return (ci, tuple(o), tuple(2 + a + u for a, u in zip(xo, UDx[K])))
print('bottom-compatible', sum(map(len, bot.values())), 'top-compatible', sum(map(len, top.values())), flush=True)
os.makedirs('bases', exist_ok=True)
found = {}
def walks(t):
    if t == 1:
        for K in L.ON: yield (K,)
        return
    for w in walks(t - 1):
        for K2 in L.E.get(w[-1], ()):
            if K2 in L.ON: yield w + (K2,)
for t in range(1, TMAX + 1):
    for W in walks(t):
        if not bot.get(W[0]) or not top.get(W[-1]): continue
        inner = m * (t - 1)
        BA = defaultdict(list); BB = defaultdict(list)
        def cs(e): return sum(L.c(d) for d in caps[e[0]][5].values()) + sum(L.c(d) for d in e[2])
        for e0 in bot[W[0]]:
            e = full(e0, W[0], UDu); BA[(len(caps[e[0]][2]), cs(e))].append(e)
        for e0 in top[W[-1]]:
            e = full(e0, W[-1], UDd); BB[(len(caps[e[0]][2]), cs(e))].append(e)
        for (sa, xa), (sb, xb) in itertools.product(sorted(BA), sorted(BB)):
          n = sa + sb + 2 * m + inner
          if n in found or n > NMAX or n < NMIN: continue
          if TGT is not None and n % MODT not in TGT: continue
          if xa + xb != (k + 1) * (L.T(n) + SLACK) - k * n - 12: continue
          for (ca, oa, ra) in BA[(sa, xa)]:
            A = caps[ca]
            if n in found: break
            for (cb, ob, rb) in BB[(sb, xb)]:
                B = caps[cb]
                if n in found: break
                cnt = Counter(A[5].values()) + Counter(B[5].values()) + Counter(ra) + Counter(rb)
                cnt[5] += k * (t - 1); cnt[b] += (t - 1)
                if L.spread(cnt) - L.T(n) != SLACK: continue
                rings = [list(range(10000 + m * i, 10000 + m * i + m)) for i in range(t + 1)]
                F = []
                for i, K in enumerate(W): F += L.band(L.P[K], rings[i], rings[i + 1])
                mapA = {v: rings[0][i] for i, v in enumerate(oa)}
                F += [tuple(mapA.get(v, ('A', v)) for v in fc) for fc in A[3]]
                mapB = {v: rings[t][i] for i, v in enumerate(ob)}
                F += [tuple(mapB.get(v, ('B', v)) for v in fc) for fc in B[3]]
                deg = L.charcheck(F)
                if deg is None or len(deg) != n or min(deg.values()) < 5: continue
                cc = Counter(deg.values())
                if L.spread(cc) != L.T(n) + SLACK: continue
                lab = {v: i for i, v in enumerate(sorted(deg, key=str))}
                FF = [[lab[v] for v in fc] for fc in F]
                seq = ' '.join('%d^%d' % kv for kv in sorted(cc.items()))
                found[n] = seq
                json.dump({'k': k, 'seq': seq, 'n': n, 'faces': FF,
                           'walk': [sorted([sorted(map(list, tr)) for tr in L.P[K]]) for K in W],
                           'rings': [[lab[v] for v in r] for r in rings], 'capA': A[0], 'capB': B[0]},
                          open('bases/capbase%d_n%d.json' % (k, n), 'w'))
                print('BASE n', n, 'n%%%d' % (k + 1), n % (k + 1), seq, 't', t, 'caps from', A[0], B[0], flush=True)
print('found n:', sorted(found))
