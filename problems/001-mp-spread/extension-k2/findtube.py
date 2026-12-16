"""Find P-tubes (rings R0,R1,R2 of length m, 3m distinct vertices, P(R0,R1) u P(R1,R2) faces of G) for
band patterns P whose lambda multiset is a target, and verify the insertion family G_t for t<=TMAX by
checking the face-set characterization directly (every edge in exactly two faces, every link one cycle,
connected (checked by search since 2026-12-16), Euler).  Input: lines "seq | a,b,c a,b,c ..." as printed by tri_seq with FACES=1.
Usage: python3 findtube.py m 5,5,8 TMAX < faces.txt"""
import sys, os
from collections import Counter, defaultdict
from bandpatterns import patterns
m=int(sys.argv[1]); tgt=Counter(map(int,sys.argv[2].split(','))); TMAX=int(sys.argv[3])
pats=[(P,lam) for P,lam in patterns(m).items() if Counter(lam)==tgt]
def band(P,lo,hi):  # P on symbols ('a',i),('b',j); a -> lo ring, b -> hi ring
    return [frozenset((lo if c=='a' else hi)[i] for c,i in t) for t in P]
def charcheck(F):
    F=[frozenset(f) for f in F]; assert all(len(f)==3 for f in F)
    if len(set(F))!=len(F): return 'repeat'
    E=Counter(); V=set(); L=defaultdict(list)
    for f in F:
        a,b,c=sorted(f); V|=f
        for e in ((a,b),(a,c),(b,c)): E[e]+=1
        for x in f: L[x].append(tuple(sorted(f-{x})))
    if any(c!=2 for c in E.values()): return 'edge'
    if len(V)-len(E)+len(F)!=2: return 'euler'
    adj0=defaultdict(set)
    for a,b in E: adj0[a].add(b); adj0[b].add(a)
    st=[next(iter(V))]; seen={st[0]}
    while st:
        x=st.pop()
        for y in adj0[x]:
            if y not in seen: seen.add(y); st.append(y)
    if seen!=V: return 'disconnected'
    deg={}
    for x,ed in L.items():
        adj=defaultdict(list)
        for p,q in ed: adj[p].append(q); adj[q].append(p)
        if any(len(a)!=2 for a in adj.values()): return 'link'
        s=next(iter(adj)); prev=None; cur=s; k=0
        while True:
            nx=adj[cur][0] if adj[cur][0]!=prev else adj[cur][1]; prev,cur=cur,nx; k+=1
            if cur==s: break
        if k!=len(adj): return 'link2'
        deg[x]=len(adj)
    return deg
def tubes(F,maxhits=1):
    Fs=set(frozenset(f) for f in F); V=sorted(set(v for f in F for v in f)); hits=[]
    onedge=defaultdict(list)
    for f in Fs:
        for x in f:
            for y in f:
                if x<y: onedge[(x,y)].append(f)
    for P,lam in pats:
        T=[(0,t) for t in P]+[(1,t) for t in P]   # (k,triple): a->R_k, b->R_{k+1}
        sym=lambda k,s:(k if s[0]=='a' else k+1, s[1])
        trip=[tuple(sym(k,s) for s in t) for k,t in T]
        # order triples so each shares an edge (2 symbols) with earlier ones
        order=[0]; done={0}
        while len(order)<len(trip):
            seen=set(s for i in order for s in trip[i])
            for i in range(len(trip)):
                if i not in done and sum(s in seen for s in trip[i])>=2: order.append(i); done.add(i); break
            else: break
        if len(order)<len(trip): continue
        def rec(j,asg,used):
            if j==len(order):
                hits.append((P,lam,dict(asg))); return len(hits)>=maxhits
            t=trip[order[j]]; known=[s for s in t if s in asg]
            if len(known)==3:
                return frozenset(asg[s] for s in t) in Fs and rec(j+1,asg,used)
            s1,s2=known; u=[s for s in t if s not in asg][0]
            x,y=sorted((asg[s1],asg[s2]))
            for f in onedge.get((x,y),[]):
                w=next(iter(f-{x,y}))
                if w in used: continue
                asg[u]=w; used.add(w)
                if rec(j+1,asg,used): return True
                del asg[u]; used.discard(w)
            return False
        t0=trip[order[0]]
        for f in Fs:
            fl=list(f)
            import itertools
            for perm in itertools.permutations(fl):
                asg=dict(zip(t0,perm))
                if rec(1,asg,set(perm)): return hits
    return hits
def family(F,P,asg,t):
    R=lambda k:[asg[(k,i)] for i in range(m)]
    R0,R1,R2=R(0),R(1),R(2)
    bands=set(band(P,R0,R1))|set(band(P,R1,R2))
    C=[frozenset(f) for f in F if frozenset(f) not in bands]
    nv=max(v for f in F for v in f)+1
    rings=[R0,R1,R2]+[list(range(nv+m*s,nv+m*s+m)) for s in range(t)]
    phi={R2[i]:rings[2+t][i] for i in range(m)}
    Ft=[frozenset(phi.get(v,v) for v in f) for f in C]
    for k in range(t+2): Ft+=band(P,rings[k],rings[k+1])
    return Ft
for line in sys.stdin:
    if '|' not in line: continue
    seq,fs=line.split('|'); F=[tuple(map(int,x.split(','))) for x in fs.split()]
    h=tubes(F)
    if not h: print(seq.strip(),'no tube'); continue
    P,lam,asg=h[0]
    d0=charcheck(F); base=Counter(d0.values()); ok=True
    for t in range(TMAX+1):
        d=charcheck(family(F,P,asg,t))
        if isinstance(d,str) or Counter(d.values())!=base+Counter({x:t*c for x,c in Counter(lam).items()}): ok=False; print('FAIL t',t,d if isinstance(d,str) else ''); break
        c=Counter(d.values()); nn=len(d); K=int(os.environ.get('K','2'))
        spt=max(sum(c[a+j] for j in range(K+1)) for a in c)
        if spt!=-(-(K*nn+12)//(K+1)): print('n',nn,'sp%d'%K,spt,'not at bound'); ok=False; break
    import os, json
    if os.environ.get('SAVE') and ok:
        json.dump({'seq':seq.strip(),'faces':[list(f) for f in F],'rings':[[asg[(k,i)] for i in range(m)] for k in range(3)],
                   'lambda':list(lam),'pattern':sorted(''.join(c+str(i) for c,i in sorted(t)) for t in P)},open(os.environ['SAVE'],'w'))
    print(seq.strip(),'tube',[[asg[(k,i)] for i in range(m)] for k in range(3)],'lambda',lam,'family t<=%d ok'%TMAX if ok else 'family FAIL')
    break
