"""Local search from a known triangulation: load faces (json {"faces"} or a "seq | faces" line), contract K random
edges (each joining two vertices whose degrees are in CONTRACT, default 6,6 then any) to lower the order, then run
the edge-flip annealing of anneal.py (same energy; env N6 as there; target '0' = k=3 slack mode) from that start.
Restarts with a fresh contraction each try.  Prints solutions as "seq | faces".
Usage: python3 anneal_from.py FILE K SEED NTRIES targets maxsteps [T0]"""
import sys, os, random, math, json
from collections import Counter
src=sys.argv[1]; K=int(sys.argv[2]); seed=int(sys.argv[3]); NTR=int(sys.argv[4])
TG=sorted(map(int,sys.argv[5].split(','))); MAXS=int(sys.argv[6]); T0=float(sys.argv[7]) if len(sys.argv)>7 else 0.5
rng=random.Random(seed)
if src.endswith('.json'): F0=[tuple(f) for f in json.load(open(src))['faces']]
else: F0=[tuple(map(int,t.split(','))) for t in open(src).readline().split('|')[1].split()]
def orient(F):
    # consistent orientation by BFS over faces
    F=[list(f) for f in F]; byedge={}
    for i,f in enumerate(F):
        for j in range(3): byedge.setdefault(frozenset((f[j],f[(j+1)%3])),[]).append(i)
    done={0}; st=[0]
    while st:
        i=st.pop(); f=F[i]
        for j in range(3):
            a,b=f[j],f[(j+1)%3]
            for k in byedge[frozenset((a,b))]:
                if k in done: continue
                g=F[k]
                # g must contain directed edge b->a
                if any(g[t]==a and g[(t+1)%3]==b for t in range(3)): g.reverse()
                done.add(k); st.append(k)
    nxt={}
    for a,b,c in F: nxt[(a,b)]=c; nxt[(b,c)]=a; nxt[(c,a)]=b
    return nxt
def contract(nxt,x,y):
    # contract edge x-y into x; faces xyz, yxw vanish. Valid if no other common neighbours (link condition).
    z=nxt[(x,y)]; w=nxt[(y,x)]
    Nx={b for (a,b) in nxt if a==x}; Ny={b for (a,b) in nxt if a==y}
    if Nx&Ny!={z,w}: return None
    new={}
    for (a,b),c in nxt.items():
        if y in (a,b,c) and x in (a,b,c): continue
        r=lambda v: x if v==y else v
        new[(r(a),r(b))]=r(c)
    return new
cost=None
SLACK=(TG==[0])
def run(nxt):
    verts=sorted({a for (a,b) in nxt}); idx={v:i for i,v in enumerate(verts)}; n=len(verts)
    nxt={(idx[a],idx[b]):idx[c] for (a,b),c in nxt.items()}
    GOAL=(4*(-(-(3*n+12)//4))-3*n-12) if SLACK else 0
    def cost(d):
        if SLACK: return (d-5 if d<=8 else d-9)+(10*(5-d) if d<5 else 0)
        return min(abs(d-t) for t in TG)+(3*(5-d) if d<5 else 0)
    adj=[set() for _ in range(n)]
    for (x,y) in nxt: adj[x].add(y)
    deg=[len(a) for a in adj]
    N6=int(os.environ['N6']) if os.environ.get('N6') else None
    pen=lambda c6: 0 if N6 is None else 2*abs(c6-N6)
    c6=deg.count(6); E=sum(cost(d) for d in deg)+pen(c6)
    edges=[(x,y) for (x,y) in nxt if x<y]; pos={e:i for i,e in enumerate(edges)}
    T=T0
    for step in range(MAXS):
        if E-pen(c6)<=GOAL and pen(c6)==0 and min(deg)>=5: return nxt,deg
        if step%20000==0 and step: T=max(0.05,T*0.9)
        x,y=edges[rng.randrange(len(edges))]
        z=nxt[(x,y)]; w=nxt[(y,x)]
        if z==w or w in adj[z] or deg[x]<=3 or deg[y]<=3: continue
        old=cost(deg[x])+cost(deg[y])+cost(deg[z])+cost(deg[w])
        new=cost(deg[x]-1)+cost(deg[y]-1)+cost(deg[z]+1)+cost(deg[w]+1)
        nc6=c6-sum(deg[v]==6 for v in (x,y,z,w))+(deg[x]==7)+(deg[y]==7)+(deg[z]==5)+(deg[w]==5)
        dE=new-old+pen(nc6)-pen(c6)
        if dE>0 and rng.random()>math.exp(-dE/T): continue
        for e in ((x,y),(y,z),(z,x),(y,x),(x,w),(w,y)): del nxt[e]
        nxt[(z,x)]=w; nxt[(x,w)]=z; nxt[(w,z)]=x
        nxt[(w,y)]=z; nxt[(y,z)]=w; nxt[(z,w)]=y
        adj[x].discard(y); adj[y].discard(x); adj[z].add(w); adj[w].add(z)
        deg[x]-=1; deg[y]-=1; deg[z]+=1; deg[w]+=1
        E+=dE; c6=nc6
        i=pos.pop((min(x,y),max(x,y))); e2=(min(z,w),max(z,w)); edges[i]=e2; pos[e2]=i
    return None,None
CONTR=[int(v) for v in os.environ.get('CONTRACT','6,6').split(',')]
base=orient(F0)
for tr in range(NTR):
    nxt=dict(base)
    for k in range(K):
        d=Counter(a for (a,b) in nxt)
        cand=[(a,b) for (a,b) in nxt if a<b and sorted((d[a],d[b]))==sorted(CONTR)] if k==0 else []
        if not cand: cand=[(a,b) for (a,b) in nxt if a<b]
        for _ in range(50):
            a,b=rng.choice(cand); r=contract(nxt,a,b)
            if r: nxt=r; break
    res,deg=run(nxt)
    if res is None: print('none try',tr,flush=True); continue
    faces=sorted({tuple(sorted((x,y,z))) for (x,y),z in res.items()})
    c=Counter(deg)
    print(' '.join('%d^%d'%(dd,kk) for dd,kk in sorted(c.items())),'|',' '.join(','.join(map(str,f)) for f in faces),flush=True)
    break
