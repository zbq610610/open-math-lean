import random, math, sys, json
from collections import Counter
BANDS=[('aababb',0),('aabbab',1)]   # period: 2 bands, ring size 3
def bandfaces(L,U,w,off):
    s=len(L); i=0; j=off; F=[]
    for c in w:
        if c=='a': F.append((L[i%s],L[(i+1)%s],U[j%s])); i+=1
        else: F.append((L[i%s],U[(j+1)%s],U[j%s])); j+=1
    return F
def build(m, ca, cb, rnd):
    # rings R0..R(2m+? ) : bands pattern repeated; total bands = 2m+2 (so inner rings R1..R(2m+1) get pattern degrees)
    nb=2*m+2
    rings=[[3*k,3*k+1,3*k+2] for k in range(nb+1)]
    nv=3*(nb+1)
    faces=[]
    for k in range(nb):
        w,off=BANDS[k%2]
        faces+=bandfaces(rings[k],rings[k+1],w,off)
    tube=set(range(nv))
    F={}
    def add(x,y,z):
        for e in ((x,y),(y,z),(z,x)):
            assert e not in F, e
        F[(x,y)]=z;F[(y,z)]=x;F[(z,x)]=y
    def rem(x,y,z): del F[(x,y)];del F[(y,z)];del F[(z,x)]
    for f in faces: add(*f)
    R0=rings[0]; RT=rings[-1]
    add(R0[2],R0[1],R0[0]); add(RT[0],RT[1],RT[2])
    capfaces=[[(R0[2],R0[1],R0[0])],[(RT[0],RT[1],RT[2])]]
    v=nv
    for side,cnt in ((0,ca),(1,cb)):
        fl=capfaces[side]
        for _ in range(cnt):
            x,y,z=fl.pop(rnd.randrange(len(fl)))
            rem(x,y,z); add(x,y,v);add(y,z,v);add(z,x,v)
            fl+= [(x,y,v),(y,z,v),(z,x,v)]; v+=1
    return F,v,tube
def run(m,ca,cb,seed,iters=600000):
    rnd=random.Random(seed)
    F,n,tube=build(m,ca,cb,rnd)
    adj=[set() for _ in range(n)]
    for (x,y) in F: adj[x].add(y)
    r=-(-(n+12)//3)
    def cost():
        c=Counter(len(a) for a in adj)
        return sum(max(0,k-r) for d,k in c.items())+3*sum(max(0,5-len(a)) for a in adj)
    cur=cost(); T=1.0
    keys=None
    for it in range(iters):
        if it%2000==0: keys=list(F.keys())
        u,v=rnd.choice(keys)
        if (u,v) not in F: continue
        if u in tube and v in tube: continue
        a=F[(u,v)]; b=F[(v,u)]
        if b in adj[a] or len(adj[u])<=3 or len(adj[v])<=3: continue
        def rem(x,y,z): del F[(x,y)];del F[(y,z)];del F[(z,x)]
        def add(x,y,z): F[(x,y)]=z;F[(y,z)]=x;F[(z,x)]=y
        rem(u,v,a); rem(v,u,b); add(a,u,b); add(b,v,a)
        adj[u].discard(v);adj[v].discard(u);adj[a].add(b);adj[b].add(a)
        new=cost()
        if new<=cur or rnd.random()<math.exp((cur-new)/T):
            cur=new
            if cur==0:
                faces=sorted({tuple(sorted([x,y,F[(x,y)]])) for (x,y) in F})
                return n, sorted(Counter(len(a) for a in adj).items()), F
        else:
            rem(a,u,b);rem(b,v,a);add(u,v,a);add(v,u,b)
            adj[u].add(v);adj[v].add(u);adj[a].discard(b);adj[b].discard(a)
        T=max(0.05,T*0.99999)
    return n,None,None
if __name__=='__main__':
    m=int(sys.argv[1]); ca=int(sys.argv[2]); cb=int(sys.argv[3])
    for s in range(int(sys.argv[4])):
        n,deg,F=run(m,ca,cb,s)
        print(n,deg,flush=True)
        if deg:
            json.dump({'n':n,'m':m,'darts':[[x,y,z] for (x,y),z in F.items()]},open(f'/tmp/mp/base_n{n}_m{m}.json','w'))
            break
