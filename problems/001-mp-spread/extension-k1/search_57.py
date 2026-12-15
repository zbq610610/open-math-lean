import random, math, sys
def run(n, seed, iters=1500000):
    rnd=random.Random(seed); F={}
    def add(x,y,z): F[(x,y)]=z;F[(y,z)]=x;F[(z,x)]=y
    def rem(x,y,z): del F[(x,y)];del F[(y,z)];del F[(z,x)]
    for f in [(0,1,2),(0,2,3),(0,3,1),(1,3,2)]: add(*f)
    for v in range(4,n):
        x,y=rnd.choice(list(F.keys())); z=F[(x,y)]; rem(x,y,z); add(x,y,v);add(y,z,v);add(z,x,v)
    adj=[set() for _ in range(n)]
    for (x,y) in F: adj[x].add(y)
    cost=lambda: sum(min(abs(len(a)-5),abs(len(a)-7)) for a in adj)
    cur=cost();T=1.0
    for it in range(iters):
        u,w=rnd.choice(list(F.keys())); a=F[(u,w)]; b=F[(w,u)]
        if b in adj[a] or len(adj[u])<=3 or len(adj[w])<=3: continue
        rem(u,w,a); rem(w,u,b); add(a,u,b); add(b,w,a)
        adj[u].discard(w);adj[w].discard(u);adj[a].add(b);adj[b].add(a)
        new=cost()
        if new<=cur or rnd.random()<math.exp((cur-new)/T):
            cur=new
            if cur==0: return True
        else:
            rem(a,u,b);rem(b,w,a);add(u,w,a);add(w,u,b)
            adj[u].add(w);adj[w].add(u);adj[a].discard(b);adj[b].discard(a)
        T=max(0.05,T*0.99999)
    return False
for n in [24,26,28,30,32,34]:
    print(n, n%4, any(run(n,s) for s in range(6)),flush=True)
