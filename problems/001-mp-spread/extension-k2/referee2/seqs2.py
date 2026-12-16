# Independent enumeration: all multisets of degrees >=5 with n entries and sum(6-d)=12, sp_2 <= T(n).
import sys
from math import ceil
def parts(n):
    # n5 = 12 + sum_{d>=7}(d-6) n_d ; choose excess multiset of degrees >=7 with total excess E<=n-12 etc.
    out=[]
    def rec(dmin, rem_vertices, excess, cur):
        # cur: list of degrees >= 7
        n5=12+excess; n6=n-n5-len(cur)
        if n6>=0:
            out.append((n5,n6,tuple(cur)))
        for d in range(dmin, n):  # degree <= n-1
            if 12+excess+(d-6) + len(cur)+1 <= n:
                rec(d, rem_vertices, excess+d-6, cur+[d])
    rec(7,n,0,[])
    return out
def T(n): return -(-(2*n+12)//3)
for n in map(int,sys.argv[1:]):
    res=[]
    for n5,n6,big in parts(n):
        cnt={5:n5,6:n6}
        for d in big: cnt[d]=cnt.get(d,0)+1
        cnt={d:c for d,c in cnt.items() if c}
        sp=max(sum(cnt.get(d+j,0) for j in range(3)) for d in range(5,n))
        if sp<=T(n): res.append(' '.join('%d^%d'%(d,c) for d,c in sorted(cnt.items())))
    print(n,'T',T(n),'count',len(res),'|',' ; '.join(res))
