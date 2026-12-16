# Check P6 as printed in the paper: band-pattern axioms, u,d,lambda, symmetry, and which pattern number
import itertools
from collections import defaultdict
m=6
P6=["a0a1b0","a1a2b0","a2b0b1","a2a3b1","a3b1b2","a3b2b3","a3a4b3","a4a5b3","a5b3b4","a0a5b4","a0b4b5","a0b0b5"]
def parse(s): return frozenset((s[i],int(s[i+1])) for i in (0,2,4))
P=[parse(s) for s in P6]
assert len(set(P))==12
ok=True
for t in P:
    a=sorted(i for c,i in t if c=='a'); b=sorted(j for c,j in t if c=='b')
    if len(a)==2: ok&= (a[1]-a[0])%m in (1,m-1)
    else: ok&= (b[1]-b[0])%m in (1,m-1)
print('forms ok',ok)
for c in 'ab':
    for i in range(m):
        pair=frozenset([(c,i),(c,(i+1)%m)])
        n=sum(1 for t in P if pair<=t)
        if n!=1: print('ring pair',c,i,'in',n)
def link(x):
    adj=defaultdict(set)
    for t in P:
        if x in t:
            p,q=sorted(t-{x}); adj[p].add(q); adj[q].add(p)
    return adj
for c in 'ab':
    for i in range(m):
        adj=link((c,i)); ends=sorted(v for v in adj if len(adj[v])==1)
        want=sorted([(c,(i-1)%m),(c,(i+1)%m)])
        nedges=sum(len(s) for s in adj.values())//2
        path = ends==want and all(len(s)<=2 for s in adj.values()) and nedges==len(adj)-1
        # connectivity
        seen={ends[0]} if ends else set(); st=list(seen)
        while st:
            v=st.pop()
            for w in adj[v]:
                if w not in seen: seen.add(w); st.append(w)
        print(c,i,'link path a_{i-1}->a_{i+1}:',path and len(seen)==len(adj), 'link vertices',sorted(adj))
u=[sorted(j for j in range(m) if any({('a',i),('b',j)}<=t for t in P)) for i in range(m)]
d=[sorted(i for i in range(m) if any({('a',i),('b',j)}<=t for t in P)) for j in range(m)]
for i in range(m): print('i',i,'u: b',u[i],'d: a',d[i],'lambda',2+len(u[i])+len(d[i]))
sh=lambda t,s:frozenset((c,(k+s)%m) for c,k in t)
print('invariant under shift by 3:',set(sh(t,3) for t in P)==set(P))
