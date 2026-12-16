# all degree sequences (min degree 5, n vertices, sum(6-d)=12) with sp_2 <= T(n)
from collections import Counter
T=lambda n:-(-(2*n+12)//3)
def parts(total, maxpart):
    # multisets of excess values e=d-6>=1 summing to total
    if total==0: yield []; return
    for e in range(min(total,maxpart),0,-1):
        for r in parts(total-e,e): yield [e]+r
def seqs(n):
    out=[]
    for n5 in range(12,n+1):
        ex=n5-12
        for p in parts(ex,ex if ex else 1):
            n6=n-n5-len(p)
            if n6<0: continue
            c=Counter({5:n5}); 
            if n6: c[6]=n6
            for e in p: c[6+e]+=1
            out.append(c)
    return out
def sp(c): return max(c[d]+c[d+1]+c[d+2] for d in range(3,max(c)+1))
def fmt(c): return ' '.join('%d^%d'%(d,k) for d,k in sorted(c.items()))
for n in range(12,27):
    L=[c for c in seqs(n) if sp(c)<=T(n)]
    print(n,'T',T(n),' ; '.join(fmt(c) for c in sorted(L,key=fmt)))
