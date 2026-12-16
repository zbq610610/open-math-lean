"""Referee 1: independent enumeration of degree sequences (no use of allseq_k.py).
A degree sequence of a triangulation of order n with min degree >= 5 is a multiset of n integers in [5, n-1]
with sum 6n-12, i.e. a partition of n-12 into at most n parts (d-5) each <= n-6.
(1) For each n in 12..33: list sequences with max_d (n_d+..+n_{d+3}) <= T3(n), compare with Table 2 for n in X,
    and with the sequence lists in data/small_k3.txt (n <= 28) and data/vgen_k3.txt (n = 32, 33).
(2) For n <= 32: list sequences with all degrees = 1 (mod 4), compare with data/mod4.txt.
Usage: python3 -I enumseq.py DATA_DIR TEX
"""
import sys, re, os
from collections import Counter
DATA, TEX = sys.argv[1], sys.argv[2]


def partitions(n, maxpart, maxlen):
    if n == 0:
        yield []
        return
    if maxlen == 0:
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p, maxlen - 1):
            yield [p] + rest


def seqs(n):
    for p in partitions(n - 12, n - 6, n):
        degs = [5 + x for x in p] + [5] * (n - len(p))
        yield Counter(degs)


def T3(n):
    return -(-(3 * n + 12) // 4)


def sp3(c):
    return max(sum(c[d + j] for j in range(4)) for d in range(5, max(c) + 1))


def key(c):
    return ' '.join('%d^%d' % (d, c[d]) for d in sorted(c) if c[d])


def parse_table2():
    s = open(TEX).read()
    i = s.index('label{tab:exc}')
    j = s.rindex('\\midrule', 0, i)
    k = s.index('\\bottomrule', j)
    out = {}
    for row in s[j + 8:k].split('\\\\'):
        cells = [c.strip() for c in row.split('&')]
        if len(cells) < 3:
            continue
        n = int(cells[0])
        out[n] = (int(cells[1]), set(' '.join('%s^%s' % p for p in re.findall(r'(\d+)\^\{(\d+)\}', q))
                                     for q in cells[2].split(',')))
    return out


def colon_to_key(q):
    c = Counter()
    for w in q.split():
        d, k = w.split(':')
        c[int(d)] += int(k)
    return key(c)


X = {16, 17, 18, 19, 24, 25, 26, 32, 33}
tab2 = parse_table2()
print('Table 2 parsed n =', sorted(tab2))
bad = 0
# small_k3.txt lists, per n, the sequences at T3 (before any '-- none' line)
small = {}
cur = None
for line in open(os.path.join(DATA, 'small_k3.txt')):
    m = re.match(r'== n (\d+) T3 (\d+)', line)
    if m:
        cur = int(m.group(1)); small[cur] = set(); stop = False; continue
    if line.startswith('--'):
        stop = True; continue
    m = re.match(r'(\d+) ((?:\d+:\d+ ?)+) labelled', line)
    if m and not stop:
        small[cur].add(colon_to_key(m.group(2)))
vg = {}
for line in open(os.path.join(DATA, 'vgen_k3.txt')):
    m = re.match(r'(\d+) ((?:\d+:\d+ ?)+)=> RESULT', line)
    if m:
        vg.setdefault(int(m.group(1)), set()).add(colon_to_key(m.group(2)))
for n in range(12, 34):
    if n == 13:
        pass
    S = sorted((key(c) for c in seqs(n) if sp3(c) <= T3(n)))
    # cross-check with the cost formula of Lemma 2
    for c in seqs(n):
        cost = sum((d - 5 if d <= 8 else d - 9) * k for d, k in c.items())
        W = sum(c[d] for d in (5, 6, 7, 8))
        assert 4 * W - 3 * n - 12 == cost
    print('n=%d T3=%d  #seq with sp3<=T3: %d  %s' % (n, T3(n), len(S), ', '.join(S)))
    if n in X:
        if n not in tab2 or tab2[n][0] != T3(n) or tab2[n][1] != set(S):
            print('   TABLE 2 MISMATCH', tab2.get(n)); bad += 1
    if n <= 28 and n != 13:
        if small.get(n) != set(S):
            print('   small_k3.txt list differs:', small.get(n)); bad += 1
    if n in (32, 33):
        if not set(S) <= vg.get(n, set()):
            print('   vgen_k3.txt lacks', set(S) - vg.get(n, set())); bad += 1
print('Table 2 rows not in X:', set(tab2) - X)
print()
print('All-degrees = 1 (mod 4) sequences:')
for n in range(12, 33):
    S = [key(c) for c in seqs(n) if all(d % 4 == 1 for d in c if c[d])]
    if S:
        print('n=%d: %s' % (n, ', '.join(S)))
print('bad', bad)
