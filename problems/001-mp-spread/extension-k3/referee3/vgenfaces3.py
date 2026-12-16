#!/usr/bin/env python3
"""Referee 3: check the faces printed by my own rebuild of vgen (MAXN 64, -DNOGENUS, -1 -f) with check3.sphere,
compare with the data files, and compute |Aut| of witness3_n40.json by extending flags (ordered faces)."""
import sys, os, json
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check3 import sphere, sp3, T3
D = '/home/user/open-math-lean/problems/001-mp-spread/extension-k3/data/'
for n in (48, 56, 57):
    line = [l for l in open('/tmp/ref3k3/out_%d.txt' % n) if l.startswith('FACES')][0]
    F = [tuple(map(int, t.split(','))) for t in line.split()[1:]]
    deg = sphere(F); c = Counter(deg.values())
    W = json.load(open(D + 'witness3_n%d.json' % n))['faces']
    same = {frozenset(f) for f in F} == {frozenset(f) for f in W}
    print(n, 'vgen rerun: sphere ok, n=%d' % len(deg), sorted(c.items()), 'sp3-T3 =', sp3(deg.values()) - T3(len(deg)), '| identical to data file:', same)
def autcount(F):
    F = [frozenset(f) for f in F]; Fs = set(F)
    e2f = {}
    for f in F:
        for x in f:
            for y in f:
                if x < y: e2f.setdefault(frozenset((x, y)), []).append(f)
    src = sorted(F[0]); count = 0; orient = 0
    for g in F:
        for perm in ((0,1,2),(1,2,0),(2,0,1),(0,2,1),(2,1,0),(1,0,2)):
            gl = sorted(g); tgt = [gl[i] for i in perm]
            phi = dict(zip(src, tgt)); inv = {v: k for k, v in phi.items()}
            stack = [F[0]]; ok = True; done = {F[0]}
            while stack and ok:
                f = stack.pop()
                for x in f:
                    for y in f:
                        if x < y:
                            e = frozenset((x, y)); other = [h for h in e2f[e] if h != f][0]
                            z = next(iter(other - e)); fi = frozenset(phi[v] for v in f)
                            eo = frozenset((phi[x], phi[y])); oth = [h for h in e2f[eo] if h != fi]
                            if len(oth) != 1: ok = False; break
                            zi = next(iter(oth[0] - eo))
                            if z in phi:
                                if phi[z] != zi: ok = False; break
                            else:
                                if zi in inv: ok = False; break
                                phi[z] = zi; inv[zi] = z
                            if other not in done: done.add(other); stack.append(other)
                    if not ok: break
            if ok and {frozenset(phi[v] for v in f) for f in F} == Fs:
                count += 1; orient += perm in ((0,1,2),(1,2,0),(2,0,1))
    return count
W40 = json.load(open(D + 'witness3_n40.json'))['faces']
a = autcount(W40)
print('witness3_n40: |Aut| =', a, '; flags 2*7*9 = 126, 126/|Aut| =', 126 / a)
print('sanity: icosahedron |Aut| =', autcount(json.load(open(D + 'witness3_n12.json'))['faces']))
