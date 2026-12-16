"""Lower-bound bookkeeping for k=5.  At sp_5 = T5 every vertex has c(d) = d-5 (d<=10), d-11 (d>=11), the total
slack sum c equals s = n mod 6, and the number B of vertices of degree >= 11 equals (n-12-s)/6.  For given n this
lists every degree multiset (degrees 5..16) with those properties and reports whether it passes the
Mondello-Panov test (mpcheck.mp_ok, icosahedral cone metric, theta = d/5).
Usage: python3 mpenum5.py n [n ...]"""
import sys
from mpcheck import mp_dist
def c(d): return d-5 if d<=10 else d-11
def multisets(budget, B):
    # non-5 small vertices (6..10) with total c<=budget, then B big vertices (11..16) using the rest exactly
    smalls=[6,7,8,9,10]; bigs=[11,12,13,14,15,16]
    def gen(items, i, left, count, need_exact):
        if count==0:
            if (not need_exact) or left==0: yield {}
            return
        if i==len(items): return
        d=items[i]
        for k in range(count, -1, -1) if need_exact or True else []:
            pass
        return
    out=[]
    def rec_small(i,left,acc):
        yield dict(acc),left
        for j in range(i,5):
            d=smalls[j]
            if c(d)<=left:
                acc[d]=acc.get(d,0)+1
                yield from rec_small(j,left-c(d),acc)
                acc[d]-=1
                if acc[d]==0: del acc[d]
    def rec_big(i,left,cnt,acc):
        if cnt==0:
            if left==0: yield dict(acc)
            return
        for j in range(i,6):
            d=bigs[j]
            if c(d)<=left:
                acc[d]=acc.get(d,0)+1
                yield from rec_big(j,left-c(d),cnt-1,acc)
                acc[d]-=1
                if acc[d]==0: del acc[d]
    for sm,left in rec_small(0,budget,{}):
        for bg in rec_big(0,left,B,{}):
            yield {**sm,**bg}
for n in map(int,sys.argv[1:]):
    s=n%6; B=(n-12-s)//6
    print('== n',n,'s',s,'B',B)
    for m in multisets(s,B):
        n5=n-sum(m.values())
        if n5<0: continue
        seq={5:n5,**m}
        assert sum(k*(6-d) for d,k in seq.items())==12, seq
        dist=mp_dist(seq)
        print('  ',' '.join(f'{d}:{k}' for d,k in sorted(seq.items())),'mp_dist',dist,'OK' if dist>=1 else 'excluded')
