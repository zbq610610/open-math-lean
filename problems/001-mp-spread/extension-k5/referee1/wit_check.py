"""Check every witness file in ../wit with the referee's sphere test; compare the degree sequence with the
file name / 'seq' field, compute sp_5 - T5.  Also check provenance of bases_plus1 n43 -> n44 by contraction."""
import sys, json, glob, os, re
sys.path.insert(0, '.')
import r1lib as L
from collections import Counter
def fmt(c): return ' '.join('%d^%d' % (d, c[d]) if c[d] > 1 else '%d' % d for d in sorted(c))
for f in sorted(glob.glob('../wit/*.json')):
    b = os.path.basename(f)
    if os.path.getsize(f) == 0:
        print(b, 'EMPTY FILE (0 bytes)'); continue
    w = json.load(open(f)); F = w['faces']
    deg, why = L.sphere_test(F)
    if deg is None:
        print(b, 'FAIL', why); continue
    c = Counter(deg.values()); n = len(deg)
    m = re.match(r'q_n(\d+)_(.*)\.json', b)
    if m:
        named = Counter({int(x.split('-')[0]): int(x.split('-')[1]) for x in m.group(2).split('_')})
        agree = (named == c and int(m.group(1)) == n)
    else:
        named = Counter({int(x.split('^')[0]): int(x.split('^')[1]) if '^' in x else 1 for x in w['seq'].split()})
        agree = (named == c)
    print('%-40s n=%d seq %-28s mindeg %d sp5-T5=%d name/seq agrees %s' % (b, n, fmt(c), min(c), L.sp5(list(deg.values())) - L.T5(n), agree))
# provenance of splitbase5_n44
a = json.load(open('../bases_plus1/splitbase5_n43.json'))['faces']; b = json.load(open('../bases_plus1/splitbase5_n44.json'))['faces']
A = {frozenset(x) for x in a}; nv = 43
nb = {u for f in b if nv in f for u in f if u != nv}
hit = []
for v in nb:
    C = set()
    for f in b:
        g = frozenset(v if x == nv else x for x in f)
        if len(g) == 3: C.add(g)
    if C == A: hit.append(v)
print('splitbase5_n44 = splitbase5_n43 with one vertex split (same labels):', bool(hit), hit)
a = json.load(open('../bases_plus1/splitbase5_n42.json'))['faces']; b = json.load(open('../bases_plus1/splitbase5_n43.json'))['faces']
A = {frozenset(x) for x in a}; nv = 42
nb = {u for f in b if nv in f for u in f if u != nv}
hit = [v for v in nb if {frozenset(v if x == nv else x for x in f) for f in b if len({v if x == nv else x for x in f}) == 3} == A]
print('splitbase5_n43 = splitbase5_n42 with one vertex split (same labels):', bool(hit), hit)
