"""Second check of the k=1 examples: build each graph with k1family.build, then let the
separately written C checker (../code/independent/verify.c, compiled to ./vc) decide whether
it is a sphere triangulation with min degree >= 5, and compute sp_1 from the C program's
degree histogram.  Usage: gcc -O2 -o vc ../code/independent/verify.c && python3 independent_check.py"""
import json, sys, subprocess, re, glob, os
here = os.path.dirname(os.path.abspath(__file__))
sys.argv = ['x', '0']
exec(open(os.path.join(here, 'k1family.py')).read().split("T=int(sys.argv[1])")[0])
bad = cnt = 0
for p in sorted(glob.glob(os.path.join(here, 'data/*.json'))):
    base = json.load(open(p)); T = 30 if 'base_' in p else 0
    for t in range(T + 1):
        G, n = build(base, t) if T else (faces_of(base['darts']), base['n'])
        inp = "%d %d\n" % (n, 3 * len(G)) + "".join(
            "%d %d %d\n%d %d %d\n%d %d %d\n" % (a, b, c, b, c, a, c, a, b) for a, b, c in G)
        out = subprocess.run(['./vc'], input=inp, capture_output=True, text=True).stdout
        if 'OK sphere_triangulation=yes' not in out:
            bad += 1; print('FAIL', p, t, out[-300:]); continue
        h = {int(a): int(b) for a, b in re.findall(r'(\d+):(\d+)', out.split('}')[0])}
        sp1 = max(h.get(d, 0) + h.get(d + 1, 0) for d in h)
        # final formula T(n) + [n in E]; the superseded *_x bases and small_n30 (found before n30_57) give T(n) + 1
        tgt = -(-(n + 12) // 2) + (1 if n in (14, 15, 17, 18, 22, 26) or '_x' in p or 'small_n30' in p else 0)
        if sp1 != tgt: bad += 1; print('sp mismatch', p, t, sp1, tgt)
        cnt += 1
print('checked', cnt, 'bad', bad)
