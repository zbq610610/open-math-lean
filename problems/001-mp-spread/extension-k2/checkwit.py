"""Check every witness and base file in data/: sphere triangulation (face-set characterization), min degree >= 5,
and sp_2 = T(n) + [n in X2], X2 = {15,16,17,19,22}, T(n) = ceil((2n+12)/3).  Usage: python3 checkwit.py data/*.json"""
import sys, json
from collections import Counter
sys.argv, files = sys.argv[:1] + ['6', '5,5,5,5,8,8', '0'], sys.argv[1:]
exec(open('findtube.py').read().split('for line in sys.stdin')[0])
bad = 0
for fn in files:
    if not fn.endswith('.json'): continue
    d = json.load(open(fn)); deg = charcheck(d['faces'])
    if isinstance(deg, str): print(fn, 'NOT A TRIANGULATION', deg); bad += 1; continue
    n = len(deg); c = Counter(deg.values()); sp = max(sum(c[a + j] for j in range(3)) for a in c)
    want = -(-(2 * n + 12) // 3) + (n in (15, 16, 17, 19, 22))
    ok = min(c) >= 5 and sp == want
    bad += not ok
    print(fn, 'n', n, 'degrees', ' '.join('%d^%d' % x for x in sorted(c.items())), 'sp2', sp, 'want', want, 'ok' if ok else 'BAD')
print('files', len(files), 'bad', bad)
