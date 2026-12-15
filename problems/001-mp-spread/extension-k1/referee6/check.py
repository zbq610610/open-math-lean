#!/usr/bin/env python3
"""Referee 6: independent checker for Table tab:wit, the band patterns, tubes,
insertion (small t), and Table tab:exhaust vs allseq_results.txt."""
import json, sys, os, re, itertools
from collections import Counter, defaultdict

import os; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

def load(path):
    if path.endswith('.json'):
        d = json.load(open(path))
        F = {frozenset(t) for t in d['darts']}
        n = d['n']
    else:
        F = set()
        for tok in open(path).read().split():
            F.add(frozenset(int(x) for x in tok.split(',')))
        n = None
    return n, F

def link(F, v):
    L = defaultdict(set)
    for f in F:
        if v in f:
            x, y = sorted(f - {v})
            L[x].add(y); L[y].add(x)
    return L

def is_cycle(L):
    if not L or any(len(s) != 2 for s in L.values()):
        return False
    start = next(iter(L)); seen = {start}; stack = [start]
    while stack:
        u = stack.pop()
        for w in L[u]:
            if w not in seen:
                seen.add(w); stack.append(w)
    return len(seen) == len(L)

def char_check(F):
    assert all(len(f) == 3 for f in F)
    V = set().union(*F)
    E = set()
    for f in F:
        for p in itertools.combinations(sorted(f), 2):
            E.add(p)
    ok1 = all(is_cycle(link(F, v)) for v in V)
    adj = defaultdict(set)
    for a, b in E:
        adj[a].add(b); adj[b].add(a)
    s = next(iter(V)); seen = {s}; st = [s]
    while st:
        u = st.pop()
        for w in adj[u]:
            if w not in seen:
                seen.add(w); st.append(w)
    ok2 = len(seen) == len(V)
    ok3 = len(V) - len(E) + len(F) == 2
    deg = {v: len(adj[v]) for v in V}
    return ok1 and ok2 and ok3, V, deg

def sp1(deg):
    c = Counter(deg.values())
    return max(c[d] + c[d + 1] for d in range(0, max(c) + 2))

def T(n):
    return -(-(n + 12) // 2)

def seqstr(deg):
    c = Counter(deg.values())
    return ' '.join(f'{d}^{c[d]}' for d in sorted(c))

# ---- band patterns from Table tab:patterns (transcribed from main.tex)
def parse_pat(s):
    out = []
    for tok in s.split(','):
        tok = tok.strip()
        syms = re.findall(r'([ab])_(\d)', tok)
        out.append(tuple((c, int(i)) for c, i in syms))
    return out

P4 = parse_pat('a_0a_1b_2, a_1a_2b_2, a_2b_2b_3, a_2a_3b_3, a_3b_3b_0, a_3b_0b_1, a_3a_0b_1, a_0b_1b_2')
P8 = parse_pat('a_0a_1b_5, a_1b_5b_6, a_1a_2b_6, a_2a_3b_6, a_3b_6b_7, a_3b_7b_0, a_3a_4b_0, a_4b_0b_1, '
               'a_4b_1b_2, a_4a_5b_2, a_5b_2b_3, a_5a_6b_3, a_6b_3b_4, a_6a_7b_4, a_7b_4b_5, a_7a_0b_5')
P8p = parse_pat('a_0a_1b_2, a_1a_2b_2, a_2a_3b_2, a_3b_2b_3, a_3a_4b_3, a_4a_5b_3, a_5b_3b_4, a_5a_6b_4, '
                'a_6b_4b_5, a_6b_5b_6, a_6a_7b_6, a_7b_6b_7, a_7b_7b_0, a_7b_0b_1, a_7a_0b_1, a_0b_1b_2')

def check_pattern(P, m):
    P = [frozenset(t) for t in P]
    assert len(set(P)) == len(P)
    for t in P:
        a = sorted(i for c, i in t if c == 'a'); b = sorted(i for c, i in t if c == 'b')
        if len(a) == 2:
            assert (a[1] - a[0]) % m in (1, m - 1), t
        elif len(b) == 2:
            assert (b[1] - b[0]) % m in (1, m - 1), t
        else:
            raise AssertionError(t)
    for i in range(m):
        for c in 'ab':
            pair = frozenset({(c, i), (c, (i + 1) % m)})
            cnt = sum(1 for t in P if pair <= t)
            assert cnt == 1, (c, i, cnt)
    lam = []
    for i in range(m):
        res = {}
        for c in 'ab':
            v = (c, i)
            L = link(P, v)
            ends = [x for x in L if len(L[x]) == 1]
            assert all(len(s) <= 2 for s in L.values())
            assert sorted(ends) == sorted([(c, (i - 1) % m), (c, (i + 1) % m)]), (v, ends)
            # path (connected)
            s = ends[0]; seen = {s}; st = [s]
            while st:
                u = st.pop()
                for w in L[u]:
                    if w not in seen:
                        seen.add(w); st.append(w)
            assert len(seen) == len(L)
            res[c] = len(L) - 2
        lam.append(2 + res['a'] + res['b'])  # u_P(i) from a_i, d_P(i) from b_i
    return lam

def subst(P, R, S):
    return {frozenset((R[i] if c == 'a' else S[i]) for c, i in t) for t in P}

def insert(F, P, m, R0, R1, R2, t):
    bands = subst(P, R0, R1) | subst(P, R1, R2)
    assert bands <= F
    C = F - bands
    V = set().union(*F)
    nxt = max(V) + 1
    rings = [R0, R1, R2]
    for _ in range(t):
        rings.append(list(range(nxt, nxt + m))); nxt += m
    phi = {R2[i]: rings[2 + t][i] for i in range(m)}
    Ft = {frozenset(phi.get(x, x) for x in f) for f in C}
    for k in range(t + 2):
        Ft |= subst(P, rings[k], rings[k + 1])
    return Ft

def main():
    out = []
    for nm, P, m in [('P4', P4, 4), ('P8', P8, 8), ("P8'", P8p, 8)]:
        out.append(f'pattern {nm}: lambda={check_pattern(P, m)}')
    files = {
        14: 'small_n14.json', 15: 'small_n15_k1.json', 16: 'small_n16.json', 17: 'small_n17_k1.json',
        18: 'small_n18.json', 19: 'small_n19.json', 20: 'small_n20.json', 21: 'small_n21.json',
        22: 'small_n22.json', 23: 'small_n23.json', 24: 'small_n24.json', 25: 'small_n25.json',
        26: 'small_n26.json', 27: 'small_n27.json', 28: 'small_n28.json', 29: 'small_n29.json',
        30: 'n30_57_example.json', 31: 'base_n31.json', 32: 'base_n32.json', 33: 'base_n33.json',
        34: 'n34_57_example.json', 38: 'n38_57_tube8_example.json', 42: 'n42_57_tube8_example.json',
    }
    extra = ['small_n30.json', 'base_n30_x.json', 'base_n34_x.json', 'base_n35.json',
             'n30_57_labelled.txt', 'n34_57_labelled_first.txt', 'n38_57_tube8_labelled.txt',
             'n42_57_tube8_labelled.txt']
    for n, f in sorted(files.items()):
        nn, F = load(os.path.join(D, 'data', f))
        ok, V, deg = char_check(F)
        out.append(f'n={n:2d} file={f:28s} char={ok} |V|={len(V)} n_json={nn} mindeg={min(deg.values())} '
                   f'seq={seqstr(deg)} sp1={sp1(deg)} T={T(n)}')
    for f in extra:
        try:
            nn, F = load(os.path.join(D, 'data', f))
        except Exception as e:
            out.append(f'{f}: load error {e}'); continue
        if f == 'n30_57_labelled.txt':
            continue
        ok, V, deg = char_check(F)
        out.append(f'extra {f:28s} char={ok} |V|={len(V)} seq={seqstr(deg)} sp1={sp1(deg)} T={T(len(V))}')
    # tubes and insertion
    for f, P, m, nm in [('base_n31.json', P4, 4, 'P4'), ('base_n32.json', P4, 4, 'P4'),
                        ('base_n33.json', P4, 4, 'P4'),
                        ('n38_57_tube8_example.json', P8, 8, 'P8'),
                        ('n38_57_tube8_labelled.txt', P8, 8, 'P8'),
                        ('n42_57_tube8_example.json', P8p, 8, "P8'"),
                        ('n42_57_tube8_labelled.txt', P8p, 8, "P8'")]:
        _, F = load(os.path.join(D, 'data', f))
        R0, R1, R2 = list(range(m)), list(range(m, 2 * m)), list(range(2 * m, 3 * m))
        bands = subst(P, R0, R1) | subst(P, R1, R2)
        has = bands <= F
        C = F - bands
        capR1 = sum(1 for c in C if c & set(R1))
        capR02 = sum(1 for c in C if c & set(R0) and c & set(R2))
        res = []
        if has:
            _, _, deg0 = char_check(F)
            for t in range(0, 7):
                Ft = insert(F, P, m, R0, R1, R2, t)
                ok, V, deg = char_check(Ft)
                n = len(V)
                pred = Counter(deg0.values())
                lam = check_pattern(P, m)
                for x in lam:
                    pred[x] += t
                good = ok and n == len(deg0) + m * t and Counter(deg.values()) == pred and \
                    min(deg.values()) == 5 and sp1(deg) == T(n) and len(Ft) == len(F) + 2 * m * t
                res.append('ok' if good else f'FAIL(t={t})')
        out.append(f'tube {nm} in {f}: contained={has} capsMeetingR1={capR1} capsMeetingR0andR2={capR02} '
                   f'insertion t=0..6: {set(res)}')
    print('\n'.join(out))

if __name__ == '__main__':
    main()
