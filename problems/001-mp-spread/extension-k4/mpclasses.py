"""For each n, list the degree sequences that the window identity allows at sp_4 = T4 (all degrees 5..14,
sum of c(d) = s) and test them with the Mondello-Panov constraint (mpcheck.py).  Prints n mod 10 classes where some
sequence passes.  Usage: python3 mpclasses.py NMAX"""
import sys, itertools
from mpcheck import mp_ok
def parts(s,mx=4):
    if s==0: yield []; return
    for p in range(min(s,mx),0,-1):
        for r in parts(s-p,p): yield [p]+r
NMAX=int(sys.argv[1]); summary={}
for n in range(12,NMAX+1):
    s=(n-2)%5; passing=[]
    for P in parts(s):
        for hi in itertools.product((0,1),repeat=len(P)):
            bad=[5+c+5*h for c,h in zip(P,hi)]
            rest=6*n-12-sum(bad); m=n-len(P)
            if (rest-5*m)%5 or rest<5*m: continue
            n10=(rest-5*m)//5; n5=m-n10
            if n5<0: continue
            seq={5:n5,10:n10}
            for d in bad: seq[d]=seq.get(d,0)+1
            seq={d:c for d,c in seq.items() if c}
            if mp_ok(seq): passing.append(seq)
    summary.setdefault(n%10,set()).add(bool(passing))
print({r:sorted(v) for r,v in sorted(summary.items())})
