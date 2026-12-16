"""Keep a base graph's tube and its cap on the R0 side; replace the cap on the R2 side by a random stacked cap
with IB interior vertices and anneal (flips only inside the new cap) until the total slack cost is at most
4*T3(n)-3n-12 (k=3 slack mode: cost(d)=d-5 for d<=8, d-9 for d>=9).  Writes the result as a base file.
Env SIDE=A replaces the cap on the R0 side instead.
Usage: python3 anneal_capB.py base.json IB SEED NTRIES MAXSTEPS out.json"""
import sys, json, random, math
from collections import Counter, defaultdict
fn=sys.argv[1]; IB=int(sys.argv[2]); seed=int(sys.argv[3]); NT=int(sys.argv[4]); MAXS=int(sys.argv[5]); out=sys.argv[6]
argv=sys.argv; sys.argv=['x','8','5,5,5,5,5,5,9,9','0']
exec(open('findtube.py').read().split('def tubes')[0])
d=json.load(open(fn)); F0=[tuple(f) for f in d['faces']]; R0,R1,R2=d['rings']
P=[frozenset((s[0],int(s[1])) for s in t) for t in d['pattern']]
B=[tuple(sorted(f)) for f in band(P,R0,R1)+band(P,R1,R2)]; Bs=set(frozenset(f) for f in B)
rings=set(R0+R1+R2)
import os
SIDE=os.environ.get('SIDE','B')   # SIDE=A: replace the cap on the R0 side instead
RC=R2 if SIDE=='B' else R0
adj=defaultdict(set)
for f in F0:
    for x in f:
        for y in f:
            if x!=y: adj[x].add(y)
# component of interior vertices adjacent to R2
comp=set(); st=[v for r in RC for v in adj[r] if v not in rings]
comp=set(st)
while st:
    x=st.pop()
    for y in adj[x]:
        if y not in rings and y not in comp: comp.add(y); st.append(y)
capB=[f for f in F0 if frozenset(f) not in Bs and all(v in comp or v in RC for v in f)]
keep=[f for f in F0 if frozenset(f) not in Bs and f not in capB]   # cap A
rng=random.Random(seed)
def cost(dg): return (dg-5 if dg<=8 else dg-9)+(10*(5-dg) if dg<5 else 0)
def orient(F):
    F=[tuple(f) for f in F]; done={0:F[0]}; todo=[0]; byedge={}
    for i,f in enumerate(F):
        for a in f:
            for b in f:
                if a<b: byedge.setdefault((a,b),[]).append(i)
    while todo:
        i=todo.pop(); a,b,c=done[i]
        for x,y in ((a,b),(b,c),(c,a)):
            for j in byedge[(min(x,y),max(x,y))]:
                if j in done: continue
                z=[v for v in F[j] if v not in (x,y)][0]; done[j]=(y,x,z); todo.append(j)
    return [done[i] for i in range(len(F))]
oldv=sorted(set(v for f in B+keep for v in f))
relab={v:i for i,v in enumerate(oldv)}
R0n=[relab[v] for v in R0]; R1n=[relab[v] for v in R1]; R2n=[relab[v] for v in R2]; RCn=R2n if SIDE=='B' else R0n
fixed=[tuple(relab[v] for v in f) for f in B+keep]
fixedset=set(frozenset(f) for f in fixed)
def attempt():
    nv=len(oldv); c=nv; nv+=1
    cf=[[c,RCn[i],RCn[(i+1)%8]] for i in range(8)]
    for _ in range(IB-1):
        k=rng.randrange(len(cf)); a,b,e=cf[k]; v=nv; nv+=1
        cf[k]=[a,b,v]; cf.append([b,e,v]); cf.append([e,a,v])
    F=orient(fixed+[tuple(f) for f in cf]); n=nv
    nxt={}
    for a,b,cc in F: nxt[(a,b)]=cc; nxt[(b,cc)]=a; nxt[(cc,a)]=b
    A=[set() for _ in range(n)]
    for (x,y) in nxt: A[x].add(y)
    deg=[len(a) for a in A]
    edges=[(x,y) for (x,y) in nxt if x<y and frozenset((x,y,nxt[(x,y)])) not in fixedset and frozenset((x,y,nxt[(y,x)])) not in fixedset]
    E=sum(cost(g) for g in deg); goal=4*(-(-(3*n+12)//4))-3*n-12+int(os.environ.get("EXTRA","0")); T=2.0
    for step in range(MAXS):
        if E<=goal and min(deg)>=5: return n,nxt
        if step%10000==0: T=max(0.05,T*0.9)
        k=rng.randrange(len(edges)); x,y=edges[k]; z=nxt[(x,y)]; w=nxt[(y,x)]
        if z==w or w in A[z] or deg[x]<=3 or deg[y]<=3: continue
        dE=cost(deg[x]-1)+cost(deg[y]-1)+cost(deg[z]+1)+cost(deg[w]+1)-cost(deg[x])-cost(deg[y])-cost(deg[z])-cost(deg[w])
        if dE>0 and rng.random()>math.exp(-dE/T): continue
        for e in ((x,y),(y,z),(z,x),(y,x),(x,w),(w,y)): del nxt[e]
        nxt[(z,x)]=w; nxt[(x,w)]=z; nxt[(w,z)]=x; nxt[(w,y)]=z; nxt[(y,z)]=w; nxt[(z,w)]=y
        A[x].discard(y); A[y].discard(x); A[z].add(w); A[w].add(z)
        deg[x]-=1; deg[y]-=1; deg[z]+=1; deg[w]+=1; E+=dE; edges[k]=(min(z,w),max(z,w))
    return None
for t in range(NT):
    r=attempt()
    if r is None: continue
    n,nxt=r
    faces=sorted(set(tuple(sorted((x,y,z))) for (x,y),z in nxt.items()))
    c=Counter(charcheck(faces).values()); seq=' '.join('%d^%d'%x for x in sorted(c.items()))
    json.dump({'seq':seq,'faces':[list(f) for f in faces],'rings':[R0n,R1n,R2n],'pattern':d['pattern'],'lambda':d['lambda'],
               'found_by':'SIDE=%s anneal_capB.py %s %d %d %d %d (cap on the %s side replaced; the rest from %s)'%(SIDE,fn,IB,seed,NT,MAXS,'R2' if SIDE=='B' else 'R0',fn)},open(out,'w'))
    print('FOUND IB',IB,'n',n,seq,flush=True); break
else: print('none IB',IB,flush=True)
