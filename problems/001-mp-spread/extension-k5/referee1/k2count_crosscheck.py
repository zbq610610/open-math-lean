"""Cross-check of Table tab:small for n<=24 against the complete per-sequence counts made for the k=2 paper
(../../extension-k2/referee1/count_*.txt: vgen run on EVERY degree sequence, isomorphism classes counted).
A081621 values from oeis.org/A081621 (fetched 2026-12-17): 12:1 13:0 14:1 15:1 16:3 17:4 18:12 19:23 20:73 21:192
22:651 23:2070 (24: not shown on the fetched page; 7290 from the referee's memory, unconfirmed)."""
import re, sys, glob
sys.path.insert(0, '.')
import r1lib as L
from collections import Counter, defaultdict
OEIS = {12: 1, 13: 0, 14: 1, 15: 1, 16: 3, 17: 4, 18: 12, 19: 23, 20: 73, 21: 192, 22: 651, 23: 2070, 24: 7290}
base = '../../extension-k2/referee1/'
for f in ['count_d0max.txt', 'count_d05.txt', 'count_nogenus.txt', 'count_d0max_23_24.txt']:
    tot = Counter(); iso = defaultdict(dict)
    for line in open(base + f):
        m = re.match(r'n=(\d+) ((?:\d+\^\d+ )+)\s*sp2=\d+ iso_classes=(\d+)', line)
        if not m: continue
        n = int(m.group(1)); seq = Counter({int(a): int(b) for a, b in (x.split('^') for x in m.group(2).split())})
        tot[n] += int(m.group(3)); iso[n][tuple(sorted(seq.items()))] = int(m.group(3))
    print(f, 'totals vs A081621:', {n: (tot[n], OEIS.get(n)) for n in sorted(tot)})
    for n in sorted(iso):
        T = L.T5(n)
        k5 = {k: v for k, v in iso[n].items() if L.sp5(list(Counter(dict(k)).elements())) <= T}
        if n >= 18:
            print('   n=%d: #seq with sp5<=T5: %d, realisable: %d, iso classes: %s' % (n, len(k5), sum(1 for v in k5.values() if v), sorted(k5.values(), reverse=True)[:5]))
