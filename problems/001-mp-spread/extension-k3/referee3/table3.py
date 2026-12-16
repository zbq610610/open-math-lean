#!/usr/bin/env python3
"""Referee 3: parse Table 1 and Table 2 of paper-k3/main.tex, compare with recomputed data (check3 sphere test),
enumerate degree sequences for Table 2 independently, and check coverage of Theorem 1 for 12<=n<=3000."""
import re, json, os, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check3 import sphere, sp3, T3
D = '/home/user/open-math-lean/problems/001-mp-spread/extension-k3/data/'
tex = open('/home/user/open-math-lean/problems/001-mp-spread/paper-k3/main.tex').read()
X = {16,17,18,19,24,25,26,32,33}
def seqparse(s):
    return Counter({int(a): int(b) for a, b in re.findall(r'(\d+)\^\{(\d+)\}', s)})
tab = tex[tex.index('\\label{tab:wit}') - 4000: tex.index('\\label{tab:wit}')]
tab = tab[tab.index('\\midrule'):tab.index('\\bottomrule')]
rows = {}
for line in tab.split('\\\\'):
    cells = [c.strip() for c in line.replace('\\midrule', '').split('&')]
    for i in range(0, len(cells) - 2, 3):
        if cells[i]:
            n = cells[i].rstrip('*'); rows[int(n)] = (seqparse(cells[i+1]), int(cells[i+2]), cells[i].endswith('*'))
print('Table 1 rows:', len(rows), sorted(rows))
bad = 0
for n, (seq, e, star) in sorted(rows.items()):
    fn = D + ('base3_n%d.json' % n if star else 'witness3_n%d.json' % n)
    deg = sphere(json.load(open(fn))['faces']); c = Counter(deg.values())
    ok = len(deg) == n and c == seq and sp3(deg.values()) - T3(n) == e and min(c) >= 5 and e == (n in X)
    if not ok: bad += 1; print('MISMATCH', n, seq, e, c)
print('Table 1 vs data mismatches:', bad)
# coverage
bases = [n for n, (s, e, st) in rows.items() if st]
print('bases:', sorted(bases))
unc = []
for n in range(12, 3001):
    if n == 13: continue
    ok = (n in rows and rows[n][1] == (n in X)) or any(n >= b and (n - b) % 8 == 0 for b in bases)
    if not ok: unc.append(n)
print('uncovered n in [12,3000]:', unc)
print('residues of bases mod 8:', sorted((b % 8, b) for b in bases))
# Table 2: independent enumeration of degree multisets with min deg 5, n vertices, sum 6n-12, sp3<=T3
def parts(total_excess, maxd, mind=6):
    # multisets of degrees >=6 with sum of (d-6)... use direct: degrees d>=5, sum (6-d)=12
    pass
def enum(n):
    # n5 - sum_{d>=7}(d-6) n_d = 12 + ... ; enumerate multiset of degrees >5 with sum(d-6)= n5-12, size n-n5
    out = []
    def rec(remaining_vertices, excess_needed, mind, cur):
        # cur: list of degrees >=6, need sum(d-6) == excess_needed exactly with remaining_vertices of them
        if remaining_vertices == 0:
            if excess_needed == 0: out.append(list(cur))
            return
        for d in range(mind, 6 + excess_needed + 1):
            if (d - 6) * remaining_vertices > excess_needed: break
            cur.append(d); rec(remaining_vertices - 1, excess_needed - (d - 6), d, cur); cur.pop()
    for n5 in range(12, n + 1):
        rec(n - n5, n5 - 12, 6, [])
        for s in out[len(out_prev[0]):] if False else []: pass
    return out
def enum2(n):
    res = []
    for n5 in range(12, n + 1):
        acc = []
        def rec(rv, ex, mind, cur):
            if rv == 0:
                if ex == 0: acc.append([5]*n5 + list(cur))
                return
            for d in range(mind, 6 + ex + 1):
                if (d - 6) * rv > ex: break
                cur.append(d); rec(rv - 1, ex - (d - 6), d, cur); cur.pop()
        rec(n - n5, n5 - 12, 6, [])
        res += acc
    return res
tab2 = tex[tex.index('\\label{tab:exc}') - 2500: tex.index('\\label{tab:exc}')]
tab2 = tab2[tab2.index('\\midrule'):tab2.index('\\bottomrule')]
ok2 = True
for line in tab2.split('\\\\'):
    cells = [c.strip() for c in line.replace('\\midrule', '').split('&')]
    if len(cells) < 3: continue
    n = int(cells[0]); t = int(cells[1])
    printed = sorted(tuple(sorted(seqparse(s).items())) for s in re.findall(r'\$([^$]*)\$', cells[2]))
    mine = sorted(tuple(sorted(Counter(s).items())) for s in enum2(n) if sp3(s) <= T3(n))
    good = (t == T3(n) and printed == mine)
    ok2 &= good
    print('Table 2 n=%d T3=%d printed=%d enumerated=%d match=%s' % (n, t, len(printed), len(mine), good))
print('Table 2 all match:', ok2)
# mod-4 enumeration
for n in range(12, 41, 4):
    L = [s for s in enum2(n) if all(d % 4 == 1 for d in s)]
    print('n=%d all degrees = 1 mod 4: %d sequences: %s' % (n, len(L), ['.'.join('%d^%d' % kv for kv in sorted(Counter(s).items())) for s in L]))
