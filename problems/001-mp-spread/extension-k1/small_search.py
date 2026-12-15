import random, math, sys
from collections import Counter
def run(n, seed, iters=800000):
    rnd=random.Random(seed)
    F={}
    def add(x,y,z): F[(x,y)]=z;F[(y,z)]=x;F[(z,x)]=y
    def rem(x,y,z): del F[(x,y)];del F[(y,z)];del F[(z,x)]
    for f in [(0,1,2),(0,2,3),(0,3,1),(1,3,2)]: add(*f)
    faces=None
    for v in range(4,n):
        x,y=rnd.choice(list(F.keys())); z=F[(x,y)]
        rem(x,y,z); add(x,y,v);add(y,z,v);add(z,x,v)
    adj=[set() for _ in range(n)]
    for (x,y) in F: adj[x].add(y)
    r=-(-(n+12)//2)+(1 if n%4==2 else 0)
    def cost():
        deg=[len(a) for a in adj]; c=Counter(deg)
        return sum(max(0,c[d]+c[d+1]-r) for d in range(3,max(deg)+1))+3*sum(max(0,5-d) for d in deg)
    cur=cost(); T=1.0; best=cur
    edges=lambda: [e for e in F if e[0]<e[1]]
    for it in range(iters):
        u,v=rnd.choice(list(F.keys()))
        a=F[(u,v)]; b=F[(v,u)]
        if b in adj[a] or len(adj[u])<=3 or len(adj[v])<=3: continue
        rem(u,v,a); rem(v,u,b); add(a,u,b); add(b,v,a)
        adj[u].discard(v);adj[v].discard(u);adj[a].add(b);adj[b].add(a)
        new=cost()
        if new<=cur or rnd.random()<math.exp((cur-new)/T):
            cur=new
            if cur<best: best=cur
            if cur==0:
                import json
                json.dump({'n':n,'darts':[[x,y,z] for (x,y),z in F.items()]},open(f'/tmp/k1/small_n{n}.json','w'))
                return it, sorted(Counter(len(a) for a in adj).items())
        else:
            rem(a,u,b);rem(b,v,a);add(u,v,a);add(v,u,b)
            adj[u].add(v);adj[v].add(u);adj[a].discard(b);adj[b].discard(a)
        T=max(0.05,T*0.99999)
    return None,best
n=int(sys.argv[1])
for s in range(int(sys.argv[2])):
    res=run(n,s); print(n,s,res,flush=True)
    if res[0] is not None: break
