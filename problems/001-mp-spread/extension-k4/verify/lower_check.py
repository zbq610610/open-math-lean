"""Independent check (written for review round 1): independent check of the lower-bound part.
 (1) Lemma dist: formula vs brute force over integer points, for random x in (1/5)Z^k.
 (2) Corollary div5 (1)-(3) on all vectors x with entries (deg-5)/5, deg in 3..17, up to 3 non-multiples of 5.
 (3) Prop lower: for 12<=n<=NMAX enumerate ALL degree multisets with degrees 5..20 having at most 6 vertices of
     degree not in {5,10} (a superset of what Lemma window allows), keep those with sp_4 <= T4(n) (definition),
     compute d_1(x, Z_odd) exactly by a parity DP (not using Lemma dist), and report the residues n mod 10 for which
     some sequence survives.  Also checks the conclusions of Lemma window on the survivors of sp_4<=T4."""
import sys, itertools, random
from fractions import Fraction as Fr
from collections import Counter
NMAX=int(sys.argv[1]) if len(sys.argv)>1 else 200
def dist_dp(xs):
    """exact l1 distance from xs (list of Fractions, with multiplicity) to integer vectors of odd sum"""
    INF=None; best=[Fr(0),None]   # best[p] = min cost with partial sum parity p
    for x in xs:
        import math
        fl=math.floor(x); cand=range(fl-1,fl+3)
        nb=[None,None]
        for p in (0,1):
            if best[p] is None: continue
            for y in cand:
                q=(p+y)%2; c=best[p]+abs(x-y)
                if nb[q] is None or c<nb[q]: nb[q]=c
        best=nb
    return best[1]
def dist_formula(xs):
    r=[round(x) for x in xs]; dl=[abs(x-ri) for x,ri in zip(xs,r)]
    if sum(r)%2: return sum(dl)
    return sum(dl)+1-2*max(dl) if xs else Fr(1)
def dist_brute(xs):
    import math
    rng=[range(math.floor(x)-2,math.ceil(x)+3) for x in xs]; b=None
    for y in itertools.product(*rng):
        if sum(y)%2:
            c=sum(abs(x-yi) for x,yi in zip(xs,y))
            if b is None or c<b: b=c
    return b
random.seed(1); bad=0
for t in range(3000):
    k=random.randint(1,5); xs=[Fr(random.randint(-10,15),5) for _ in range(k)]
    a,b,c=dist_formula(xs),dist_brute(xs),dist_dp(xs)
    if not (a==b==c): bad+=1; print('Lemma dist mismatch',xs,a,b,c)
print('(1) Lemma dist: 3000 random tests, mismatches',bad)
# (2) corollary div5 on vectors: B = coordinates not divisible by 5, rest zero (degree 5) or multiples
bad2=0; cnt=0
degs=list(range(3,18))
for k in range(0,4):
    for B in itertools.combinations_with_replacement([d for d in degs if d%5],k):
        for M in itertools.combinations_with_replacement([5,10,15],3):
            xs=[Fr(d-5,5) for d in B+M]; ok=dist_dp(xs)>=1; cnt+=1
            # Corollary predictions (necessary conditions only)
            if k==1 and ok: bad2+=1; print('cor(1) fails',B,M)
            if k==2 and ok and not ((B[0]-B[1])%5==0 or (B[0]+B[1])%5==0): bad2+=1; print('cor(3) fails',B,M)
            if k==0 and ok != (sum(x for x in xs)%2==0): bad2+=1; print('cor(2) fails',M)
print('(2) Corollary div5: %d vectors, failures %d'%(cnt,bad2))
# (3)
T4=lambda n:-(-(4*n+12)//5)
others=[6,7,8,9,11,12,13,14,15,16,17,18,19,20]
multis=[m for k in range(0,7) for m in itertools.combinations_with_replacement(others,k)]
surv=Counter(); allowed=Counter(); badw=0
for n in range(12,NMAX+1):
    if n==13: continue
    T=T4(n); S=6*n-12
    for m in multis:
        k=len(m); rest=S-sum(m); free=n-k
        # 5*n5+10*n10 = rest, n5+n10=free
        if (rest-5*free)%5 or rest<5*free: continue
        n10=(rest-5*free)//5; n5=free-n10
        if n5<0: continue
        c=Counter(m); c[5]+=n5; c[10]+=n10
        c={d:v for d,v in c.items() if v}
        sp=max(sum(c.get(x+j,0) for j in range(5)) for x in range(1,25))
        if sp>T: continue
        allowed[n%10]+=1
        # Lemma window conclusions
        W=sum(c.get(x,0) for x in range(5,10)); cs=sum(v*((d-5) if d<10 else d-10) for d,v in c.items())
        if not (sp==T and W==T and max(c)<=14 and cs==5*T-4*n-12): badw+=1; print('Lemma window fails',n,c)
        xs=[]
        for d,v in c.items(): xs+= [Fr(d-5,5)]*v
        if dist_dp(xs)>=1: surv[n%10]+=1
print('(3) sequences with sp4<=T4 per residue:',dict(sorted(allowed.items())))
print('    Lemma window violations:',badw)
print('    surviving Theorem mp, per residue:',dict(sorted(surv.items())))
print('    residues with survivors:',sorted(surv),' expected [2, 4, 5, 6]')
