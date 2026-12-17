"""Enumerate degree sequences (min degree 5, sum 6n-12) with sp_5 <= T5(n) directly from the definition
(degrees 5..40, no use of Lemma window), check Lemma window's conclusions on them, and compare with
../data/small_k5_*.txt (first number on a result line = sp_5 of the sequence)."""
import sys, re, glob
sys.path.insert(0, '.')
import r1lib as L
from collections import Counter

def parts(total, maxpart, maxcount):
    """partitions of `total` (excess over 5 per vertex) into at most maxcount parts each <= maxpart"""
    def rec(rem, mx, cnt):
        if rem == 0:
            yield []
            return
        if cnt == 0:
            return
        for p in range(min(mx, rem), 0, -1):
            for rest in rec(rem - p, p, cnt - 1):
                yield [p] + rest
    yield from rec(total, maxpart, maxcount)

def seqs(n, T):
    out = []
    for P in parts(n - 12, 35, n):
        degs = [5 + p for p in P] + [5] * (n - len(P))
        if L.sp5(degs) <= T:
            out.append(Counter(degs))
    return out

def key(c): return tuple(sorted(c.items()))

# parse data
data = {}
for f in sorted(glob.glob('../data/small_k5_*.txt')):
    cur = None; mode = 'T'
    for line in open(f):
        m = re.match(r'== n (\d+) T5 (\d+)', line)
        if m:
            cur = int(m.group(1)); mode = 'T'; data.setdefault(cur, {}); continue
        if line.startswith('-- none'):
            mode = 'T+1'; continue
        m = re.match(r'(\d+) ((?:\d+:\d+ )+)labelled_solutions= (\d+)', line)
        if m and cur is not None:
            c = Counter({int(a): int(b) for a, b in (x.split(':') for x in m.group(2).split())})
            data[cur][(mode, key(c))] = (int(m.group(1)), int(m.group(3)))

ok = True
for n in list(range(12, 45)):
    if n == 13: continue
    T = L.T5(n)
    S = seqs(n, T)
    # Lemma window conclusions
    s = 6 * T - 5 * n - 12
    for c in S:
        degs = list(c.elements())
        W = sum(c[d] for d in range(5, 11))
        cs = sum((d - 5 if d <= 10 else d - 11) for d in degs)
        assert L.sp5(degs) == T and W == T and max(degs) <= 16 and sum(1 for d in degs if d >= 11) == n - T and cs == s and s % 6 == n % 6, (n, c)
    line = 'n %d T5 %d s %d #seq(sp5<=T5) %d' % (n, T, s, len(S))
    if n in data:
        D = data[n]
        mineT = {key(c) for c in S}
        theirsT = {k for (mode, k) in D if mode == 'T'}
        real = sum(1 for (mode, k), (sp, sol) in D.items() if mode == 'T' and sol > 0)
        spok = all(sp == L.sp5(list(Counter(dict(k)).elements())) for (mode, k), (sp, sol) in D.items())
        line += ' | data: #seq %d same set %s realisable %d first-number==sp5 %s' % (len(theirsT), mineT == theirsT, real, spok)
        for (mode, k), (sp, sol) in D.items():
            if mode == 'T+1':
                line += ' | T5+1 witness %s sols %d sp5-T5=%d' % (' '.join('%d^%d' % kv for kv in k), sol, sp - T)
        if mineT != theirsT: ok = False
    else:
        line += ' | not in data: ' + '; '.join(' '.join('%d^%d' % kv for kv in key(c)) for c in S) if len(S) <= 6 else ''
    print(line, flush=True)
print('all data sets agree:', ok)
