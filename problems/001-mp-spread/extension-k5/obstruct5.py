"""Combined necessary conditions for a degree multiset of a sphere triangulation (all faces made equilateral
spherical triangles with angles 2*pi*t, 1/6 < t < 1/2, so vertex v has cone angle 2*pi*theta_v, theta_v = t*d_v):
 (MP)  Mondello-Panov Theorem A: d_1(theta - 1, Z^n_odd) >= 1, and equality forces coaxial holonomy;
 (CO)  a coaxial metric has a meromorphic 1-form omega = df/f with simple poles of residue +-theta at the points
       sent to 0 or infinity (all non-integer cone points, and possibly integer ones or regular points) and zeros
       of order theta-1 at the other integer cone points; so #poles - sum(zero orders) = 2 and the residues sum to 0;
 (2I)  for t = 1/5 the monodromy lies in the binary icosahedral group (holo2i.py).
excluded(seq) returns a reason string or None.  Rational t = p/q with q <= QMAX are scanned."""
import sys, re, itertools
from fractions import Fraction as Fr
from mpscan import dist
import holo2i
QMAX=30
def coax_ok(seq,t):
    pts=[]
    for d,c in seq.items(): pts+=[t*d]*c
    pts=[x for x in pts if x!=1]
    nonint=[x for x in pts if x.denominator!=1]; ints=[x for x in pts if x.denominator==1]
    N=len(nonint)
    for k in range(len(ints)+1):
        for S in set(itertools.combinations(sorted(ints),k)):
            rest=list(ints)
            for x in S: rest.remove(x)
            r=2-N-k+sum(x-1 for x in rest)
            if r<0: continue
            res=nonint+list(S)+[Fr(1)]*int(r)
            tot=sum(res)
            # subset with sum tot/2
            target=tot/2; sums={Fr(0)}
            for x in res: sums|={s+x for s in sums}
            if target in sums: return True
    return False
def excluded(seq):
    if not holo2i.ok(seq): return '2I'
    for q in range(1,QMAX+1):
        for p in range(1,q):
            t=Fr(p,q)
            if not (Fr(1,6)<t<Fr(1,2)) or t.denominator!=q: continue
            dv=dist(seq,t)
            if dv<1: return 'MP<1 t=%s'%t
            if dv==1 and not coax_ok(seq,t): return 'MP=1+coaxial t=%s'%t
    return None
if __name__=='__main__':
    tot=ex=0
    for line in sys.stdin:
        m=re.search(r'((?:\d+[:^]\d+ ?)+)\s*(labelled_solutions= ?(\d+))?',line)
        if not m: continue
        seq={}
        for tk in m.group(1).split():
            d,c=map(int,re.split('[:^]',tk)); seq[d]=seq.get(d,0)+c
        r=excluded(seq)
        if m.group(3) is not None:
            real=int(m.group(3))>0
            if real and r: print('VIOLATION',line.strip(),r)
            if not real and not r: print('UNEXPLAINED',line.strip())
        else: print(line.strip()[:70].ljust(70),r or 'possible')
