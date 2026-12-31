"""Coverage for k=14 (run from extension-k14): for each order 12..399 (n != 13) the best known upper bound
sp - T14 in {0, 1} from: trivial bounds (sp <= n), stored graphs wit/ (0) and wit_plus1/ (1), the families of
bases/ (0, n0 + 30j), bases_loop/ (0, n0 + 15t, a loop through the first band) and bases_plus1/ (1, n0 + 15t, a
loop through the first band; data/verifybase14_*_out.txt).  Prints the orders with no bound <= T+1 and the orders
with bound T+1 that are not excluded at T by the Mondello-Panov theorem (n = 27..31, 13 mod 30) or by n = 32."""
import glob, json, re
T = lambda n: -(-(14 * n + 12) // 15)
best = {}
def put(n, d):
    if n not in best or d < best[n]: best[n] = d
for n in range(12, 400):
    if n == 13: continue
    if n - T(n) <= 1: put(n, n - T(n))
for d, dirn in ((0, 'wit'), (1, 'wit_plus1')):
    for f in glob.glob(dirn + '/w14_n*.json'): put(int(re.search(r'_n(\d+)_', f).group(1)), d)
for d, dirn, step in ((0, 'bases', 30), (0, 'bases_loop', 15), (1, 'bases_plus1', 15)):
    for f in glob.glob(dirn + '/*.json'):
        n0 = json.load(open(f))['n']
        for n in range(n0, 400, step): put(n, d)
excl = lambda n: (n % 30 in (27, 28, 29, 0, 1) and n >= 27) or (n % 30 == 13 and n >= 43) or n == 32
none = [n for n in range(12, 400) if n != 13 and n not in best]
open_ = [n for n in range(12, 400) if best.get(n) == 1 and not excl(n)]
print('no bound <= T+1:', none)
print('T+1 known, T not excluded:', open_)
from collections import defaultdict
by = defaultdict(list)
for n in open_: by[n % 30].append(n)
for r in sorted(by): print('  residue', r, 'mod 30:', by[r][:5], '...' if len(by[r]) > 5 else '')
