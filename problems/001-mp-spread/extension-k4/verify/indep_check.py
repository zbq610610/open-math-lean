"""Independent check (written for review round 1): independent re-implementation (shares no code with icocover.py / coverglue.py / verifyfamily4.py).
 (A) icosahedron from the face list printed in main.tex (lines 211-214);
 (B) G_d from the voltages printed in main.tex (lines 223-226), monodromy around every vertex of I;
 (C) simple-sphere-triangulation test + degree sequence + sp_4 for G_d, d=1..DMAX;
 (D) families G_d^D from data/family4_mod*.json recipes (only S, cyc, B, Bcyc, map are read), d=1..DMAX;
     plus the chord check of the disc D against the edges of I outside S.
Usage: python3 indep_check.py [DMAX]   (run from extension-k4/referee1)"""
import sys, json, glob, os
from collections import Counter, defaultdict
DMAX=int(sys.argv[1]) if len(sys.argv)>1 else 30
# (A) icosahedron as printed: {0,i,i+1},{i,i+5,i+1},{i+1,i+5,i+6},{11,i+6,i+5}, upper in 1..5, lower in 6..10
up=lambda k:(k-1)%5+1; lo=lambda k:(k-6)%5+6
I=[]
for i in range(1,6):
    I+= [(0,up(i),up(i+1)),(up(i),lo(i+5),up(i+1)),(up(i+1),lo(i+5),lo(i+6)),(11,lo(i+6),lo(i+5))]
I=[tuple(f) for f in I]
def check_sphere(F):
    """F: list of 3-tuples of hashable vertex ids. Returns degree dict if F is a simplicial triangulation of S^2
    (simple graph), else a string with the reason."""
    if any(len(set(f))<3 for f in F): return 'degenerate face'
    if len(set(frozenset(f) for f in F))!=len(F): return 'repeated face'
    ef=defaultdict(int)
    for f in F:
        for a,b in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])): ef[frozenset((a,b))]+=1
    if any(c!=2 for c in ef.values()): return 'edge (vertex pair) not in exactly 2 faces -> multi-edge or boundary'
    V=set(v for f in F for v in f)
    nbr=defaultdict(set)
    for e in ef:
        a,b=tuple(e); nbr[a].add(b); nbr[b].add(a)
    # links: for each vertex, the opposite edges must form one cycle through all neighbours
    lk=defaultdict(list)
    for f in F:
        for j in range(3): lk[f[j]].append((f[(j+1)%3],f[(j+2)%3]))
    for v in V:
        g=defaultdict(set)
        for a,b in lk[v]: g[a].add(b); g[b].add(a)
        if set(g)!=nbr[v] or any(len(s)!=2 for s in g.values()): return 'bad link at %r'%(v,)
        start=next(iter(g)); seen={start}; prev=None; cur=start
        while True:
            nxt=[w for w in g[cur] if w!=prev][0] if prev is not None else next(iter(g[cur]))
            if nxt==start: break
            if nxt in seen: return 'link not a cycle'
            seen.add(nxt); prev,cur=cur,nxt
        if len(seen)!=len(g): return 'link of %r not connected'%(v,)
    # connected
    st=[next(iter(V))]; seen={st[0]}
    while st:
        x=st.pop()
        for y in nbr[x]:
            if y not in seen: seen.add(y); st.append(y)
    if seen!=V: return 'disconnected'
    if len(V)-len(ef)+len(F)!=2: return 'Euler characteristic %d'%(len(V)-len(ef)+len(F))
    return {v:len(nbr[v]) for v in V}
dI=check_sphere(I); assert isinstance(dI,dict) and set(dI.values())=={5} and len(dI)==12, dI
# (B) cover.  sigma1=(0 1)(2 3)..., sigma2=(1 2)(3 4)..., tau = sigma2 o sigma1 (sigma1 first)
def perms(d):
    s1=list(range(d)); s2=list(range(d))
    for i in range(0,d-1,2): s1[i],s1[i+1]=i+1,i
    for i in range(1,d-1,2): s2[i],s2[i+1]=i+1,i
    tau=[s2[s1[i]] for i in range(d)]
    return s1,s2,tau
def face_of(*vs):
    s=set(vs); return [f for f in I if s<=set(f)]
def gluings(d):
    """dict: (face_index_f, face_index_g) -> permutation applied going from f to g"""
    s1,s2,tau=perms(d); idp=list(range(d)); inv=lambda p:[p.index(i) for i in range(d)]
    G={}
    for a in range(len(I)):
        for b in range(len(I)):
            if a!=b and len(set(I[a])&set(I[b]))==2: G[(a,b)]=idp
    def setp(x,y,p,fromface=None):
        fs=[I.index(f) for f in face_of(x,y)]; assert len(fs)==2
        f,g=fs
        if fromface is not None:
            f=I.index(fromface); g=[h for h in fs if h!=f][0]
        G[(f,g)]=p; G[(g,f)]=inv(p)
    setp(0,2,s1); setp(0,3,s2); setp(1,5,s2); setp(1,10,s1)
    f012=[f for f in I if set(f)=={0,1,2}][0]
    setp(0,1,tau,fromface=f012)          # passing from {0,1,2} to {0,1,5}
    return G
def build_cover(d):
    G=gluings(d); par={}
    def find(x):
        par.setdefault(x,x)
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for (a,b),p in G.items():
        for v in set(I[a])&set(I[b]):
            for i in range(d): par[find((v,a,i))]=find((v,b,p[i]))
    return [tuple(find((v,k,i)) for v in I[k]) for k in range(len(I)) for i in range(d)], find
def monodromy(d,y,start):
    """go once around y starting in face index start; compose the permutations of the edges crossed"""
    G=gluings(d); faces=[k for k in range(len(I)) if y in I[k]]
    cur=start; prev=None; p=list(range(d)); seq=[]
    for _ in range(5):
        nxt=[k for k in faces if k!=cur and len(set(I[k])&set(I[cur]))==2 and k!=prev]
        nxt=nxt[0]
        q=G[(cur,nxt)]; p=[q[p[i]] for i in range(d)]; prev,cur=cur,nxt
    assert cur==start
    return p
T4=lambda n:-(-(4*n+12)//5)
def sp4(c): return max(sum(c.get(x+j,0) for j in range(5)) for x in range(1,max(c)+1))
bad=0
s1_,s2_,_=perms(6)
for y in range(12):
    for st in [k for k in range(len(I)) if y in I[k]]:
        m=monodromy(6,y,st)
        exp={2:s1_,10:s1_,3:s2_,5:s2_}.get(y,list(range(6)))
        # around 2,3,5,10 compare cycle type (conjugacy) and, in the faces named in the paper, equality
        if sorted(len(c) for c in [m]) and Counter(i==m[i] for i in range(6))!=Counter(i==exp[i] for i in range(6)):
            bad+=1; print('monodromy mismatch',y,I[st],m)
# the readings in the faces {0,2,3} and {1,5,10} claimed on lines 250-252
f023=I.index([f for f in I if set(f)=={0,2,3}][0]); f1510=I.index([f for f in I if set(f)=={1,5,10}][0])
r=[monodromy(6,2,f023),monodromy(6,3,f023),monodromy(6,5,f1510),monodromy(6,10,f1510)]
print('readings in {0,2,3}: around 2 = sigma1?',r[0]==s1_,' around 3 = sigma2?',r[1]==s2_)
print('readings in {1,5,10}: around 5 = sigma2?',r[2]==s2_,' around 10 = sigma1?',r[3]==s1_)
bad+= not all([r[0]==s1_,r[1]==s2_,r[2]==s2_,r[3]==s1_])
for d in range(1,DMAX+1):
    F,_=build_cover(d); res=check_sphere(F)
    if isinstance(res,str): bad+=1; print('G_%d'%d,res); continue
    c=Counter(res.values()); n=len(res)
    ok= n==10*d+2 and c=={5:8*d+4,10:2*d-2} if d>1 else c=={5:12}
    ok= ok and sp4(c)==T4(n)
    bad+=not ok
    if d<=4 or d==DMAX or not ok: print('G_%d n=%d %s sp4=%d T4=%d %s'%(d,n,dict(c),sp4(c),T4(n),'ok' if ok else 'BAD'))
# (D) families
E={0,1,3,7,8,9}
Iedges=set(frozenset(e) for f in I for e in ((f[0],f[1]),(f[1],f[2]),(f[0],f[2])))
for fn in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','family4_mod*.json'))):
    R=json.load(open(fn))['recipe']; r=int(fn.split('mod')[1].split('.')[0])
    S=[tuple(f) for f in R['S']]; cyc=R['cyc']; B=[tuple(f) for f in R['B']]; Bcyc=R['Bcyc']; mp=R['map']
    Sidx=[I.index([f for f in I if set(f)==set(g)][0]) for g in S]
    # boundary of S computed independently
    ec=Counter(frozenset(e) for g in S for e in ((g[0],g[1]),(g[1],g[2]),(g[0],g[2])))
    bdS=set(e for e,c in ec.items() if c==1); intS=set(e for e,c in ec.items() if c==2)
    cycE=set(frozenset((cyc[i],cyc[(i+1)%len(cyc)])) for i in range(len(cyc)))
    assert bdS==cycE, (fn,'boundary of S != cyc')
    Svs=set(v for g in S for v in g); assert Svs==set(cyc), 'S has interior vertices'
    assert not (Svs & {0,1,2,3,5,10})
    # disc D: boundary must be Bcyc
    eb=Counter(frozenset(e) for g in B for e in ((g[0],g[1]),(g[1],g[2]),(g[0],g[2])))
    bdB=set(e for e,c in eb.items() if c==1)
    assert bdB==set(frozenset((Bcyc[i],Bcyc[(i+1)%len(Bcyc)])) for i in range(len(Bcyc))), 'boundary of D'
    # phi: Bcyc[j] -> cyc[mp[j]]; is it cyclic-order preserving or reversing?
    m=len(cyc); diffs=set((mp[(j+1)%m]-mp[j])%m for j in range(m))
    orient='preserving' if diffs=={1} else ('reversing' if diffs=={m-1} else 'NOT dihedral')
    # chords of D between boundary vertices (interior edges of D with both ends on C)
    chords=[tuple(e) for e,c in eb.items() if c==2 and all(x in Bcyc for x in e)]
    phiI={Bcyc[j]:cyc[mp[j]] for j in range(m)}
    chI=[frozenset(phiI[x] for x in e) for e in chords]
    outside=[e for e in chI if e in Iedges and e not in intS]
    print(fn.split('/')[-1],'S boundary',cyc,'|D| faces',len(B),'interior vertices',len(set(v for g in B for v in g))-m,
          'phi',orient,'chords of D ->',[tuple(sorted(e)) for e in chI],'clash with I-edge outside S:',outside)
    bad+= bool(outside) or orient=='NOT dihedral'
    for d in range(1,DMAX+1):
        F,find=build_cover(d)
        keep=[F[k*d+i] for k in range(len(I)) for i in range(d) if not (k in Sidx and i==0)]
        v0={}
        for k in Sidx:
            for v in I[k]: v0[v]=find((v,k,0))
        phi={Bcyc[j]:v0[cyc[mp[j]]] for j in range(m)}
        GF=keep+[tuple(phi.get(x,('D',x)) for x in g) for g in B]
        res=check_sphere(GF)
        if isinstance(res,str):
            print('  d',d,'NOT a simple triangulation:',res); 
            if d>=3: bad+=1
            continue
        c=Counter(res.values()); n=len(res)
        ok=min(c)>=5 and n%10==r and sp4(c)==T4(n)+(r in E)
        if d>=3: bad+=not ok
        if d in (1,2,3,DMAX) or not ok:
            print('  d=%d n=%d %s sp4-T4=%d %s'%(d,n,' '.join('%d^%d'%x for x in sorted(c.items())),sp4(c)-T4(n),'ok' if ok else 'BAD (d<3 not claimed)' if d<3 else 'BAD'))
print('bad',bad)
