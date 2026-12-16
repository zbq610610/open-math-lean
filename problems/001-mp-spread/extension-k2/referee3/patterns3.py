# Independent enumeration of band patterns of length m directly from the paper's definition.
# f(i): b-index of the triple containing a_i a_{i+1};  S_i = set of j with a_i b_j b_{j+1}.
# The link of a_i is a_{i-1} - b_{f(i-1)} ... b_{f(i)} - a_{i+1}; the b-b part must be a path in the
# b-cycle from b_{f(i-1)} to b_{f(i)} (empty if equal), so S_i has at most 2 options. Every candidate
# is then re-checked against the full definition (pairs once, all links paths with right ends).
import sys, itertools
from collections import Counter
m=int(sys.argv[1])
def arcs(p,q):
    if p==q: return [frozenset()]
    cw=frozenset((p+s)%m for s in range((q-p)%m))          # j with b_j b_{j+1} going up
    ccw=frozenset((q+s)%m for s in range((p-q)%m))         # going down from p to q
    return [cw,ccw]
def check(P):
    A=lambda i:('a',i%m); B=lambda j:('b',j%m)
    for i in range(m):
        if sum(1 for t in P if A(i) in t and A(i+1) in t)!=1: return None
        if sum(1 for t in P if B(i) in t and B(i+1) in t)!=1: return None
    for t in P:
        na=sum(1 for s in t if s[0]=='a')
        if na==3 or na==0: return None
        ok=False
        for i in range(m):
            for j in range(m):
                if t in (frozenset([A(i),A(i+1),B(j)]),frozenset([A(i),B(j),B(j+1)])): ok=True
        if not ok: return None
    lam=[]
    for i in range(m):
        res=[]
        for X,lo,hi in ((A(i),A(i-1),A(i+1)),(B(i),B(i-1),B(i+1))):
            adj={}
            for t in P:
                if X in t:
                    p,q=tuple(t-{X}); adj.setdefault(p,[]).append(q); adj.setdefault(q,[]).append(p)
            ends=sorted(v for v in adj if len(adj[v])==1)
            if ends!=sorted([lo,hi]) or any(len(a)>2 for a in adj.values()): return None
            # connected path
            nE=sum(len(a) for a in adj.values())//2
            if nE!=len(adj)-1: return None
            seen={lo}; st=[lo]
            while st:
                x=st.pop()
                for y in adj[x]:
                    if y not in seen: seen.add(y); st.append(y)
            if len(seen)!=len(adj): return None
            res.append(len(adj)-2)
        lam.append(res)
    # lam[i]=[u(i),d(i)]
    return tuple(2+u+d for u,d in lam)
pats={}
for f in itertools.product(range(m),repeat=m):
    opts=[arcs(f[i-1],f[i]) for i in range(m)]
    for ch in itertools.product(*opts):
        cnt=Counter()
        for S in ch:
            for j in S: cnt[j]+=1
        if any(cnt[j]!=1 for j in range(m)): continue
        P=set()
        for i in range(m):
            P.add(frozenset([('a',i),('a',(i+1)%m),('b',f[i])]))
            for j in ch[i]: P.add(frozenset([('a',i),('b',j),('b',(j+1)%m)]))
        if len(P)!=2*m: continue
        P=frozenset(P)
        if P in pats: continue
        lam=check(P)
        if lam: pats[P]=lam
print('m',m,'patterns',len(pats))
c=Counter(tuple(sorted(l)) for l in pats.values())
for k,v in sorted(c.items()): print(k,v)
P6=[('a0','a1','b0'),('a1','a2','b0'),('a2','b0','b1'),('a2','a3','b1'),('a3','b1','b2'),('a3','b2','b3'),
    ('a3','a4','b3'),('a4','a5','b3'),('a5','b3','b4'),('a0','a5','b4'),('a0','b4','b5'),('a0','b0','b5')]
if m==6:
    P=frozenset(frozenset((s[0],int(s[1])) for s in t) for t in P6)
    print('P6 printed is a pattern:', P in pats, 'lambda', pats.get(P))
    tgt=[P for P,l in pats.items() if sorted(l)==[5,5,5,5,8,8]]
    print('patterns with lambda multiset 5^4 8^2:', len(tgt))
    print('of which lambda vector exactly (8,5,5,8,5,5):', sum(1 for P in tgt if pats[P]==(8,5,5,8,5,5)))
