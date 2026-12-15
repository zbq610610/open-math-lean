import json, sys, itertools
from collections import Counter, defaultdict
import os; D=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data') + '/'
def load(f):
    if f.endswith('.txt'):
        line=open(D+f).readline().split()
        return set(frozenset(map(int,x.split(','))) for x in line)
    d=json.load(open(D+f)); return set(frozenset(x) for x in d['darts'])
def link(F,v):
    L=defaultdict(set)
    for f in F:
        if v in f:
            x,y=sorted(f-{v}); L[x].add(y); L[y].add(x)
    return L
def is_cycle(L):
    if not L or any(len(s)!=2 for s in L.values()): return False
    s=next(iter(L)); seen={s}; st=[s]
    while st:
        u=st.pop()
        for w in L[u]:
            if w not in seen: seen.add(w); st.append(w)
    return len(seen)==len(L)
def is_path(L,a,b):
    if a==b or a not in L or b not in L: return False
    if len(L[a])!=1 or len(L[b])!=1: return False
    if any(len(s)!=2 for k,s in L.items() if k not in (a,b)): return False
    seen={a}; st=[a]
    while st:
        u=st.pop()
        for w in L[u]:
            if w not in seen: seen.add(w); st.append(w)
    return len(seen)==len(L)
def char(F):
    assert all(len(f)==3 for f in F)
    V=set().union(*F); E=set()
    for f in F:
        for p in itertools.combinations(sorted(f),2): E.add(p)
    for v in V:
        if not is_cycle(link(F,v)): return None,'link %d'%v
    adj=defaultdict(set)
    for a,b in E: adj[a].add(b); adj[b].add(a)
    s=next(iter(V)); seen={s}; st=[s]
    while st:
        u=st.pop()
        for w in adj[u]:
            if w not in seen: seen.add(w); st.append(w)
    if len(seen)!=len(V): return None,'disconnected'
    if len(V)-len(E)+len(F)!=2: return None,'euler'
    return {v:len(adj[v]) for v in V},'ok'
def sp1(deg):
    c=Counter(deg.values()); return max(c[d]+c[d+1] for d in range(0,max(c)+1))
def T(n): return -(-(n+12)//2)
