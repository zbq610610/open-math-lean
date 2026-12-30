"""Usage: python3 mp_filter.py k n1 n2 ...
For k (KWIN) and orders n, list the degree sequences allowed by the window lemma (min degree 5, degree sum 6n-12,
W = T_k(n), sum of c = s(n)) and the Mondello-Panov l1-distance of (deg/5 - 1) over the vertices of degree other than 5
to the integer vectors with odd coordinate sum.  Prints for each n the sequences with distance >= 1."""
import sys
from fractions import Fraction as Fr
k = int(sys.argv[1]); ns = [int(x) for x in sys.argv[2:]]
m = k + 1; big = k + 6
T = lambda n: -(-(k * n + 12) // m)
def dist(degs):
    th = [Fr(d, 5) - 1 for d in degs if d != 5]
    if not th: return None
    import math
    # minimal l1 to Z^len with odd sum: round each, fix parity by cheapest single change
    base = [round(t) for t in th]; d0 = sum(abs(t - b) for t, b in zip(th, base))
    if sum(base) % 2 == 1: return d0
    return d0 + min(1 - 2 * abs(t - b) for t, b in zip(th, base))
def seqs(n):
    Tn = T(n); s = m * Tn - k * n - 12; nb = n - Tn
    # small vertices: Tn vertices with degrees 5..5+k, c = d-5; big: nb vertices degrees >= big, c = d-big; total c = s
    def parts(total, cnt, maxpart):
        # multisets of cnt nonneg ints <= maxpart summing to total (as sorted tuples of the positive ones)
        def rec(t, c, mx):
            if t == 0: yield (); return
            if c == 0: return
            for x in range(min(mx, t), 0, -1):
                for r in rec(t - x, c - 1, x): yield (x,) + r
        return rec(total, cnt, maxpart)
    for cs in range(0, s + 1):
        for ps in parts(cs, Tn, k):
            for pb in parts(s - cs, nb, 99):
                degs = [5 + x for x in ps] + [5] * (Tn - len(ps)) + [big + x for x in pb] + [big] * (nb - len(pb))
                yield degs
from collections import Counter
for n in ns:
    out = []; tot = 0
    for degs in seqs(n):
        tot += 1
        dd = dist(degs)
        if dd is None or dd >= 1:
            c = Counter(degs); out.append((str(dd), ' '.join('%d^%d' % kv for kv in sorted(c.items()))))
    print('n', n, 'T', T(n), 'sequences', tot, 'with distance >= 1:', len(out))
    for d, sq in out: print('   ', d, sq)
