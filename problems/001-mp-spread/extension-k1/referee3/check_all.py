import sys, glob
sys.path.insert(0,'/tmp/referee3/mine')
from sphere import *
from collections import Counter
for p in sorted(glob.glob('/tmp/referee3/ext/data/*.json'))+sorted(glob.glob('/tmp/referee3/ext/data/n3*_labelled*.txt')):
    tris, n = load(p)
    try:
        deg = verify(tris, n)
    except AssertionError as e:
        print(p, 'FAIL', e); continue
    n=len(deg); c=Counter(deg)
    print(p.split('/')[-1], 'n=',n, 'F=',len(tris), dict(sorted(c.items())), 'mindeg',min(deg),'sp1=',sp1(deg),'T(n)=',T(n))
