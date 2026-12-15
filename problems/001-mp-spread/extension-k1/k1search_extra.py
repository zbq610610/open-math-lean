import random, math, sys, json
from collections import Counter
BAND=[('a0','a1','b2'),('a1','a2','b2'),('a2','b2','b3'),('a2','a3','b3'),('a3','b3','b0'),('a3','b0','b1'),('a3','a0','b1'),('a0','b1','b2')]
def bandfaces(k):
    f=lambda s: 4*(k+(s[0]=='b'))+int(s[1])
    out=[]
    for t in BAND:
        t=tuple(f(s) for s in t)
        if t[1]>=4*(k+1): t=(t[0],t[2],t[1])   # B face: reverse orientation
        out.append(t)
    return out
EXTRA=int(__import__("os").environ.get("EXTRA","0"))
NB=int(sys.argv[3]) if len(sys.argv)>3 else 2
def run(n, seed, K=1, iters=3000000):
    rnd=random.Random(seed)
    F={}
    def add(x,y,z): F[(x,y)]=z;F[(y,z)]=x;F[(z,x)]=y
    def rem(x,y,z): del F[(x,y)];del F[(y,z)];del F[(z,x)]
    frozen=[]
    for k in range(NB): frozen+=bandfaces(k)
    # orientation: make consistent; band faces (a,a',b) orientation; caps opposite
    for t in frozen: add(*t)
    R=4*(NB+1); top=4*NB
    c0=R; c1=R+1
    # bottom cap: ring 0 edges appear in band as (a_i,a_{i+1}); cap needs (a_{i+1},a_i,c0)
    for i in range(4): add((i+1)%4, i, c0)
    # top cap: ring NB edges appear as (b_{j+1},b_j)?? find orientation from darts
    for j in range(4):
        x=top+j; y=top+(j+1)%4
        if (x,y) in F: add(y,x,c1)
        else: add(x,y,c1)
    assert len(F)==3*(2*(R+2)-4), (len(F))
    fset=set()
    for t in frozen:
        for a,b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])): fset.add((min(a,b),max(a,b)))
    v=R+2
    while v<n:
        x,y=rnd.choice(list(F.keys())); z=F[(x,y)]
        if (x,y,z) in frozen or (y,z,x) in frozen or (z,x,y) in frozen: continue
        if (min(x,y),max(x,y)) in fset and (min(y,z),max(y,z)) in fset and (min(z,x),max(z,x)) in fset: continue
        rem(x,y,z); add(x,y,v);add(y,z,v);add(z,x,v); v+=1
    adj=[set() for _ in range(n)]
    for (x,y) in F: adj[x].add(y)
    r=-(-(K*n+12)//(K+1))+EXTRA
    def cost():
        deg=[len(a) for a in adj]; c=Counter(deg)
        s=sum(max(0,sum(c[d+i] for i in range(K+1))-r) for d in range(3,max(deg)+1))
        return s+3*sum(max(0,5-d) for d in deg)
    cur=cost(); T=1.0; best=cur
    keys=[e for e in F if e[0]<e[1] and e not in fset]
    for it in range(iters):
        u,w=rnd.choice(list(F.keys()))
        if (min(u,w),max(u,w)) in fset: continue
        a=F[(u,w)]; b=F[(w,u)]
        if b in adj[a] or len(adj[u])<=3 or len(adj[w])<=3: continue
        rem(u,w,a); rem(w,u,b); add(a,u,b); add(b,w,a)
        adj[u].discard(w);adj[w].discard(u);adj[a].add(b);adj[b].add(a)
        new=cost()
        if new<=cur or rnd.random()<math.exp((cur-new)/T):
            cur=new
            if cur==0:
                json.dump({'n':n,'k':K,'nbands':NB,'darts':[[x,y,z] for (x,y),z in F.items()]},open(f'/tmp/k1/base_n{n}'+('_x' if EXTRA else '')+'.json','w'))
                return it, sorted(Counter(len(a) for a in adj).items())
        else:
            rem(a,u,b);rem(b,w,a);add(u,w,a);add(w,u,b)
            adj[u].add(w);adj[w].add(u);adj[a].discard(b);adj[b].discard(a)
        T=max(0.05,T*0.99999)
    return None,cur
n=int(sys.argv[1])
for s in range(int(sys.argv[4]) if len(sys.argv)>4 else 0, int(sys.argv[2])):
    res=run(n,s); print(n,s,res,flush=True)
    if res[0] is not None: break
