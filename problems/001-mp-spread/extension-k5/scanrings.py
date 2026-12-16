"""Look for places in a triangulation where a period of a k=5 tube (ring length 6, rings 5^5 11) can be inserted.
A chordless separating 6-cycle C with inside-neighbour counts x and outside counts y (in cyclic order) is a
'socket' if (x, y) = (d_P, u_Q) for an edge P -> Q of the class graph that lies on a cycle of that graph
(up to rotation, reflection and swapping the two sides).  Cutting along C and inserting the tube segment from Q
round the cycle back to P keeps every degree.  Usage: scanrings.py witness.json [...]"""
import sys, json, itertools, pickle, os
from collections import Counter, defaultdict
from bandpatterns import patterns
m=6
cache='/tmp/k1/ud6.pkl'
if os.path.exists(cache): UD=pickle.load(open(cache,'rb'))
else:
    P=patterns(m); UD=set()
    for key in P:
        pairs=set()
        for tr in key:
            for p in tr:
                for q in tr:
                    if p[0]=='a' and q[0]=='b': pairs.add((p[1],q[1]))
        u=tuple(sum(1 for (i,j) in pairs if i==v) for v in range(m))
        d=tuple(sum(1 for (i,j) in pairs if j==v) for v in range(m))
        UD.add((u,d))
    UD=sorted(UD); pickle.dump(UD,open(cache,'wb'))
tgt=Counter({5:5,11:1})
byu=defaultdict(list)
for i,(u,d) in enumerate(UD): byu[u].append(i)
adj=defaultdict(set)
for i,(u1,d1) in enumerate(UD):
    for j,(u2,d2) in enumerate(UD):
        r=tuple(2+a+b for a,b in zip(d1,u2))
        if Counter(r)==tgt: adj[i].add(j)
# edges on cycles: i->j with j reaching i
def reach(s):
    seen={s}; st=[s]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return seen
R={i:reach(i) for i in list(adj)}
sock=set()
for i in list(adj):
    for j in adj[i]:
        if i in R.get(j,()): sock.add((UD[i][1],UD[j][0]))
def variants(x,y):
    out=set()
    for a,b in ((x,y),(y,x)):
        for r in range(6):
            a2=a[r:]+a[:r]; b2=b[r:]+b[:r]
            out.add((a2,b2)); out.add((a2[::-1],b2[::-1]))
    return out
print('class edges on cycles',len(sock),flush=True)
for f in sys.argv[1:]:
    F=json.load(open(f))['faces']; G=defaultdict(set)
    for a,b,c in F: G[a]|={b,c}; G[b]|={a,c}; G[c]|={a,b}
    V=sorted(G); found=0; seen=set()
    for path in itertools.permutations(V,1):
        pass
    def cycles6():
        for s in V:
            def dfs(p):
                if len(p)==6:
                    if s in G[p[-1]]: yield list(p)
                    return
                for w in G[p[-1]]:
                    if w>s and w not in p: yield from dfs(p+[w])
            yield from dfs([s])
    for c in cycles6():
        key=frozenset(c)
        if key in seen: continue
        seen.add(key)
        if any(c[j] in G[c[i]] for i in range(6) for j in range(i+2,6) if not (i==0 and j==5)): continue  # chord
        rest=set(V)-set(c); comps=[]
        while rest:
            s=rest.pop(); comp={s}; st=[s]
            while st:
                x=st.pop()
                for y in G[x]:
                    if y in rest: rest.discard(y); comp.add(y); st.append(y)
            comps.append(comp)
        if len(comps)!=2: continue
        A=comps[0]
        x=tuple(len(G[v]&A) for v in c); y=tuple(len(G[v]-A-set(c)) for v in c)
        if any(v in sock for v in variants(x,y)):
            found+=1
            if found<=3: print(f,'socket',c,x,y)
    print(f,'sockets',found,flush=True)
