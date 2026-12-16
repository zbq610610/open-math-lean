"""Mondello-Panov holonomy constraint applied to triangulations: a triangulation of the sphere with every face an
icosahedral spherical triangle (angles 2pi/5) is a spherical cone metric with cone angle 2pi*d_v/5 at v, so
d_1(theta - 1, Z^n_odd) >= 1 with theta_v = d_v/5.  mp_ok(seq) tests this for a degree sequence {d: count}."""
from fractions import Fraction as Fr
def mp_dist(seq):
    s=Fr(0); par=0; best=None
    for d,c in seq.items():
        x=Fr(d-5,5); r=round(x) if x-int(x)!=Fr(1,2) else int(x)
        r=int(r); e=abs(x-r)
        s+=c*e; par+=c*r
        flip=1-2*e
        if c and (best is None or flip<best): best=flip
    return s if par%2 else s+best
def mp_ok(seq): return mp_dist(seq)>=1
if __name__=='__main__':
    import sys,re
    viol=0; expl=0; unexpl=0
    for f in sys.argv[1:]:
        for line in open(f):
            m=re.search(r'((?:\d+:\d+ ?)+)\s*labelled_solutions= ?(\d+)',line)
            if not m: continue
            seq={}
            for t in m.group(1).split():
                d,c=map(int,t.split(':')); seq[d]=seq.get(d,0)+c
            real=int(m.group(2))>0; ok=mp_ok(seq)
            if real and not ok: viol+=1; print('VIOLATION',line.strip())
            if not real: 
                if ok: unexpl+=1
                else: expl+=1
    print('violations',viol,'nonexistent explained',expl,'not explained',unexpl)
