"""k=3: check single witness files data/witness4_n*.json ({"seq","faces"}): the faces form a triangulation of the
sphere (charcheck from findtube.py: every edge in exactly two faces, every vertex link one cycle, Euler, connected),
the degree multiset equals "seq", minimum degree >= 5, and sp_4 = ceil((4n+12)/5) + excess (field "excess", default 0).  Exits nonzero on failure.
Usage: python3 checkwit3.py data/witness4_n*.json"""
import sys, json
from collections import Counter
files=sys.argv[1:]
sys.argv=['x','8','5,5,5,5,5,5,9,9','0']
exec(open('findtube.py').read().split('for line in sys.stdin')[0])
bad=0
for fn in files:
    d=json.load(open(fn)); F=[tuple(f) for f in d['faces']]
    n=len({v for f in F for v in f})
    ok=charcheck(F)
    deg=Counter(); [deg.update(f) for f in F]   # a vertex of degree d lies in d faces
    c=Counter(deg.values())
    seq=' '.join(f'{k}^{c[k]}' for k in sorted(c))
    sp4=max(sum(c.get(d+j,0) for j in range(5)) for d in range(3,max(c)+1))
    T4=-(-(4*n+12)//5)
    good = ok and seq==d['seq'] and min(c)>=5 and sp4==T4+d.get('excess',0)
    bad+= not good
    print(fn,'n',n,seq,'sp4',sp4,'T4',T4,'excess',d.get('excess',0),'ok' if good else 'BAD')
print('files',len(files),'bad',bad); sys.exit(1 if bad else 0)
