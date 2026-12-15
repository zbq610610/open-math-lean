"""Check the k=1 tube-insertion family: for each base graph, insert t extra bands at ring 1."""
import json, sys
from collections import Counter, defaultdict
BAND=[('a0','a1','b2'),('a1','a2','b2'),('a2','b2','b3'),('a2','a3','b3'),('a3','b3','b0'),('a3','b0','b1'),('a3','a0','b1'),('a0','b1','b2')]
def band(lo,hi):
    out=[]
    for t in BAND:
        f=tuple((hi if s[0]=='b' else lo)[int(s[1])] for s in t)
        if t[1][0]=='b': f=(f[0],f[2],f[1])
        out.append(f)
    return out
def faces_of(darts):
    seen=set();F=[]
    D={(x,y):z for x,y,z in darts}
    for (x,y),z in D.items():
        if (x,y) in seen: continue
        seen|={(x,y),(y,z),(z,x)}; F.append((x,y,z))
    return F
def canon(f):
    i=f.index(min(f)); return f[i:]+f[:i]
def check(F, n):
    V=set(v for f in F for v in f); assert len(V)==n and V==set(range(n))
    D={}
    for x,y,z in F:
        for a,b,c in ((x,y,z),(y,z,x),(z,x,y)):
            assert (a,b) not in D, "dart twice"; D[(a,b)]=c
    for (a,b) in D: assert (b,a) in D, "unpaired dart"
    E=len(D)//2; assert n-E+len(F)==2, "euler"
    adj=defaultdict(set)
    for a,b in D: adj[a].add(b)
    for v in V:   # link is one cycle
        nb=[b for (a,b) in D if a==v]; start=nb[0]; cur=start; cnt=0
        while True:
            cur=D[(v,cur)]; cnt+=1
            if cur==start: break
        assert cnt==len(nb)==len(adj[v]), "link"
    deg=[len(adj[v]) for v in range(n)]
    return deg
def sp(deg,k):
    c=Counter(deg); return max(sum(c[d+i] for i in range(k+1)) for d in c)
def build(base, t):
    n0=base['n']; F=faces_of(base['darts'])
    R1=[4+i for i in range(4)]; R2=set(8+i for i in range(4))
    b1=set(canon(f) for f in band(R1,[8,9,10,11]))
    assert set(canon(f) for f in band([0,1,2,3],R1))<=set(canon(f) for f in F), "band0 missing"
    assert b1<=set(canon(f) for f in F), "band1 missing"
    if t==0: return F,n0
    rings=[R1]+[[n0+4*s+i for i in range(4)] for s in range(t)]
    top=rings[-1]; ren={R1[i]:top[i] for i in range(4)}
    G=[]
    for f in F:
        if canon(f) in b1: G.append(tuple(ren.get(v,v) for v in f))
        else: G.append(f)
    for s in range(t): G+=band(rings[s],rings[s+1])
    return G, n0+4*t
T=int(sys.argv[1]); ok=0
for path in sys.argv[2:]:
    base=json.load(open(path))
    for t in range(T+1):
        G,n=build(base,t); deg=check(G,n)
        target=-(-(n+12)//2)+(1 if n%4==2 else 0)
        assert min(deg)>=5 and sp(deg,1)==target, (path,t,sp(deg,1),target)
        ok+=1
    print(path, "n0=",base['n'],"t<=",T,"OK", sorted(Counter(deg).items()))
print("total OK",ok)
