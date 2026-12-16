"""Mondello-Panov test over the whole family of equilateral spherical metrics: give every face angles 2*pi*t
(1/6 < t < 1/2), so vertex v gets cone angle 2*pi*t*d_v.  If d_1(theta-1, Z^n_odd) < 1 for some t, no triangulation
with that degree multiset exists.  Scans rational t = p/q (q <= QMAX) and reports the best (smallest) distance."""
import sys
from fractions import Fraction as Fr
def dist(seq,t):
    s=Fr(0); par=0; best=None
    for d,c in seq.items():
        x=t*d-1; r=(x.numerator*2+x.denominator)//(2*x.denominator)   # round half up
        e=abs(x-r); s+=c*e; par+=c*r
        flip=1-2*e
        if best is None or flip<best: best=flip
    return s if par%2 else s+best
def scan(seq,QMAX=60):
    best=None
    for q in range(1,QMAX+1):
        for p in range(1,q):
            t=Fr(p,q)
            if not (Fr(1,6)<t<Fr(1,2)): continue
            dv=dist(seq,t)
            if best is None or dv<best[0]: best=(dv,t)
    return best
if __name__=='__main__':
    import re
    for line in sys.stdin:
        m=re.search(r'((?:\d+:\d+ ?)+)',line)
        if not m: continue
        seq={}
        for tk in m.group(1).split():
            d,c=map(int,tk.split(':')); seq[d]=seq.get(d,0)+c
        b=scan(seq)
        print(line.rstrip()[:60].ljust(60),'best',b[0],'at t',b[1],'EXCLUDED' if b[0]<1 else '')
