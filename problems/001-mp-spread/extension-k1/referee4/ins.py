import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pat import *
from chk import sp1, T, seqstr
from collections import Counter
pats={'P4':(parse(P4),4),'P8':(parse(P8),8),"P8'":(parse(P8p),8)}
def band(P,R,S):
    return [frozenset((R if c=='a' else S)[i] for c,i in t) for t in P]
for f,pn in [('base_n31.json','P4'),('base_n32.json','P4'),('base_n33.json','P4'),('n38_57_tube8_labelled.txt','P8'),('n42_57_tube8_labelled.txt',"P8'")]:
    F,_=load(D+f); P,m=pats[pn]; F=[frozenset(x) for x in F]
    n0=len(set().union(*F))
    R=[list(range(k*m,(k+1)*m)) for k in range(3)]
    B=set(band(P,R[0],R[1]))|set(band(P,R[1],R[2]))
    C=[x for x in F if x not in B]
    both=[sorted(x) for x in C if x&set(R[0]) and x&set(R[2])]
    capR1=[x for x in C if x&set(R[1])]
    deg=check(F); lam=[deg[v] for v in R[1]]
    print(f,'n0',n0,'caps',len(C),'caps meeting R0&R2:',len(both),'caps meeting R1:',len(capR1),'R1 degrees',lam)
    for t in range(0,9):
        rings=[R[0],R[1]]+[list(range(n0+(k-3)*m, n0+(k-2)*m)) for k in range(3,3+t)]
        rings.insert(2,R[2]) if False else None
        rings=[R[0],R[1],R[2]]+[list(range(n0+(k-3)*m,n0+(k-2)*m)) for k in range(3,3+t)]
        phi={R[2][i]:rings[2+t][i] for i in range(m)}
        Ft=[frozenset(phi.get(v,v) for v in x) for x in C]
        for k in range(0,2+t): Ft+=band(P,rings[k],rings[k+1])
        d=check(Ft); n=len(d)
        c=Counter(d.values())-Counter(deg.values())
        assert n==n0+m*t and sp1(d)==T(n) and min(d.values())==5, (t,n,sp1(d),T(n))
    print('  t=0..8 ok')
