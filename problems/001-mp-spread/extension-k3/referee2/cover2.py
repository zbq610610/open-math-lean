#!/usr/bin/env python3
"""Referee 2: (1) coverage of Theorem 1 from Table 1 + base families; (2) Table 2 and the all-degrees-=1-mod-4
sequences by independent enumeration of degree sequences (min degree 5, sum 6n-12)."""
from collections import Counter
def T3(n): return -(-(3*n+12)//4)
X = {16,17,18,19,24,25,26,32,33}
# Table 1 as typed from main.tex: n -> e (graphs verified by check2.py)
wit = {12:0,14:0,15:0,16:1,17:1,18:1,19:1,20:0,21:0,22:0,23:0,24:1,25:1,26:1,27:0,28:0,29:0,30:0,31:0,32:1,33:1,
       34:0,35:0,36:0,37:0,38:0,39:0,40:0,41:0,42:0,43:0,44:0,45:0,46:0,49:0,50:0}
bases = {47:0,48:1,49:1,51:0,52:0,53:0,54:0,58:0}      # used in the proof (55,59,61 not needed)
NMAX = 2000
best = {}
for n in range(12, NMAX+1):
    if n == 13: continue
    c = [wit[n]] if n in wit else []
    c += [e for n0, e in bases.items() if n >= n0 and (n - n0) % 8 == 0]
    assert c, n
    best[n] = min(c)
U = {n for n in range(12, NMAX+1) if (n >= 48 and n % 8 == 0) or (n >= 57 and n % 8 == 1)}
bad = [n for n in best if (n in X and best[n] != 1) or (n not in X and n not in U and best[n] != 0) or (n in U and best[n] != 1)]
print("coverage 12..%d: orders with best known e=1:" % NMAX, sorted(n for n in best if best[n] == 1)[:20], "...")
print("orders where (best e) disagrees with Theorem 1:", bad)
print("X & U =", X & U)

def seqs(n):
    # partitions of 6n-12-5n = n-12 into parts (d-5), d in [5, n-1], with n parts total (zeros allowed)
    out = []
    def rec(rem, maxpart, parts):
        if rem == 0:
            if len(parts) <= n: out.append(parts + [0]*(n-len(parts)))
            return
        if len(parts) >= n: return
        for p in range(min(rem, maxpart), 0, -1): rec(rem-p, p, parts+[p])
    rec(n-12, n-6, [])
    return [Counter(5+p for p in s) for s in out]
def sp3(c): return max(sum(c[d+i] for i in range(4)) for d in range(5, max(c)+1))
def fmt(c): return " ".join("%d^%d" % (d, c[d]) for d in sorted(c))
for n in sorted(X):
    L = [fmt(c) for c in seqs(n) if sp3(c) <= T3(n)]
    print("n=%d T3=%d:" % (n, T3(n)), len(L), "|", ", ".join(L))
for n in range(12, 41, 4):
    L = [fmt(c) for c in seqs(n) if all(d % 4 == 1 for d in c)]
    print("all degrees = 1 mod 4, n=%d:" % n, len(L), "|", ", ".join(L))
