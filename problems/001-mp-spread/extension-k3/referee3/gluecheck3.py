#!/usr/bin/env python3
"""Referee 3: check the gluing description of Section 4 against the glued base files, independently of glue8.py.
For base B (57 or 64): for each ring R in {R0, R2}, split F(B) along R into the side containing R1 (tube side) and
the other side.  Test (a) whether the tube side is isomorphic, by an isomorphism fixing the 24 ring labels, to the
tube side of base 52 along the same ring; (b) whether the other side is isomorphic to a side of the recorded
8-cycle of witness 56, with the cycle mapped onto R as recorded in found_by (rot, refl)."""
import json, re, sys, os
from collections import defaultdict
D = '/home/user/open-math-lean/problems/001-mp-spread/extension-k3/data/'
def split(F, cyc):
    ce = {frozenset((cyc[i], cyc[(i+1) % len(cyc)])) for i in range(len(cyc))}
    e2f = defaultdict(list)
    for f in F:
        for x in f:
            for y in f:
                if x < y: e2f[frozenset((x, y))].append(f)
    comps = []; seen = set()
    for f in F:
        if f in seen: continue
        comp = {f}; st = [f]; seen.add(f)
        while st:
            g = st.pop()
            for x in g:
                for y in g:
                    if x < y and frozenset((x, y)) not in ce:
                        for h in e2f[frozenset((x, y))]:
                            if h not in seen: seen.add(h); comp.add(h); st.append(h)
        comps.append(comp)
    return comps
def extend(A, B, phi):
    """try to extend vertex map phi (A-vertices -> B-vertices) to a bijection of face sets A->B; disc assumed"""
    phi = dict(phi); Bset = set(B); used = set()
    e2fB = defaultdict(list)
    for f in B:
        for x in f:
            for y in f:
                if x < y: e2fB[frozenset((x, y))].append(f)
    pending = list(A); progress = True
    matched = {}
    while pending and progress:
        progress = False; rest = []
        for f in pending:
            mv = [x for x in f if x in phi]
            if len(mv) == 3:
                g = frozenset(phi[x] for x in f)
                if g not in Bset or g in used: return False
                used.add(g); matched[f] = g; progress = True
            elif len(mv) == 2:
                cands = [g for g in e2fB[frozenset(phi[x] for x in mv)] if g not in used]
                z = [x for x in f if x not in phi][0]
                cz = [list(g - {phi[x] for x in mv})[0] for g in cands]
                cz = [c for c in cz if c not in phi.values()]
                if len(cz) == 1:
                    phi[z] = cz[0]; progress = True; rest.append(f)
                else: rest.append(f)
            else: rest.append(f)
        pending = rest
    return (not pending) and len(used) == len(B) == len(A)
def load(fn):
    d = json.load(open(D + fn)); return d, [frozenset(f) for f in d['faces']]
b52, F52 = load('base3_n52.json')
w56, F56 = load('witness3_n56.json')
for fn in ('base3_n57.json', 'base3_n64.json'):
    d, F = load(fn)
    m = re.search(r'cycle \[([\d, ]+)\] rot (\d+) refl (-?\d+)', d['found_by'])
    c = [int(x) for x in m.group(1).split(',')]; rot = int(m.group(2)); refl = int(m.group(3))
    R0, R1, R2 = d['rings']
    for name, R in (('R2', R2), ('R0', R0)):
        sides = split(F, R); tube = [s for s in sides if any(set(R1) & f for f in s)][0]; other = [s for s in sides if s is not tube][0]
        s52 = split(F52, b52['rings'][2 if name == 'R2' else 0]); tube52 = [s for s in s52 if any(set(b52['rings'][1]) & f for f in s)][0]
        ident = {v: v for r in b52['rings'] for v in r}
        a = extend(tube52, tube, ident)
        sw = split(F56, c)
        bmatch = []
        for k, s in enumerate(sw):
            phi = {c[(rot + refl*i) % 8]: R[i] for i in range(8)}
            bmatch.append(extend(list(s), list(other), phi))
        print(f"{fn}: cut along {name}: tube side ({len(tube)} faces) == base52 tube side: {a}; other side ({len(other)} faces) == a side of witness56's 8-cycle {c} under recorded bijection: {bmatch}")
