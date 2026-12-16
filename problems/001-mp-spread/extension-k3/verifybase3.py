"""k=3: verify a base file (faces, rings R0,R1,R2 of length 8, pattern P as list of triples of symbols
['a',i]/['b',j]): the bands P(R0,R1), P(R1,R2) are faces, the 24 ring vertices are distinct, and for 0<=t<=TMAX the
graph G_t (paper-k2 Section 3 insertion) is a sphere triangulation (charcheck incl. connectivity) with degree multiset
base + t*lambda_P, minimum degree 5 and sp_3(G_t) = ceil((3n+12)/4) + excess (field "excess" of the file, default 0).  Exits nonzero on failure.
Usage: python3 verifybase3.py TMAX data/base3_n*.json"""
import sys, json
from collections import Counter
T_MAX=int(sys.argv[1]); files=sys.argv[2:]
sys.argv=['x','8','5,5,5,5,5,5,9,9','0']
exec(open('findtube.py').read().split('for line in sys.stdin')[0])
TMAX=T_MAX; bad=0
for fn in files:
    d=json.load(open(fn)); F=[tuple(f) for f in d['faces']]; R0,R1,R2=d['rings']
    P=[frozenset((s[0],int(s[1])) for s in t) for t in d['pattern']]
    lam=Counter(d['lambda'])
    Fs=set(frozenset(f) for f in F)
    asg={(k,i):d['rings'][k][i] for k in range(3) for i in range(8)}
    ok=all(f in Fs for f in band(P,R0,R1)+band(P,R1,R2)) and len(set(R0+R1+R2))==24
    base=Counter(charcheck(F).values())
    for t in range(TMAX+1):
        dg=charcheck(family(F,P,asg,t))
        if isinstance(dg,str): ok=False; break
        c=Counter(dg.values()); n=len(dg)
        if c!=base+Counter({x:t*y for x,y in lam.items()}) or min(c)<5 or max(sum(c[a+j] for j in range(4)) for a in c)!=-(-(3*n+12)//4)+d.get('excess',0): ok=False; break
    print(fn,'n0',len(charcheck(F)),'seq',' '.join('%d^%d'%x for x in sorted(base.items())),('excess %d, '%d.get('excess',0))+'tube ok, G_t ok for t<=%d'%TMAX if ok else 'FAIL'); bad+=not ok
print('bad',bad); sys.exit(1 if bad else 0)
