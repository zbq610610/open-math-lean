import sys, itertools, random; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chk import *
from pat import checkpat
def bands(m):
    out=set()
    for pos in itertools.combinations(range(2*m),m):
        w=['B']*(2*m)
        for p in pos: w[p]='A'
        for off in range(m):
            i=0;j=off;P=[]
            for s in w:
                if s=='A': P.append((('a',i%m),('a',(i+1)%m),('b',j%m))); i+=1
                else: P.append((('a',i%m),('b',j%m),('b',(j+1)%m))); j+=1
            if len(set(frozenset(t) for t in P))!=2*m: continue
            try: lam=checkpat(P,m)
            except AssertionError: continue
            out.add(frozenset(frozenset(t) for t in P))
    return [ [tuple(t) for t in P] for P in out]
def band(P,R,S): return set(frozenset((R if c=='a' else S)[i] for c,i in t) for t in P)
random.seed(1)
for m in (3,4,5):
    Bs=bands(m); print('m',m,'patterns',len(Bs))
    for P in Bs:
        lam=checkpat(P,m)
        R=[list(range(k*m,(k+1)*m)) for k in range(3)]
        c0,c2=3*m,3*m+1
        F=band(P,R[0],R[1])|band(P,R[1],R[2])
        F|={frozenset({c0,R[0][i],R[0][(i+1)%m]}) for i in range(m)}
        F|={frozenset({c2,R[2][i],R[2][(i+1)%m]}) for i in range(m)}
        deg0,msg=char(F); assert msg=='ok',(m,msg)
        n0=len(deg0); C=F-band(P,R[0],R[1])-band(P,R[1],R[2])
        for t in range(0,5):
            rings=R+[list(range(n0+(k-3)*m,n0+(k-2)*m)) for k in range(3,3+t)]
            phi={R[2][i]:rings[2+t][i] for i in range(m)}
            Ft=set(frozenset(phi.get(x,x) for x in c) for c in C)
            for k in range(0,2+t): Ft|=band(P,rings[k],rings[k+1])
            deg,msg=char(Ft); assert msg=='ok',(m,t,msg)
            exp=Counter(deg0.values())
            for x in lam: exp[x]+=t
            assert Counter(deg.values())==exp and len(Ft)==len(F)+2*m*t
    print(' all ok')
