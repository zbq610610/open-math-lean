"""Referee 3: sanity test of the argument of Proposition prop:p9 (equality in MP Theorem A => coaxial holonomy =>
omega=df/f meromorphic with simple poles; non-integer cone points are poles with residue +-theta; integer cone
points (theta>=2) are zeros of order theta-1 or poles with residue +-theta; smooth points are poles with residue +-1 or
regular; #poles = #zeros + 2; residues sum to 0).  For every degree sequence decided by exhaustive search (the six data
files named in the paper), with distance exactly 1, test whether this necessary condition can be met.
It must never fail for a realisable sequence."""
import re, sys, itertools
from fractions import Fraction as Fr
from collections import Counter
def dist(seq):  # exact l1 distance to odd integer vectors by DP over parity (does not use Lemma dist)
    best={0:Fr(0),1:None}
    for d,c in seq.items():
        x=Fr(d-5,5)
        cands=[(abs(x-y),y%2) for y in range(int(x)-3,int(x)+4)]
        c0=min(v for v,p in cands if p==0); c1=min(v for v,p in cands if p==1)
        for _ in range(c):
            nb={0:None,1:None}
            for p,v in best.items():
                if v is None: continue
                for cost,q in ((c0,0),(c1,1)):
                    t=v+cost; k=(p+q)%2
                    if nb[k] is None or t<nb[k]: nb[k]=t
            best=nb
    return best[1]
def coaxial_feasible(seq):
    cone=[(Fr(d,5),c) for d,c in seq.items() if d!=5]
    # for each type: choose (#plus,#minus,#zero) ; zero only if integer theta>=2
    opts=[]
    for th,c in cone:
        o=[]
        for p in range(c+1):
            for m in range(c-p+1):
                z=c-p-m
                if z and (th.denominator!=1 or th<2): continue
                o.append((th*(p-m), p+m, z*(th-1)))
        opts.append(o)
    for combo in itertools.product(*opts):
        R=sum(x[0] for x in combo); P=sum(x[1] for x in combo); Z=sum(x[2] for x in combo)
        if R.denominator!=1: continue
        k=Z+2-P
        if k>=abs(R) and (k-R)%2==0: return True
    return False
seen={}
for f in sys.argv[1:]:
    for line in open(f):
        m=re.search(r'((?:\d+:\d+ ?)+)\s*labelled_solutions= ?(\d+)',line)
        if not m: continue
        seq=Counter()
        for t in m.group(1).split():
            d,c=map(int,t.split(':')); seq[d]+=c
        seen[tuple(sorted(seq.items()))]=int(m.group(2))>0
tests={'5^12 6^2':{5:12,6:2},'5^20 6^2 10^2':{5:20,6:2,10:2},'5^19 6^2 9 10':{5:19,6:2,9:1,10:1},
       '5^27 9^5':{5:27,9:5},'5^12 (icosahedron)':{5:12},'5^20 10^2 (G_2)':{5:20,10:2}}
for name,s in tests.items():
    D=dist(s); print('%-20s dist=%s  equality=%s  coaxial-feasible=%s'%(name,D,D==1,coaxial_feasible(s) if D==1 else 'n/a'))
eq_real=eq_real_bad=eq_non=eq_non_excl=0
for k,real in seen.items():
    s=dict(k); D=dist(s)
    if D!=1: continue
    feas=coaxial_feasible(s)
    if real:
        eq_real+=1
        if not feas: eq_real_bad+=1; print('CONTRADICTION on realisable',k)
    else:
        eq_non+=1
        if not feas: eq_non_excl+=1; print('  excluded by coaxial argument (non-realisable):',k)
print('distinct sequences',len(seen))
print('equality cases: realisable',eq_real,'(coaxial argument contradicts',eq_real_bad,') ; non-realisable',eq_non,
      '(coaxial argument excludes',eq_non_excl,')')
# simplest consequence (no residues): #non-integer cone points <= #poles = 2 + #zeros <= 2 + sum_{integer theta>=2}(theta-1)
def simple_ok(seq):
    nonint=sum(c for d,c in seq.items() if d%5); Z=sum(c*(d//5-1) for d,c in seq.items() if d%5==0 and d>=10)
    return nonint<=2+Z
a=b=0
for k,real in seen.items():
    s=dict(k)
    if dist(s)!=1: continue
    if real and not simple_ok(s): print('simple rule CONTRADICTS realisable',k)
    if not real and not simple_ok(s): a+=1
print('simple counting rule (no residue step): excludes',a,'non-realisable equality cases; 5^27 9^5 excluded:',not simple_ok({5:27,9:5}))
