"""Coverage at T12 for k=12 (run from extension-k12): stored graphs wit/ (sp = T12 except at n = 39, 51, 52,
which are excluded below), families of bases/ (step 26: n0 + 26j) and of bases_loop/ as checked in
data/verifybase12_loop_out.txt (n0 + 13t for t even or t >= odd - 1).  Prints the orders 31..399 not covered."""
import glob, json, re, sys
cov = {}
for f in glob.glob('wit/w12_n*.json'):
    n = int(re.search(r'_n(\d+)_', f).group(1)); cov.setdefault(n, 'wit') if n not in (39, 51, 52) else None
NMAX = 1000
for f in glob.glob('bases/*.json'):
    n0 = json.load(open(f))['n']
    for n in range(n0, NMAX, 26): cov.setdefault(n, 'b%d' % n0)
for line in open('data/verifybase12_loop_out.txt'):
    m = re.match(r'capbase12_n(\d+)\.json n0 (\d+) even (\d+) odd (\d+)', line)
    if not m: continue
    n0, e, o = int(m.group(2)), int(m.group(3)), int(m.group(4))
    assert e == 2
    for t in range(0, (NMAX - n0) // 13 + 1):
        if t % 2 == 0 or t >= o: cov.setdefault(n0 + 13 * t, 'd%d' % n0)
exc = set(range(25, 31)) | {39, 51, 52}
miss = [n for n in range(31, 400) if n not in cov and n not in exc]
print('uncovered n in 31..399:', miss)
print('by residue mod 13:', sorted(set(n % 13 for n in miss)))
