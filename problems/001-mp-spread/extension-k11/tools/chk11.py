"""k=11 witness check (no pattern graph needed): sphere triangulation (connected, each edge in two faces, Euler 2, vertex links are single cycles), min degree >= 5, prints sp_11 - T11.
Usage: python3 chk11.py vgen_output.txt ...  (writes w11_n<n>_<seq>.json in the current directory)"""
import sys, json, os
from collections import Counter, defaultdict
K=11
def T(n): return -(-(K*n+12)//(K+1))
def check(F):
    E=Counter(); V=set(); link=defaultdict(list)
    for f in F:
        a,b,c=f; V|=set(f)
        for x,y in ((a,b),(b,c),(c,a)): E[frozenset((x,y))]+=1
        link[a].append((b,c)); link[b].append((c,a)); link[c].append((a,b))
    assert all(v==2 for v in E.values()), 'edge'
    assert len(V)-len(E)+len(F)==2, 'euler'
    G=defaultdict(set)
    for e in E:
        x,y=tuple(e); G[x].add(y); G[y].add(x)
    s0=next(iter(V)); seen={s0}; st=[s0]
    while st:
        x=st.pop()
        for y in G[x]:
            if y not in seen: seen.add(y); st.append(y)
    assert len(seen)==len(V), 'connected'
    for v,L in link.items():
        nxt={}
        for x,y in L: assert x not in nxt; nxt[x]=y
        s=L[0][0]; cur=s; cnt=0
        while True:
            cur=nxt[cur]; cnt+=1
            if cur==s: break
        assert cnt==len(L), 'link'
    return {v:len(L) for v,L in link.items()}
for fn in sys.argv[1:]:
    line=[l for l in open(fn) if l.startswith('FACES')][0]
    F=[tuple(map(int,t.split(','))) for t in line.split()[1:]]
    deg=check(F); assert min(deg.values())>=5
    c=Counter(deg.values()); n=len(deg)
    sp=max(sum(c[d] for d in range(a,a+K+1)) for a in range(0,80))
    seq=' '.join('%d^%d'%kv for kv in sorted(c.items()))
    out='w11_n%d_%s.json'%(n,'_'.join('%d-%d'%kv for kv in sorted(c.items())))
    json.dump({'n':n,'seq':seq,'faces':[list(f) for f in F],'source':os.path.basename(fn)},open(out,'w'))
    print(out,'n',n,seq,'sp-T',sp-T(n))
