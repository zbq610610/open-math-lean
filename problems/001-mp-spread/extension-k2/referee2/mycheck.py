# Independent checker (referee2). For each json: (i) links single cycles, (ii) connected, (iii) Euler,
# degrees, sp2; base files: rings distinct, P6 bands are faces (pattern as printed in paper), caps meeting R0&R2,
# caps meeting R1, own construction of G_t (t<=12) with degree multiset and sp2.
import json, sys
from collections import Counter, defaultdict
P6=["a0a1b0","a1a2b0","a2b0b1","a2a3b1","a3b1b2","a3b2b3","a3a4b3","a4a5b3","a5b3b4","a0a5b4","a0b4b5","a0b0b5"]
P=[[(s[i],int(s[i+1])) for i in (0,2,4)] for s in P6]
def T(n): return -(-(2*n+12)//3)
def check(F):
    F=[frozenset(f) for f in F]
    if any(len(f)!=3 for f in F) or len(set(F))!=len(F): return None,'bad members'
    V=set().union(*F); E=set()
    L=defaultdict(list)
    for f in F:
        for x in f:
            p,q=sorted(f-{x}); L[x].append((p,q))
        a,b,c=sorted(f); E|={(a,b),(a,c),(b,c)}
    deg={}
    for x in V:
        adj=defaultdict(list)
        for p,q in L[x]: adj[p].append(q); adj[q].append(p)
        if any(len(v)!=2 for v in adj.values()): return None,'link not 2-regular at %s'%x
        s=next(iter(adj)); seen={s}; st=[s]
        while st:
            v=st.pop()
            for w in adj[v]:
                if w not in seen: seen.add(w); st.append(w)
        if len(seen)!=len(adj): return None,'link not connected at %s'%x
        deg[x]=len(adj)
    g=defaultdict(set)
    for a,b in E: g[a].add(b); g[b].add(a)
    s=next(iter(V)); seen={s}; st=[s]
    while st:
        v=st.pop()
        for w in g[v]:
            if w not in seen: seen.add(w); st.append(w)
    if len(seen)!=len(V): return None,'not connected'
    if len(V)-len(E)+len(F)!=2: return None,'euler %d'%(len(V)-len(E)+len(F))
    return deg,'ok'
def sp2(deg):
    c=Counter(deg.values()); return max(sum(c[d+j] for j in range(3)) for d in range(min(c),max(c)+1))
def band(lo,hi): return [frozenset((lo if c=='a' else hi)[i] for c,i in t) for t in P]
for fn in sys.argv[1:]:
    d=json.load(open(fn)); F=d['faces']; deg,msg=check(F)
    if deg is None: print(fn,'FAIL',msg); continue
    n=len(deg); c=Counter(deg.values())
    print(fn,'n',n,'faces',len(F),msg,'deg',' '.join('%d^%d'%x for x in sorted(c.items())),'mindeg',min(c),'sp2',sp2(deg),'T',T(n),'seqfield_match',d['seq']==' '.join('%d^%d'%x for x in sorted(c.items())))
    if 'rings' in d:
        R=d['rings']; allv=[v for r in R for v in r]
        Fs=set(frozenset(f) for f in F)
        B=set(band(R[0],R[1]))|set(band(R[1],R[2]))
        caps=[f for f in Fs if f not in B]
        print('   rings distinct',len(set(allv))==18,'bands in F',B<=Fs,'#caps',len(caps),
              'caps meeting R0&R2',sum(1 for f in caps if f&set(R[0]) and f&set(R[2])),
              'caps meeting R1',sum(1 for f in caps if f&set(R[1])),
              'R1 degrees',[deg[v] for v in R[1]],'file pattern==paper P6',sorted(d['pattern'])==sorted(P6))
        nv=max(allv+[v for f in F for v in f])+1; bad=0
        for t in range(0,13):
            rings=[R[0],R[1],R[2]]+[list(range(nv+6*s,nv+6*s+6)) for s in range(t)]
            phi={R[2][i]:rings[2+t][i] for i in range(6)}
            Ft=[frozenset(phi.get(v,v) for v in f) for f in caps]
            for k in range(t+2): Ft+=band(rings[k],rings[k+1])
            dt,m=check(Ft)
            if dt is None or Counter(dt.values())!=c+Counter({5:4*t,8:2*t}) or sp2(dt)!=T(n+6*t) or len(dt)!=n+6*t: bad+=1; print('   t',t,'BAD',m)
        print('   own G_t for t=0..12: bad',bad)
