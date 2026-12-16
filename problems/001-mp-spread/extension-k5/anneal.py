"""Random search for sphere triangulations whose degrees all lie in a target set (default {5,9}) by edge flips
with simulated annealing.  Start: random stacked triangulation on n vertices.  A flip of edge xy (faces xyz, xyw)
replaces it by zw when z,w are not adjacent and deg x, deg y >= 4.  Energy = sum over vertices of the distance of
its degree to the target set (degrees < 5 cost extra).  Prints each solution as "seq | faces" (tri_seq format).
Env N6=k: also require exactly k vertices of degree 6 (target set should contain 6).
Usage: python3 anneal.py n SEED NSOL [targets e.g. 5,9] [maxsteps]"""
import sys, os, random, math
from collections import Counter
n=int(sys.argv[1]); seed=int(sys.argv[2]); NSOL=int(sys.argv[3])
TG=sorted(map(int,sys.argv[4].split(','))) if len(sys.argv)>4 else [5,9]
MAXS=int(sys.argv[5]) if len(sys.argv)>5 else 2000000
rng=random.Random(seed)
SLACKMODE=(TG==[0])   # '0': slack mode for k=env K (default 4): cost d-5 (d<=5+K) / d-6-K (d>=6+K); success when total <= (K+1)*T-K*n-12
K=int(os.environ.get('K','4'))
GOAL=((K+1)*(-(-(K*n+12)//(K+1)))-K*n-12+int(os.environ.get('EXTRA','0'))) if SLACKMODE else 0
def cost(d):
    if SLACKMODE: return (d-5 if d<=5+K else d-6-K)+(10*(5-d) if d<5 else 0)
    c=min(abs(d-t) for t in TG)
    return c+ (3*(5-d) if d<5 else 0)
def build():
    # stacked triangulation
    faces={(0,1,2),(0,2,1)}  # placeholder
    F=[[0,1,2],[0,2,3],[0,3,1],[1,3,2]]
    for v in range(4,n):
        i=rng.randrange(len(F)); a,b,c=F[i]
        F[i]=[a,b,v]; F.append([b,c,v]); F.append([c,a,v])
    return F
def run():
    F=build()
    # oriented face storage: map directed edge (x,y) -> third vertex z with face (x,y,z) in ccw order
    nxt={}
    for a,b,c in F:
        nxt[(a,b)]=c; nxt[(b,c)]=a; nxt[(c,a)]=b
    adj=[set() for _ in range(n)]
    for (x,y) in nxt: adj[x].add(y)
    deg=[len(a) for a in adj]
    E=sum(cost(d) for d in deg)
    N6=int(os.environ['N6']) if os.environ.get('N6') else None   # optional: require exactly N6 vertices of degree 6
    def pen(c6): return 0 if N6 is None else 2*abs(c6-N6)
    c6=deg.count(6); E+=pen(c6)
    edges=[(x,y) for (x,y) in nxt if x<y]
    T=2.0
    for step in range(MAXS):
        if E<=GOAL+pen(c6)-pen(c6) and min(deg)>=5 and pen(c6)==0: return nxt,deg
        if step%20000==0: T=max(0.05,T*0.9)
        x,y=edges[rng.randrange(len(edges))]
        z=nxt[(x,y)]; w=nxt[(y,x)]
        if z==w or w in adj[z] or deg[x]<=3 or deg[y]<=3: continue
        old=cost(deg[x])+cost(deg[y])+cost(deg[z])+cost(deg[w])
        new=cost(deg[x]-1)+cost(deg[y]-1)+cost(deg[z]+1)+cost(deg[w]+1)
        nc6=c6-sum(deg[v]==6 for v in (x,y,z,w))+(deg[x]==7)+(deg[y]==7)+(deg[z]==5)+(deg[w]==5)
        dE=new-old+pen(nc6)-pen(c6)
        if dE>0 and rng.random()>math.exp(-dE/T): continue
        # faces (x,y,z),(y,x,w) -> (z,w,y)?? orientation: (x,y,z) and (y,x,w) become (w,z,x)... do it carefully
        # ccw faces xyz and yxw. New faces: z,x,w (ccw) and w,y,z (ccw).
        for e in ((x,y),(y,z),(z,x),(y,x),(x,w),(w,y)): del nxt[e]
        nxt[(z,x)]=w; nxt[(x,w)]=z; nxt[(w,z)]=x
        nxt[(w,y)]=z; nxt[(y,z)]=w; nxt[(z,w)]=y
        adj[x].discard(y); adj[y].discard(x); adj[z].add(w); adj[w].add(z)
        deg[x]-=1; deg[y]-=1; deg[z]+=1; deg[w]+=1
        E+=dE; c6=nc6
        i=edges.index((x,y)) if (x,y) in edges else edges.index((y,x))
        edges[i]=(min(z,w),max(z,w))
    return None,None
sols=0; tries=0
while sols<NSOL:
    tries+=1
    nxt,deg=run()
    if nxt is None: continue
    faces=set()
    for (x,y),z in nxt.items(): faces.add(tuple(sorted((x,y,z))))
    c=Counter(deg)
    print(' '.join('%d^%d'%(d,k) for d,k in sorted(c.items())),'|',' '.join(','.join(map(str,f)) for f in sorted(faces)),flush=True)
    sols+=1
print('tries',tries,file=sys.stderr)
