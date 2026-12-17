"""Shared helpers for capbuild.py / verifybase5.py (pattern graph, bands, sphere check)."""
import os, sys, pickle, subprocess
from collections import Counter, defaultdict
_d=os.path.dirname(os.path.abspath(__file__)); _pk=os.path.join(_d,'pg6.pkl')
if not os.path.exists(_pk): subprocess.run([sys.executable,'patterngraph5.py'],cwd=_d,check=True)
P6,UD,E,oncyc=pickle.load(open(_pk,'rb'))
def norm(K): return tuple(sorted(tuple(sorted(tuple(x) for x in tr)) for tr in K))
_idx={norm(K):i for i,K in enumerate(P6)}
def key_of(walkentry): return _idx[norm(walkentry)]
def T5(n): return -(-(5*n+12)//6)
def band(K,lo,hi): return [tuple((lo if t=='a' else hi)[i] for t,i in tr) for tr in K]
def shortest_cycle(s):
    par={s:None}; q=[s]
    while q:
        nq=[]
        for x in q:
            for y in E.get(x,()):
                if y==s:
                    path=[x]
                    while par[path[-1]] is not None: path.append(par[path[-1]])
                    return path[::-1]+[s]
                if y not in par: par[y]=x; nq.append(y)
        q=nq
    return None
def charcheck(F):
    F=[frozenset(f) for f in F]
    if any(len(f)!=3 for f in F) or len(set(F))!=len(F): return None
    Ec=Counter(); V=set()
    for f in F:
        a,b,c=sorted(f,key=str); V|=f; Ec[(a,b)]+=1; Ec[(a,c)]+=1; Ec[(b,c)]+=1
    if any(v!=2 for v in Ec.values()) or len(V)-len(Ec)+len(F)!=2: return None
    G0=defaultdict(set)
    for (a,b) in Ec: G0[a].add(b); G0[b].add(a)
    seen={next(iter(V))}; st=list(seen)
    while st:
        x=st.pop()
        for y in G0[x]:
            if y not in seen: seen.add(y); st.append(y)
    if len(seen)!=len(V): return None   # connected
    Lk=defaultdict(list)
    for f in F:
        for v in f: Lk[v].append(tuple(f-{v}))
    for v,es in Lk.items():
        g=defaultdict(list)
        for a,b in es: g[a].append(b); g[b].append(a)
        if any(len(x)!=2 for x in g.values()): return None
        start=es[0][0]; prev=None; cur=start; cnt=0
        while True:
            nx=g[cur][0] if g[cur][0]!=prev else g[cur][1]
            prev,cur=cur,nx; cnt+=1
            if cur==start: break
        if cnt!=len(g): return None
    deg=Counter()
    for (a,b) in Ec: deg[a]+=1; deg[b]+=1
    return deg
