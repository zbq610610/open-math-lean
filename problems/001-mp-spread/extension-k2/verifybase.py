"""Verify the P6-tube recorded in a base file (its 'rings') with the pattern P6 exactly as printed in paper-k2,
build G_t for 0 <= t <= TMAX by the insertion of paper-k2 Section 3, and check each G_t: sphere triangulation
(face-set characterization incl. connectivity), degree multiset = base + t*{5^4,8^2}, min degree 5,
sp_2(G_t) = ceil((2n+12)/3).  Exits nonzero on any failure.  Usage: python3 verifybase.py TMAX data/base_n*.json"""
import sys, json
from collections import Counter
T_MAX=int(sys.argv[1]); files=sys.argv[2:]
sys.argv=['x','6','5,5,5,5,8,8','0']
exec(open('findtube.py').read().split('for line in sys.stdin')[0])
TMAX=T_MAX
P6=[('a0','a1','b0'),('a1','a2','b0'),('a2','b0','b1'),('a2','a3','b1'),('a3','b1','b2'),('a3','b2','b3'),
    ('a3','a4','b3'),('a4','a5','b3'),('a5','b3','b4'),('a0','a5','b4'),('a0','b4','b5'),('a0','b0','b5')]
P=[frozenset((s[0],int(s[1])) for s in t) for t in P6]
lam=(8,5,5,8,5,5)
bad=0
for fn in files:
    d=json.load(open(fn)); F=[tuple(f) for f in d['faces']]; R0,R1,R2=d['rings']
    Fs=set(frozenset(f) for f in F)
    asg={(k,i):d['rings'][k][i] for k in range(3) for i in range(6)}
    ok=all(f in Fs for f in band(P,R0,R1)+band(P,R1,R2)) and len(set(R0+R1+R2))==18
    base=Counter(charcheck(F).values())
    for t in range(TMAX+1):
        dg=charcheck(family(F,P,asg,t))
        if isinstance(dg,str): ok=False; break
        c=Counter(dg.values()); n=len(dg)
        if c!=base+Counter({5:4*t,8:2*t}) or min(c)<5 or max(sum(c[a+j] for j in range(3)) for a in c)!=-(-(2*n+12)//3): ok=False; break
    print(fn,'stored rings',d['rings'],'P6 bands present and G_t ok for t<=%d'%TMAX if ok else 'FAIL'); bad+=not ok
print('bad',bad); sys.exit(1 if bad else 0)
