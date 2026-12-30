"""For each graph given (JSON with 'faces'), print the order n, W - T13(n) with W = number of vertices of degree
5..18, and sp_13 - T13(n).  Usage: python3 window13.py bases_plus1/*.json"""
import json, sys
from collections import Counter
T = lambda n: -(-(13 * n + 12) // 14)
for f in sys.argv[1:]:
    E = set()
    for a, b, c in json.load(open(f))['faces']:
        for x, y in ((a, b), (b, c), (a, c)): E.add(frozenset((x, y)))
    deg = Counter(v for e in E for v in e); cnt = Counter(deg.values()); n = len(deg)
    W = sum(cnt[d] for d in range(5, 19))
    sp = max(sum(cnt.get(a + j, 0) for j in range(14)) for a in range(5, 40))
    print(f, 'n', n, 'W-T', W - T(n), 'sp-T', sp - T(n))
