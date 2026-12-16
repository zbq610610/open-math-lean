"""Binary-icosahedral monodromy test.  Give every face of a triangulation the icosahedral spherical triangle
(angles 2pi/5); vertex v becomes a cone point of angle 2*pi*theta_v, theta_v = d_v/5.  The developing map sends
faces to faces of the icosahedron, so the holonomy lies in the icosahedral group, and the monodromy of the
associated Fuchsian equation y'' + q y = 0 (exponents (1 +- theta)/2) lies in its preimage 2I (order 120) in SU(2).
Local monodromy at v has trace 2cos(pi(theta_v - 1)) (= (-1)^(theta-1) I for integer theta) and the product of
the local monodromies (suitable generators) is I.  So: if the identity is not a product of elements of 2I with
those real parts (one per vertex), no such triangulation exists.  Class sums commute, so the order is irrelevant."""
import sys, re, itertools, math
from fractions import Fraction as Fr
phi=(1+5**0.5)/2
def qmul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
def key(q): return tuple(round(x*1e4) for x in q)
G=set()
for s in itertools.product([1,-1],repeat=4): G.add(key(tuple(x*0.5 for x in s)))
for i in range(4):
    for s in (1,-1):
        v=[0,0,0,0]; v[i]=s; G.add(key(v))
base=[phi/2,0.5,1/(2*phi),0]
evens=[p for p in itertools.permutations(range(4)) if sum(1 for i in range(4) for j in range(i+1,4) if p[i]>p[j])%2==0]
for p in evens:
    for s in itertools.product([1,-1],repeat=3):
        v=[0]*4; vals=[base[0]*s[0],base[1]*s[1],base[2]*s[2],0]
        for i in range(4): v[p[i]]=vals[i]
        G.add(key(v))
import os
GRP=os.environ.get('GRP','I')
if GRP in ('T','O'):
    G=set()
    for sg in itertools.product([1,-1],repeat=4): G.add(key(tuple(x*0.5 for x in sg)))
    for i in range(4):
        for sg in (1,-1):
            v=[0,0,0,0]; v[i]=sg; G.add(key(v))
    if GRP=='O':
        r=2**-0.5
        for i in range(4):
            for j in range(i+1,4):
                for a in (1,-1):
                    for b in (1,-1):
                        v=[0]*4; v[i]=a*r; v[j]=b*r; G.add(key(v))
G=[tuple(x/1e4 for x in k) for k in G]
NDEN={'I':5,'O':4,'T':3}[GRP]; TNUM=int(os.environ.get('TNUM','1'))
assert len(G)=={'I':120,'O':48,'T':24}[GRP], len(G)
idx={key(g):i for i,g in enumerate(G)}
mult=[[idx[key(qmul(a,b))] for b in G] for a in G]
I=idx[key((1,0,0,0))]; MI=idx[key((-1,0,0,0))]
def cls(d):
    t=Fr(TNUM*d,NDEN)-1
    return frozenset(i for i,g in enumerate(G) if abs(g[0]-math.cos(math.pi*t))<1e-3)
def reach(seq):
    R={I}
    for d,c in sorted(seq.items()):
        C=cls(d)
        for _ in range(c):
            R={mult[r][x] for r in R for x in C}
    return R
def ok(seq): return I in reach(seq)
if __name__=='__main__':
    viol=expl=unexpl=0
    for line in sys.stdin:
        m=re.search(r'((?:\d+[:^]\d+ ?)+)\s*(labelled_solutions= ?(\d+))?',line)
        if not m: continue
        seq={}
        for tk in m.group(1).split():
            d,c=map(int,re.split('[:^]',tk)); seq[d]=seq.get(d,0)+c
        o=ok(seq)
        if m.group(3) is None: print(line.strip()[:70],'2I-test','pass' if o else 'EXCLUDED'); continue
        real=int(m.group(3))>0
        if real and not o: viol+=1; print('VIOLATION',line.strip())
        if not real: 
            if o: unexpl+=1
            else: expl+=1
    if viol+expl+unexpl: print('violations',viol,'nonexistent explained',expl,'not explained',unexpl)
