"""Pattern graph for k=5 tubes of ring length 6 (used by capbuild.py): nodes are band patterns, K -> K' when the
ring between them gets degrees {5^5,11}.  Writes pg6.pkl = (patterns, (u,d) vectors, edges, patterns on cycles)."""
import sys,itertools,pickle
sys.path.insert(0,'.')
from collections import Counter,defaultdict
from bandpatterns import patterns
m=6; P6=list(patterns(m))
def ud(key):
    pairs=set()
    for tr in key:
        for p in tr:
            for q in tr:
                if p[0]=='a' and q[0]=='b': pairs.add((p[1],q[1]))
    return (tuple(sum(1 for (i,j) in pairs if i==v) for v in range(m)), tuple(sum(1 for (i,j) in pairs if j==v) for v in range(m)))
UD=[ud(k) for k in P6]
tgt=Counter({5:5,11:1})
byu=defaultdict(list)
for i,(u,d) in enumerate(UD): byu[u].append(i)
E=defaultdict(set)
for i,(u,d) in enumerate(UD):
    for ch in itertools.product(*[(3-a,9-a) for a in d]):
        if min(ch)<0 or Counter(2+a+b for a,b in zip(d,ch))!=tgt: continue
        for j in byu.get(tuple(ch),[]): E[i].add(j)
def reach(s):
    seen={s};st=[s]
    while st:
        x=st.pop()
        for y in E[x]:
            if y not in seen: seen.add(y);st.append(y)
    return seen
nodes=[i for i in list(E) if E[i]]
R={i:reach(i) for i in range(len(P6))}
oncyc=[i for i in nodes if any(i in R[j] for j in E[i])]
print('patterns',len(P6),'with out-edges',len(nodes),'on cycles',len(oncyc))
# cycle lengths via BFS distances parity
import math
g=0
for i in oncyc:
    dist={i:0};q=[i]
    while q:
        nq=[]
        for x in q:
            for y in E[x]:
                if y==i: g=math.gcd(g,dist[x]+1)
                if y not in dist: dist[y]=dist[x]+1; nq.append(y)
        q=nq
    for x in dist:
        for y in E[x]:
            if y in dist and i in R[y] and x in R[i]: g=math.gcd(g,dist[x]+1-dist[y])
print('gcd of cycle lengths',g)
pickle.dump((P6,UD,dict(E),oncyc),open('pg6.pkl','wb'))
