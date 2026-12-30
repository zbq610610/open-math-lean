"""Coverage at T13 for k=13 (run from extension-k13): stored graphs wit/ with spread T13 (as recorded by chk13.py:
all stored graphs except those listed in PLUS1) and the families of bases/ (n0 + 28j, closed walks of length 2,
see data/verifybase13_out.txt).  Prints the orders 32..399 that are not covered, by residue mod 28."""
import glob, json, re
PLUS1 = set()
cov = {}
for f in glob.glob('wit/w13_n*.json'):
    n = int(re.search(r'_n(\d+)_', f).group(1))
    if n not in PLUS1: cov.setdefault(n, 'wit')
for f in glob.glob('bases/*.json'):
    n0 = json.load(open(f))['n']
    for n in range(n0, 1000, 28): cov.setdefault(n, 'b%d' % n0)
miss = [n for n in range(32, 400) if n not in cov]
print('uncovered n in 32..399:', miss)
from collections import defaultdict
by = defaultdict(list)
for n in miss: by[n % 28].append(n)
for r in sorted(by): print('residue', r, 'mod 28:', by[r][:6], '...' if len(by[r]) > 6 else '')
