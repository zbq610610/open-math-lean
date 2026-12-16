"""Independent check (written for review round 2): independent rebuild of G_d and G_d^D from the data printed in main.tex
(face list of I, edge permutations) and the stored recipes. Shares no code with the authors
or with referee1. Usage: python3 -I rebuild.py DMAX"""
import json, sys, math, itertools
from collections import Counter, defaultdict
import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data') + '/'
DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 15

def up(j): return (j - 1) % 5 + 1
def lo(j): return (j - 6) % 5 + 6
IF = []
for i in range(1, 6):
    IF += [(0, up(i), up(i+1)), (up(i), lo(i+5), up(i+1)), (up(i+1), lo(i+5), lo(i+6)), (11, lo(i+6), lo(i+5))]
assert len(set(frozenset(f) for f in IF)) == 20

def T4(n): return -(-(4*n+12)//5)
def sp4(degs):
    c = Counter(degs); return max(sum(c[x] for x in range(a, a+5)) for a in range(min(degs), max(degs)+1))
def eps(n): return 1 if n % 10 in (0,1,3,7,8,9) else 0

def sphere_test(faces):
    """simple triangulated 2-sphere test; returns (ok, msg)."""
    fs = [tuple(f) for f in faces]
    if any(len(set(f)) < 3 for f in fs): return False, 'degenerate face'
    if len(set(frozenset(f) for f in fs)) != len(fs): return False, 'repeated face'
    ef = defaultdict(int)
    for f in fs:
        for a, b in itertools.combinations(f, 2): ef[frozenset((a, b))] += 1
    if any(v != 2 for v in ef.values()): return False, 'edge not in 2 faces'
    V = set(x for f in fs for x in f)
    adj = defaultdict(set)
    for e in ef:
        a, b = tuple(e); adj[a].add(b); adj[b].add(a)
    # link of each vertex: graph on neighbours, edges = opposite edges of incident faces; must be one cycle through all nbrs
    link = defaultdict(lambda: defaultdict(set))
    for f in fs:
        for v in f:
            a, b = [x for x in f if x != v]
            link[v][a].add(b); link[v][b].add(a)
    for v in V:
        L = link[v]
        if set(L) != adj[v] or any(len(s) != 2 for s in L.values()): return False, 'bad link at %s' % (v,)
        start = next(iter(L)); prev, cur, cnt = None, start, 0
        while True:
            nxt = [x for x in L[cur] if x != prev][0] if prev is not None else next(iter(L[cur]))
            prev, cur, cnt = cur, nxt, cnt + 1
            if cur == start: break
        if cnt != len(L): return False, 'link not single cycle at %s' % (v,)
    seen = {next(iter(V))}; st = list(seen)
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    if len(seen) != len(V): return False, 'disconnected'
    if len(V) - len(ef) + len(fs) != 2: return False, 'chi != 2'
    return True, 'ok'

def degs_of(faces):
    adj = defaultdict(set)
    for f in faces:
        for a, b in itertools.combinations(f, 2): adj[a].add(b); adj[b].add(a)
    return {v: len(s) for v, s in adj.items()}

def fmt(c):
    return ' '.join('%d^%d' % (k, c[k]) for k in sorted(c))

# ---- cover G_d from the paper's voltages
def perms(d):
    s1 = list(range(d)); s2 = list(range(d))
    for i in range(0, d-1, 2): s1[i], s1[i+1] = i+1, i
    for i in range(1, d-1, 2): s2[i], s2[i+1] = i+1, i
    tau = [s2[s1[i]] for i in range(d)]           # sigma1 then sigma2
    tinv = [0]*d
    for i in range(d): tinv[tau[i]] = i
    return s1, s2, tau, tinv

def build_cover(d):
    s1, s2, tau, tinv = perms(d)
    ident = list(range(d))
    def pi(f, g, e):
        e = frozenset(e)
        if e == frozenset((0, 2)) or e == frozenset((1, 10)): return s1
        if e == frozenset((0, 3)) or e == frozenset((1, 5)): return s2
        if e == frozenset((0, 1)):
            if frozenset(f) == frozenset((0, 1, 2)): return tau          # {0,1,2} -> {0,1,5}
            return tinv
        return ident
    parent = {}
    def find(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, b): parent[find(a)] = find(b)
    for fi, f in enumerate(IF):
        for gi, g in enumerate(IF):
            if fi >= gi: continue
            e = set(f) & set(g)
            if len(e) != 2: continue
            p = pi(f, g, e)
            for i in range(d):
                for v in e: union((fi, i, v), (gi, p[i], v))
    faces = {}
    for fi, f in enumerate(IF):
        for i in range(d):
            faces[(fi, i)] = tuple(find((fi, i, v)) for v in f)
    return faces, find

def readH(path):
    return [tuple(f) for f in json.load(open(DATA + path))['faces']]

def check_disc(H, B, Bcyc):
    """B is a set of faces of H forming a closed disc bounded by cycle Bcyc; return (ok, chordless, ninterior)"""
    Hset = set(frozenset(f) for f in H)
    assert all(frozenset(f) in Hset for f in B), 'face of D not in H'
    ef = Counter()
    for f in B:
        for a, b in itertools.combinations(f, 2): ef[frozenset((a, b))] += 1
    bd = [e for e, c in ef.items() if c == 1]
    assert all(c in (1, 2) for c in ef.values())
    cyc_edges = set(frozenset((Bcyc[i], Bcyc[(i+1) % len(Bcyc)])) for i in range(len(Bcyc)))
    assert set(bd) == cyc_edges and len(set(Bcyc)) == len(Bcyc), 'boundary != Bcyc'
    V = set(x for f in B for x in f)
    chi = len(V) - len(ef) + len(B)
    assert chi == 1, 'not a disc (chi)'
    # disc check: links of interior vertices are cycles, of boundary vertices are paths (via sphere_test on cone)
    cone = list(B) + [(('apex',), Bcyc[i], Bcyc[(i+1) % len(Bcyc)]) for i in range(len(Bcyc))]
    ok, msg = sphere_test(cone)
    assert ok, 'disc+cone not sphere: ' + msg
    Cset = set(Bcyc)
    chords = [tuple(e) for e in ef if set(e) <= Cset and e not in cyc_edges]
    return chords, len(V) - len(Bcyc)

def glue(d, rec, H):
    faces, find = build_cover(d)
    S = set(frozenset(f) for f in rec['S']); cyc = rec['cyc']
    Sidx = [fi for fi, f in enumerate(IF) if frozenset(f) in S]
    assert len(Sidx) == len(S)
    # sheet-0 copy of a vertex y: class of a corner (f,0,y)
    def copy0(y):
        fi = next(k for k, f in enumerate(IF) if y in f)
        return find((fi, 0, y))
    phi = {rec['Bcyc'][i]: cyc[rec['map'][i]] for i in range(len(cyc))}
    newf = [f for k, f in faces.items() if not (k[1] == 0 and k[0] in Sidx)]
    for f in rec['B']:
        newf.append(tuple(('cov', copy0(phi[v])) if v in phi else ('D', v) for v in f))
    newf = [tuple(('cov', x) if not (isinstance(x, tuple) and x[0] in ('cov', 'D')) else x for x in f) for f in newf]
    return newf, phi

def consecutive(phi, Bcyc, cyc):
    k = len(cyc); pos = {v: i for i, v in enumerate(cyc)}
    dirs = set()
    for i in range(k):
        a, b = pos[phi[Bcyc[i]]], pos[phi[Bcyc[(i+1) % k]]]
        if (b - a) % k == 1: dirs.add('+')
        elif (a - b) % k == 1: dirs.add('-')
        else: return None
    return dirs

bad = 0
print('== G_d (paper voltages)')
for d in range(1, DMAX+1):
    faces, _ = build_cover(d)
    F = list(faces.values()); ok, msg = sphere_test(F)
    dg = degs_of(F); c = Counter(dg.values()); n = len(dg)
    good = ok and n == 10*d+2 and c == Counter({5: 8*d+4, 10: 2*d-2}) if d > 1 else ok and c == Counter({5: 12})
    good = good and sp4(list(dg.values())) == T4(n)
    bad += not good
    if d <= 4 or not good: print(d, n, fmt(c), msg, 'sp-T4', sp4(list(dg.values())) - T4(n), 'OK' if good else 'BAD')
print('G_d checked for d<=%d' % DMAX)

TABLE1 = {3: (23, 'S6', 23, '5^19 6^2 9^1 10^1', 1), 4: (14, 'S6', 14, '5^12 6^2', 0), 5: (25, 'S6', 24, '5^21 6^2 10^1 11^1', 0),
          6: (16, 'S6', 14, '5^14 7^2', 0), 7: (27, 'S6', 23, '5^21 6^4 10^1 11^1', 1), 8: (18, 'S6', 23, '5^16 8^2', 1),
          9: (29, 'S5', 23, '5^22 6^4 7^1 10^1 11^1', 1), 0: (30, 'S5', 23, '5^24 6^2 7^2 10^1 12^1', 1),
          1: (31, 'S4', 23, '5^24 6^4 8^1 10^1 12^1', 1)}
SDEF = {'S6': [(4, 8, 9), (11, 9, 8), (11, 8, 7), (11, 7, 6)], 'S5': [(11, 9, 8), (11, 8, 7), (11, 7, 6)], 'S4': [(11, 8, 7), (11, 7, 6)]}
SCYC = {'S6': [4, 8, 7, 6, 11, 9], 'S5': [6, 7, 8, 9, 11], 'S4': [6, 7, 8, 11]}
print('\n== families (Table 1)')
for r in [3, 4, 5, 6, 7, 8, 9, 0, 1]:
    js = json.load(open(DATA + 'family4_mod%d.json' % r)); rec = js['recipe']
    src = js['found_by'].split('disc of data/')[1].split(' ')[0]
    H = readH(src); nH = len(set(x for f in H for x in f))
    okH, _ = sphere_test(H)
    first, Sname, srcord, seq1, exc = TABLE1[r]
    Sok = set(frozenset(f) for f in rec['S']) == set(frozenset(f) for f in SDEF[Sname])
    # the paper's boundary cycle for S, up to rotation/reflection, vs stored cyc
    def same_cycle(a, b):
        k = len(a)
        rots = [b[i:]+b[:i] for i in range(k)]; rb = b[::-1]; rots += [rb[i:]+rb[:i] for i in range(k)]
        return list(a) in rots
    cycok = same_cycle(rec['cyc'], SCYC[Sname])
    chords, nint = check_disc(H, rec['B'], rec['Bcyc'])
    # the stored cyc should be the boundary of S in I
    ef = Counter()
    for f in rec['S']:
        for a, b in itertools.combinations(f, 2): ef[frozenset((a, b))] += 1
    Sbd = set(e for e, c in ef.items() if c == 1)
    k = len(rec['cyc'])
    assert Sbd == set(frozenset((rec['cyc'][i], rec['cyc'][(i+1) % k])) for i in range(k))
    line = []
    for d in range(1, DMAX+1):
        F, phi = glue(d, rec, H)
        ok, msg = sphere_test(F)
        dg = degs_of(F); n = len(dg); c = Counter(dg.values())
        if d == 1:
            dirs = consecutive(phi, rec['Bcyc'], rec['cyc'])
            c1 = c; n1 = n; e1 = sp4(list(dg.values())) - T4(n)
            # is sp attained by [5,9]?
            W = sum(c[x] for x in range(5, 10)); attained59 = (W == sp4(list(dg.values())))
            exp_seq = fmt(c)
            print('r=%d src=%s (order %d, sphere %s) S=%s Sok=%s cycok=%s #Dfaces=%d interior=%d chords=%s phi-dir=%s' %
                  (r, src, nH, okH, Sname, Sok, cycok, len(rec['B']), nint, chords, dirs))
            print('   G_1^D: n=%d seq=%s mindeg=%d sp-T4=%d [5,9] attains=%s | table: first=%d seq=%s exc=%d | %s' %
                  (n, exp_seq, min(dg.values()), e1, attained59, first, seq1, exc, msg))
            good = ok and n == first and exp_seq == seq1 and e1 == exc == eps(n) and min(dg.values()) == 5 and Sok and cycok and nH == srcord and not chords and attained59
        else:
            expect = c1 + Counter({5: 8*(d-1), 10: 2*(d-1)})
            good = ok and n == n1 + 10*(d-1) and c == expect and min(dg.values()) == 5 and sp4(list(dg.values())) - T4(n) == e1 == eps(n)
            if d == 3:
                good = good and fmt(c) == js['seq']  # compare with stored G_3^D sequence
        if not good:
            bad += 1; print('   BAD at d=%d' % d, msg, fmt(c))
    print('   d=1..%d ok' % DMAX)
print('\nbad', bad)
