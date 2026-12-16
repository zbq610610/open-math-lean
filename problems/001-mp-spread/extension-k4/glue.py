"""General version of ../extension-k3/glue8.py: keep the tube side of a base graph (cut along its ring R2 or R0, which
keeps both bands of the tube), and glue onto it a disk cut out of another triangulation G along a cycle of the ring
length m. Prints every glued graph that is a triangulation with minimum degree 5 and sp_K = T_K (+EXTRA).
Usage: K=4 python3 glue.py base.json G.json [G2.json ...]   (env EXTRA=0, OUT=dir for the glued files)"""
import sys, json, os
from collections import defaultdict, Counter
EXTRA=int(os.environ.get('EXTRA','0')); K=int(os.environ.get('K','4')); OUT=os.environ.get('OUT','/tmp/k1/glue4')
os.makedirs(OUT,exist_ok=True)
def T3(n): return -(-(K*n+12)//(K+1))
def sp3(degs):
    c=Counter(degs); return max(sum(c[d+j] for j in range(K+1)) for d in range(3,max(degs)+1))
def charcheck(F):
    E=Counter(); V=set(); L=defaultdict(list)
    if len(set(frozenset(f) for f in F))!=len(F): return False
    for f in F:
        a,b,c=sorted(f); V|=set(f)
        if len({a,b,c})<3: return False
        for e in ((a,b),(a,c),(b,c)): E[e]+=1
        for x in f: L[x].append(tuple(sorted(set(f)-{x})))
    if any(c!=2 for c in E.values()): return False
    if len(V)-len(E)+len(F)!=2: return False
    for x,es in L.items():   # link is one cycle
        adj=defaultdict(list)
        for a,b in es: adj[a].append(b); adj[b].append(a)
        if any(len(v)!=2 for v in adj.values()): return False
        st=[es[0][0]]; seen={st[0]}
        while st:
            y=st.pop()
            for z in adj[y]:
                if z not in seen: seen.add(z); st.append(z)
        if len(seen)!=len(adj): return False
    adj0=defaultdict(set)
    for a,b in E: adj0[a].add(b); adj0[b].add(a)
    st=[next(iter(V))]; seen={st[0]}
    while st:
        y=st.pop()
        for z in adj0[y]:
            if z not in seen: seen.add(z); st.append(z)
    return seen==V
def sides(F,cyc):
    """split faces of F by the cycle (list of vertices); return two face lists"""
    ce=set(frozenset((cyc[i],cyc[(i+1)%len(cyc)])) for i in range(len(cyc)))
    Fs=[tuple(f) for f in F]; e2f=defaultdict(list)
    for i,f in enumerate(Fs):
        for a,b in ((f[0],f[1]),(f[0],f[2]),(f[1],f[2])): e2f[frozenset((a,b))].append(i)
    comp=[-1]*len(Fs); k=0
    for s in range(len(Fs)):
        if comp[s]>=0: continue
        comp[s]=k; st=[s]
        while st:
            i=st.pop(); f=Fs[i]
            for a,b in ((f[0],f[1]),(f[0],f[2]),(f[1],f[2])):
                e=frozenset((a,b))
                if e in ce: continue
                for j in e2f[e]:
                    if comp[j]<0: comp[j]=k; st.append(j)
        k+=1
    if k!=2: return None
    return [[Fs[i] for i in range(len(Fs)) if comp[i]==c] for c in (0,1)]
def cyclesm(F,M):
    adj=defaultdict(set)
    for f in F:
        for x in f:
            for y in f:
                if x!=y: adj[x].add(y)
    out=set()
    for s in adj:
        path=[s]
        def dfs(v):
            if len(path)==M:
                if s in adj[v]: out.add(tuple(path))
                return
            for w in adj[v]:
                if w>s and w not in path:
                    path.append(w); dfs(w); path.pop()
        dfs(s)
    # canonical: drop duplicates by rotation/reflection
    res={}
    for c in out:
        key=tuple(sorted(tuple(sorted((c[i],c[(i+1)%M]))) for i in range(M)))
        res[key]=c
    return list(res.values())
base=json.load(open(sys.argv[1])); BF=[tuple(f) for f in base['faces']]; R0,R1,R2=base['rings']
halves=[]
for R in (R2,R0):
    sd=sides(BF,R)
    # keep the side containing the ring R1
    keep=[S for S in sd if any(R1[0] in f for f in S)][0]
    halves.append((R,keep))
found=0
for gfn in sys.argv[2:]:
    G=json.load(open(gfn)); GF=[tuple(f) for f in G['faces']]
    M=len(R0); cyc=cyclesm(GF,M)
    print(gfn,'%d-cycles'%M,len(cyc),flush=True)
    for c in cyc:
        sd=sides(GF,c)
        if sd is None: continue
        for B in sd:
            fB=Counter(x for f in B for x in f)
            inner=set(x for f in B for x in f)-set(c)
            for R,T in halves:
                fT=Counter(x for f in T for x in f)
                for rot in range(M):
                    for refl in (1,-1):
                        mp={c[(rot+refl*i)%M]:R[i] for i in range(M)}
                        degs_c=[fT[R[i]]+fB[c[(rot+refl*i)%M]] for i in range(M)]
                        if min(degs_c)<5: continue
                        off=10000
                        mp.update({x:off+x for x in inner})
                        NF=T+[tuple(mp[x] for x in f) for f in B]
                        deg=Counter(x for f in NF for x in f)
                        n=len(deg); D=list(deg.values())
                        if min(D)<5 or sp3(D)>T3(n)+EXTRA: continue
                        if not charcheck(NF): continue
                        found+=1
                        cnt=Counter(D)
                        print('FOUND n',n,' '.join(f'{d}^{cnt[d]}' for d in sorted(cnt)),'from',gfn,'cycle',c,'rot',rot,refl,'ring',R==R2,flush=True)
                        lab={v:i for i,v in enumerate(sorted(deg))}
                        out={'seq':' '.join(f'{d}^{cnt[d]}' for d in sorted(cnt)),'faces':[[lab[x] for x in f] for f in NF],
                             'rings':[[lab[x] for x in r] for r in (R0,R1,R2)],'pattern':base['pattern'],
                             'found_by':f'glue.py {sys.argv[1]} + {gfn} cycle {list(c)} rot {rot} refl {refl}'}
                        json.dump(out,open(f'{OUT}/g{n}_{found}.json','w'))
print('done found',found)
