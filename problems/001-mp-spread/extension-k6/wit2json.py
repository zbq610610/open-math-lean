"""Convert a vgen output file (FACES line) to wit/<name>.json and check it with lib_k (KWIN=k): triangulation of the
sphere, minimum degree >= 5, and print sp_k - T_k.  Usage: KWIN=k python3 wit2json.py vgen_output.txt out.json"""
import sys, json, os
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib_k as L
line = [l for l in open(sys.argv[1]) if l.startswith('FACES')][0]
F = [tuple(map(int, t.split(','))) for t in line.split()[1:]]
deg = L.charcheck(F); assert deg is not None and min(deg.values()) >= 5
c = Counter(deg.values()); n = len(deg)
seq = ' '.join('%d^%d' % kv for kv in sorted(c.items()))
json.dump({'n': n, 'seq': seq, 'faces': [list(f) for f in F], 'source': os.path.basename(sys.argv[1])}, open(sys.argv[2], 'w'))
print(sys.argv[2], 'n', n, seq, 'sp-T', L.spread(c) - L.T(n))
