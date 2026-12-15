import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chk import *
from pat import pats
def band(P,R,S):
    return set(frozenset((R if c=='a' else S)[i] for c,i in t) for t in P)
bases=[('base_n31.json','P4'),('base_n32.json','P4'),('base_n33.json','P4'),('n38_57_tube8_example.json','P8'),('n38_57_tube8_labelled.txt','P8'),('n42_57_tube8_example.json','P8p'),('n42_57_tube8_labelled.txt','P8p')]
TMAX=int(sys.argv[1])
for f,pn in bases:
    F=load(f); P,m=pats[pn]
    deg0,msg=char(F); assert msg=='ok',(f,msg)
    n0=len(deg0)
    R=[list(range(k*m,(k+1)*m)) for k in range(3)]
    B=band(P,R[0],R[1])|band(P,R[1],R[2])
    assert B<=F,(f,'tube missing')
    C=F-B
    both=[c for c in C if c&set(R[0]) and c&set(R[2])]
    r1=[c for c in C if c&set(R[1])]
    lamdeg=[deg0[x] for x in R[1]]
    for t in range(0,TMAX+1):
        rings=R+[list(range(n0+(k-3)*m,n0+(k-2)*m)) for k in range(3,3+t)]
        phi={R[2][i]:rings[2+t][i] for i in range(m)}
        Ft=set(frozenset(phi.get(x,x) for x in c) for c in C)
        assert len(Ft)==len(C)
        for k in range(0,2+t): Ft|=band(P,rings[k],rings[k+1])
        assert len(Ft)==len(F)+2*m*t
        deg,msg=char(Ft); assert msg=='ok',(f,t,msg)
        n=len(deg); assert n==n0+m*t
        exp=Counter(deg0.values())
        for x in lamdeg: exp[x]+=t
        assert Counter(deg.values())==exp
        assert min(deg.values())==5 and sp1(deg)==T(n),(f,t)
    print(f,pn,'n0',n0,'R1 deg',lamdeg,'caps meeting R0&R2',len(both),'caps meeting R1',len(r1),'t<=%d OK'%TMAX)
