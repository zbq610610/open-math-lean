"""k=4 version (env M = ring length, default 5; env LAM = lambda multiset, default 10,5,5,5,5; env K, default 4).
Random search for a base graph with a P-tube: fix the two bands P(R0,R1), P(R1,R2) of a band pattern P
(ring length M, lambda multiset LAM, same orientation; index into findtube's list), fill the two holes bounded by R0
and R2 with random stacked caps of IA and IB interior vertices, then do simulated annealing by flipping only edges
that lie in no band face.  Target: all degrees in TG (default 5,9); TG=0 means slack mode (see cost).  Prints "seq | faces" and the rings.
Usage: python3 anneal_tube.py PATTERN_INDEX IA IB SEED NTRIES [TG] [maxsteps]"""
import sys, random, math
from collections import Counter
pi=int(sys.argv[1]); IA=int(sys.argv[2]); IB=int(sys.argv[3]); seed=int(sys.argv[4]); NT=int(sys.argv[5])
TG=sorted(map(int,sys.argv[6].split(','))) if len(sys.argv)>6 else [5,9]
MAXS=int(sys.argv[7]) if len(sys.argv)>7 else 300000
import os
MM=int(os.environ.get('M','5')); KK=int(os.environ.get('K','4'))
argv=sys.argv; sys.argv=['x',str(MM),os.environ.get('LAM','10,5,5,5,5'),'0']
exec(open('findtube.py').read().split('def tubes')[0])
P,lam=pats[pi]
rng=random.Random(seed)
R0,R1,R2=list(range(MM)),list(range(MM,2*MM)),list(range(2*MM,3*MM))
SLACKMODE=(TG==[0])   # TG '0': k=3 slack mode, cost(d)=d-5 (d<=8), d-9 (d>=9); success when total <= 4*T3-3n-12
def cost(d):
    if SLACKMODE: return (d-5 if d<=5+KK else d-6-KK)+(10*(5-d) if d<5 else 0)
    return min(abs(d-t) for t in TG)+(3*(5-d) if d<5 else 0)
def orient(F):
    """orient a list of triangles of a connected surface coherently; returns list of ccw tuples"""
    F=[tuple(f) for f in F]; done={0:F[0]}; todo=[0]
    byedge={}
    for i,f in enumerate(F):
        for a in f:
            for b in f:
                if a<b: byedge.setdefault((a,b),[]).append(i)
    while todo:
        i=todo.pop(); a,b,c=done[i]
        for x,y in ((a,b),(b,c),(c,a)):
            for j in byedge[(min(x,y),max(x,y))]:
                if j in done: continue
                z=[v for v in F[j] if v not in (x,y)][0]
                done[j]=(y,x,z); todo.append(j)
    return [done[i] for i in range(len(F))]
def attempt():
    B=band(P,R0,R1)+band(P,R1,R2)
    nv=3*MM; F=[tuple(f) for f in B]
    caps=[]
    for ring,I in ((R0,IA),(R2,IB)):
        c=nv; nv+=1
        cf=[[c,ring[i],ring[(i+1)%MM]] for i in range(MM)]
        for _ in range(I-1):
            k=rng.randrange(len(cf)); a,b,d=cf[k]; v=nv; nv+=1
            cf[k]=[a,b,v]; cf.append([b,d,v]); cf.append([d,a,v])
        F+= [tuple(f) for f in cf]
    F=orient(F)
    bandset=set(frozenset(f) for f in B)
    nxt={}
    for a,b,c in F: nxt[(a,b)]=c; nxt[(b,c)]=a; nxt[(c,a)]=b
    n=nv; adj=[set() for _ in range(n)]
    for (x,y) in nxt: adj[x].add(y)
    deg=[len(a) for a in adj]
    def flippable(x,y):
        z=nxt[(x,y)]; w=nxt[(y,x)]
        return frozenset((x,y,z)) not in bandset and frozenset((x,y,w)) not in bandset
    edges=[(x,y) for (x,y) in nxt if x<y and flippable(x,y)]
    E=sum(cost(d) for d in deg); T=2.0
    goal=((KK+1)*(-(-(KK*n+12)//(KK+1)))-KK*n-12) if SLACKMODE else 0
    for step in range(MAXS):
        if E<=goal and min(deg)>=5: return n,nxt,deg
        if step%10000==0: T=max(0.05,T*0.9)
        k=rng.randrange(len(edges)); x,y=edges[k]
        z=nxt[(x,y)]; w=nxt[(y,x)]
        if z==w or w in adj[z] or deg[x]<=3 or deg[y]<=3: continue
        old=cost(deg[x])+cost(deg[y])+cost(deg[z])+cost(deg[w])
        new=cost(deg[x]-1)+cost(deg[y]-1)+cost(deg[z]+1)+cost(deg[w]+1)
        dE=new-old
        if dE>0 and rng.random()>math.exp(-dE/T): continue
        for e in ((x,y),(y,z),(z,x),(y,x),(x,w),(w,y)): del nxt[e]
        nxt[(z,x)]=w; nxt[(x,w)]=z; nxt[(w,z)]=x
        nxt[(w,y)]=z; nxt[(y,z)]=w; nxt[(z,w)]=y
        adj[x].discard(y); adj[y].discard(x); adj[z].add(w); adj[w].add(z)
        deg[x]-=1; deg[y]-=1; deg[z]+=1; deg[w]+=1; E+=dE
        edges[k]=(min(z,w),max(z,w))
        # edges adjacent may change flippability only via band faces, which never change: nothing else to do
    return None
for t in range(NT):
    r=attempt()
    if r is None: continue
    n,nxt,deg=r
    faces=sorted(set(tuple(sorted((x,y,z))) for (x,y),z in nxt.items()))
    d=charcheck(faces)
    c=Counter(d.values())
    print('FOUND pattern',pi,'IA',IA,'IB',IB,'n',n,' '.join('%d^%d'%(a,b) for a,b in sorted(c.items())),'|',' '.join(','.join(map(str,f)) for f in faces),flush=True)
    break
else:
    print('none pattern',pi,'IA',IA,'IB',IB,flush=True)
