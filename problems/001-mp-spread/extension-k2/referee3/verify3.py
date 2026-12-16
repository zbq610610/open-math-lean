# Referee-3 independent check of data files and of the insertion families.
import json, sys, glob, itertools
from collections import Counter, defaultdict
D='../data/'
X={15,16,17,19,22}
T=lambda n:-(-(2*n+12)//3)
def tri_check(F):
    """Return degree dict if F is the face set of a maximal planar graph (Lemma char + independent orbit test)."""
    F=[frozenset(f) for f in F]
    assert all(len(f)==3 for f in F)
    if len(set(F))!=len(F): return 'dup'
    V=set().union(*F); E=Counter()
    link=defaultdict(list)
    for f in F:
        for x in f:
            p,q=sorted(f-{x}); link[x].append((p,q))
        for e in itertools.combinations(sorted(f),2): E[e]+=1
    if set(E.values())!={2}: return 'edge mult'
    deg={}
    for x,L in link.items():
        adj=defaultdict(set)
        for p,q in L: adj[p].add(q); adj[q].add(p)
        if any(len(s)!=2 for s in adj.values()): return 'link deg'
        # single cycle: connected
        s=next(iter(adj)); seen={s}; st=[s]
        while st:
            y=st.pop()
            for z in adj[y]:
                if z not in seen: seen.add(z); st.append(z)
        if len(seen)!=len(adj): return 'link not one cycle'
        deg[x]=len(adj)
    # connectivity
    nb=defaultdict(set)
    for a,b in E: nb[a].add(b); nb[b].add(a)
    s=next(iter(V)); seen={s}; st=[s]
    while st:
        y=st.pop()
        for z in nb[y]:
            if z not in seen: seen.add(z); st.append(z)
    if seen!=V: return 'disconnected'
    if len(V)-len(E)+len(F)!=2: return 'euler'
    # independent: orientability by consistent orientation of triangles (sphere must be orientable)
    orient={}; F0=F[0]; a,b,c=sorted(F0); orient[F0]=(a,b,c)
    edge2f=defaultdict(list)
    for f in F:
        for e in itertools.combinations(sorted(f),2): edge2f[e].append(f)
    st=[F0]
    def dedges(t): return [(t[0],t[1]),(t[1],t[2]),(t[2],t[0])]
    while st:
        f=st.pop(); t=orient[f]
        for (x,y) in dedges(t):
            g=[h for h in edge2f[tuple(sorted((x,y)))] if h!=f][0]
            z=next(iter(g-{x,y})); want=(y,x,z)
            if g in orient:
                if set(dedges(orient[g]))&{(x,y)}: return 'nonorientable'
            else: orient[g]=want; st.append(g)
    return deg
def spr(deg):
    c=Counter(deg.values()); return max(c[d]+c[d+1]+c[d+2] for d in range(3,max(c)+1)), c
def fmt(c): return ' '.join('%d^%d'%(d,k) for d,k in sorted(c.items()))
P6=['a0a1b0','a1a2b0','a2b0b1','a2a3b1','a3b1b2','a3b2b3','a3a4b3','a4a5b3','a5b3b4','a0a5b4','a0b4b5','a0b0b5']
P6=[[(s[k],int(s[k+1])) for k in (0,2,4)] for s in P6]
def band(lo,hi): return [frozenset((lo if c=='a' else hi)[i] for c,i in t) for t in P6]
expected={12:'5^12',14:'5^12 6^2',15:'5^12 6^3',16:'5^12 6^4',17:'5^12 6^5',18:'5^16 8^2',19:'5^14 6^4 8^1',
 20:'5^16 6^2 8^2',21:'5^18 8^3',22:'5^16 6^4 8^2',23:'5^18 6^2 8^3',24:'5^20 8^4',25:'5^21 8^3 9^1',26:'5^20 6^2 8^4',
 27:'5^22 8^5',28:'5^23 8^4 9^1',29:'5^22 6^2 8^5',31:'5^25 8^5 9^1',34:'5^27 8^6 9^1',37:'5^29 8^7 9^1'}
TMAX=int(sys.argv[1]) if len(sys.argv)>1 else 12
for fn in sorted(glob.glob(D+'*.json')):
    d=json.load(open(fn)); F=d['faces']; deg=tri_check(F)
    if isinstance(deg,str): print(fn,'FAIL',deg); continue
    n=len(deg); s,c=spr(deg)
    ok= min(c)>=5 and s==T(n)+(n in X) and fmt(c)==expected[n]
    print(fn.split('/')[-1],'n',n,fmt(c),'sp',s,'T',T(n),'OK' if ok else 'BAD')
    if 'rings' not in d: continue
    R=d['rings']; allv=[v for r in R for v in r]
    assert len(R)==3 and all(len(r)==6 for r in R) and len(set(allv))==18
    Fs=set(frozenset(f) for f in F)
    B=set(band(R[0],R[1]))|set(band(R[1],R[2]))
    print('   P6 bands (as printed) present:', B<=Fs, len(B))
    C=[f for f in Fs if f not in B]
    print('   cap faces meeting R1:', sum(1 for f in C if f&set(R[1])),
          ' cap faces meeting both R0 and R2:', sum(1 for f in C if f&set(R[0]) and f&set(R[2])),
          ' R1 degrees', [deg[v] for v in R[1]])
    nv=max(allv+[v for f in F for v in f])+1
    bad=0
    for t in range(TMAX+1):
        rings=[R[0],R[1],R[2]]+[list(range(nv+6*s,nv+6*s+6)) for s in range(t)]
        phi={R[2][i]:rings[2+t][i] for i in range(6)}
        Ft=[frozenset(phi.get(v,v) for v in f) for f in C]
        for k in range(t+2): Ft+=band(rings[k],rings[k+1])
        dt=tri_check(Ft)
        if isinstance(dt,str): print('   t',t,'FAIL',dt); bad+=1; continue
        st,ct=spr(dt); nt=len(dt)
        pred=c+Counter({5:4*t,8:2*t})
        if not(nt==n+6*t and ct==pred and min(ct)>=5 and st==T(nt)): print('   t',t,'BAD',nt,fmt(ct),st,T(nt)); bad+=1
    print('   family t=0..%d:'%TMAX,'all ok' if not bad else 'FAILURES %d'%bad)
