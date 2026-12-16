"""Find a single band P(R0,R1) (P of ring length 8, lambda multiset {5^6,9^2}, same orientation) in given
triangulations.  A sphere triangulation containing P(R0,R1) with 16 distinct ring vertices becomes, after inserting
one more copy of the band (paper-k2 Lemma insert with R2 := new ring), a base containing a P-tube.
Input: lines "seq | a,b,c ..." (tri_seq FACES=1).  Usage: python3 findband1.py < faces.txt"""
import sys, itertools
from collections import defaultdict
sys_argv=sys.argv; sys.argv=['x','8','5,5,5,5,5,5,9,9','0']
exec(open('findtube.py').read().split('def tubes')[0])
def band1(F):
    Fs=set(frozenset(f) for f in F); onedge=defaultdict(list)
    for f in Fs:
        for x in f:
            for y in f:
                if x<y: onedge[(x,y)].append(f)
    for P,lam in pats:
        trip=list(P)
        order=[0]; done={0}
        while len(order)<len(trip):
            seen=set(s for i in order for s in trip[i])
            for i in range(len(trip)):
                if i not in done and sum(s in seen for s in trip[i])>=2: order.append(i); done.add(i); break
            else: break
        if len(order)<len(trip): continue
        res=[]
        def rec(j,asg,used):
            if j==len(order): res.append(dict(asg)); return True
            t=list(trip[order[j]]); known=[s for s in t if s in asg]
            if len(known)==3: return frozenset(asg[s] for s in t) in Fs and rec(j+1,asg,used)
            s1,s2=known; u=[s for s in t if s not in asg][0]
            x,y=sorted((asg[s1],asg[s2]))
            for f in onedge.get((x,y),[]):
                w=next(iter(f-{x,y}))
                if w in used: continue
                asg[u]=w; used.add(w)
                if rec(j+1,asg,used): return True
                del asg[u]; used.discard(w)
            return False
        t0=list(trip[order[0]])
        for f in Fs:
            for perm in itertools.permutations(list(f)):
                asg=dict(zip(t0,perm))
                if rec(1,asg,set(perm)): return P,lam,res[0]
    return None
n=0; hits=0
for line in sys.stdin:
    if '|' not in line: continue
    n+=1
    seq,fs=line.split('|'); F=[tuple(map(int,x.split(','))) for x in fs.split()]
    h=band1(F)
    if h: hits+=1; print('HIT',seq.strip(),'lambda',h[1],h[2],'|',fs.strip(),flush=True)
print('graphs',n,'with a band',hits)
