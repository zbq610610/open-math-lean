"""Referee 3: parse the printed data DIRECTLY from paper-k4/main.tex (no JSON), assemble G_d^D and check it.
Checks: icosahedron, discs S4,S5,S6, H14/H23/H24, appendix table (C, faces of H\\D, phi), Table tab:families,
Table tab:small arithmetic, coverage in the proof of Theorem 1."""
import re, sys, itertools
from collections import Counter, defaultdict
from math import ceil
TEX=open(sys.argv[1]).read()
bad=0
def fail(*a):
    global bad; bad+=1; print('FAIL',*a)

def T4(n): return -(-(4*n+12)//5)
E={0,1,3,7,8,9}
def eps(n): return 1 if n%10 in E else 0

# ---------- parse icosahedron
g=re.search(r'\\begin\{gather\*\}(.*?)\\end\{gather\*\}',TEX,re.S).group(1)
ICO=[tuple(map(int,t.split(','))) for t in re.findall(r'\\\{(\d+,\d+,\d+)\\\}',g)]
assert len(ICO)==20
# ---------- discs
al=re.search(r'\\begin\{align\*\}(.*?)\\end\{align\*\}',TEX,re.S).group(1)
DISCS={}
for line in al.split('\\\\'):
    m=re.search(r'S_(\d)&:(.*?)&\s*\\partial S_\d&=\((.*?)\)',line,re.S)
    faces=[tuple(map(int,t.split(','))) for t in re.findall(r'\\\{(\d+,\d+,\d+)\\\}',m.group(2))]
    DISCS[int(m.group(1))]=(faces,[int(v) for v in m.group(3).split(',')])
print('discs parsed',{k:(len(v[0]),v[1]) for k,v in DISCS.items()})
# ---------- H face lists
def parse_faces(s):
    out=[]
    s=s.replace('\\,',' ')
    for t in s.split(','):
        t=t.strip().rstrip('.').strip()
        if not t: continue
        vs=[int(x) for x in t.split()]
        assert len(vs)==3,(t,vs); out.append(tuple(vs))
    return out
H={}
for name in ('14','23','24'):
    m=re.search(r'\$H_\{'+name+r'\}\$ \(degrees.*?\):\s*\{\\small (.*?)\}',TEX,re.S)
    H[int(name)]=parse_faces(m.group(1))
# ---------- appendix table
tab=re.search(r'\\begin\{center\}\\small\\begin\{tabular\}\{clll\}(.*?)\\bottomrule',TEX,re.S).group(1)
ROWS={}
for m in re.finditer(r'\n(\d) & \$H_\{(\d+)\}\$, \$\(([\d,]+)\)\$ & \\begin\{tabular\}\[t\]\{@\{\}l@\{\}\}(.*?)\\end\{tabular\} & \$\(([\d,]+)\)\$',tab,re.S):
    r=int(m.group(1)); h=int(m.group(2)); C=[int(x) for x in m.group(3).split(',')]
    comp=parse_faces(m.group(4).replace('\\\\',','))
    phi=[int(x) for x in m.group(5).split(',')]
    ROWS[r]=(h,C,comp,phi)
print('appendix rows parsed:',sorted(ROWS))
assert len(ROWS)==9
# ---------- Table tab:families
fam=re.search(r'\\label\{tab:families\}',TEX)
ftab=re.search(r'n\\bmod10\$ & first order(.*?)\\bottomrule',TEX,re.S).group(1)
FAM={}
for m in re.finditer(r'\n(\d) & (\d+) & \$S_(\d)\$ & \$H_\{(\d+)\}\$ & \$(.*?)\$ & (\d)\\\\',ftab):
    seq=Counter()
    for t in m.group(5).replace('\\,',' ').split():
        mm=re.fullmatch(r'(\d+)(?:\^\{?(\d+)\}?)?',t); seq[int(mm.group(1))]+=int(mm.group(2) or 1)
    FAM[int(m.group(1))]=dict(first=int(m.group(2)),S=int(m.group(3)),H=int(m.group(4)),seq=dict(seq),exc=int(m.group(6)))
print('tab:families rows parsed:',sorted(FAM)); assert len(FAM)==9

# ---------- generic checks
def edges_of(F):
    c=Counter()
    for f in F:
        for a,b in itertools.combinations(f,2): c[frozenset((a,b))]+=1
    return c
def is_simple_sphere(F):
    """faces as vertex triples: no degenerate/repeated face, each vertex pair in 0 or 2 faces,
    every link a single cycle, connected, chi=2. Returns (ok,msg,degree dict)."""
    if any(len(set(f))<3 for f in F): return False,'degenerate',None
    if len(set(frozenset(f) for f in F))!=len(F): return False,'repeated face',None
    ec=edges_of(F)
    if any(v!=2 for v in ec.values()): return False,'edge not in 2 faces',None
    V=set(v for f in F for v in f)
    link=defaultdict(list)
    for f in F:
        for v in f:
            a,b=[u for u in f if u!=v]; link[v].append((a,b))
    deg={}
    for v in V:
        adj=defaultdict(list)
        for a,b in link[v]: adj[a].append(b); adj[b].append(a)
        if any(len(x)!=2 for x in adj.values()): return False,'link not 2-regular at %s'%v,None
        start=next(iter(adj)); prev=None; cur=start; n=0
        while True:
            nxt=adj[cur][0] if adj[cur][0]!=prev else adj[cur][1]
            prev,cur=cur,nxt; n+=1
            if cur==start: break
        if n!=len(adj): return False,'link not one cycle at %s'%v,None
        deg[v]=len(adj)
    # connected
    nb=defaultdict(set)
    for e in ec: a,b=tuple(e); nb[a].add(b); nb[b].add(a)
    seen={next(iter(V))}; st=list(seen)
    while st:
        x=st.pop()
        for y in nb[x]:
            if y not in seen: seen.add(y); st.append(y)
    if len(seen)!=len(V): return False,'disconnected',None
    if len(V)-len(ec)+len(F)!=2: return False,'chi',None
    return True,'ok',deg
def sp4(deg):
    c=Counter(deg.values()); return max(sum(c[d] for d in range(a,a+5)) for a in range(1,max(c)+1)), c
def boundary_cycle(F):
    """F a set of faces; return boundary edges and check they form one cycle; returns cyclic vertex list or None."""
    ec=edges_of(F); bd=[tuple(e) for e,k in ec.items() if k==1]
    if any(k>2 for k in ec.values()): return None
    nb=defaultdict(list)
    for a,b in bd: nb[a].append(b); nb[b].append(a)
    if any(len(x)!=2 for x in nb.values()): return None
    start=min(nb); cyc=[start]; prev=None; cur=start
    while True:
        nxt=nb[cur][0] if nb[cur][0]!=prev else nb[cur][1]
        if nxt==start: break
        cyc.append(nxt); prev,cur=cur,nxt
    return cyc if len(cyc)==len(nb) else None
def same_cycle(a,b):
    n=len(a)
    if len(b)!=n or set(a)!=set(b): return False
    for s in range(n):
        if all(a[(s+i)%n]==b[i] for i in range(n)) or all(a[(s-i)%n]==b[i] for i in range(n)): return True
    return False
def is_disc(F):
    cyc=boundary_cycle(F)
    if cyc is None: return False,None
    V=set(v for f in F for v in f); ec=edges_of(F)
    # chi of a disc is 1 and interior vertex links must be full cycles (checked via edge counts) ; also connected
    if len(V)-len(ec)+len(F)!=1: return False,cyc
    return True,cyc

ok,msg,degI=is_simple_sphere(ICO); print('icosahedron:',msg,Counter(degI.values()))
if not ok or set(degI.values())!={5}: fail('ico')
for k,(F,bd) in DISCS.items():
    okd,cyc=is_disc(F)
    if not okd or not same_cycle(cyc,bd): fail('disc S%d'%k,cyc,bd)
    if not all(f in ICO or tuple(sorted(f))in[tuple(sorted(g)) for g in ICO] for f in F): fail('S face not in I',k)
    interior=set(v for f in F for v in f)-set(bd)
    if interior: fail('S interior vertex',k)
    if set(bd)&{0,1,2,3,5,10}: fail('S meets branch vertices',k)
    print('S%d ok: disc, boundary'%k,bd,'no interior vertex, avoids {0,1,2,3,5,10}')
for h,F in H.items():
    ok,msg,deg=is_simple_sphere(F)
    print('H%d:'%h,msg,'n=',len(deg),'degrees',dict(sorted(Counter(deg.values()).items())))
    if not ok: fail('H',h)

# ---------- G_d from the printed permutations (own code)
def sig1(d): return {i:(i^1 if (i^1)<d else i) for i in range(d)}             # (0 1)(2 3)...
def sig2(d):
    p={i:i for i in range(d)}
    for i in range(1,d-1,2): p[i]=i+1; p[i+1]=i
    return p
def compose(p,q): return {i:q[p[i]] for i in p}   # p then q
def inv(p): return {v:k for k,v in p.items()}
def build_Gd(d):
    s1,s2=sig1(d),sig2(d); tau=compose(s1,s2)  # sigma1 followed by sigma2
    ident={i:i for i in range(d)}
    perm={}  # perm[(f,g)] for faces sharing edge
    special={frozenset((0,2)):s1,frozenset((0,3)):s2,frozenset((1,5)):s2,frozenset((1,10)):s1}
    F=[tuple(f) for f in ICO]
    corners={}  # union-find over (face index, sheet, vertex)
    parent={}
    def find(x):
        while parent.setdefault(x,x)!=x:
            parent[x]=parent[parent[x]]; x=parent[x]
        return x
    def union(a,b): parent[find(a)]=find(b)
    fi={frozenset(f):i for i,f in enumerate(F)}
    f012=fi[frozenset((0,1,2))]; f015=fi[frozenset((0,1,5))]
    for i,f in enumerate(F):
        for j,g in enumerate(F):
            if j<=i: continue
            e=set(f)&set(g)
            if len(e)!=2: continue
            e=frozenset(e)
            if e==frozenset((0,1)):
                p=tau if (i,j)==(f012,f015) else inv(tau)
                assert {i,j}=={f012,f015}
                if (i,j)!=(f012,f015): pass
            else: p=special.get(e,ident)
            for s in range(d):
                for v in e: union((i,s,v),(j,p[s],v))
    faces=[]
    for i,f in enumerate(F):
        for s in range(d):
            faces.append(tuple(find((i,s,v)) for v in f))
    # relabel
    lab={}; 
    def L(x):
        if x not in lab: lab[x]=len(lab)
        return lab[x]
    faces=[tuple(L(x) for x in f) for f in faces]
    # sheet-0 copy of icosahedron vertex y via face containing it
    copy0={}
    for i,f in enumerate(F):
        for v in f: copy0.setdefault(v,L(find((i,0,v))))
    # sheet-0 faces
    face0={frozenset(F[i]):faces[i*d+0] for i in range(len(F))}
    return faces,copy0,face0
for d in range(1,9):
    G,_,_=build_Gd(d); ok,msg,deg=is_simple_sphere(G); c=Counter(deg.values()) if ok else None
    exp={5:8*d+4}; 
    if d>1: exp[10]=2*d-2
    if not ok or dict(c)!=exp or sp4(deg)[0]!=T4(10*d+2): fail('G_d',d,msg,c)
print('G_d for d=1..8: simple spheres, degrees 5^{8d+4}10^{2d-2}, sp4=T4')

# ---------- families
def chordless(Dfaces,C):
    Cs=set(C); n=len(C)
    cedges={frozenset((C[i],C[(i+1)%n])) for i in range(n)}
    for e in edges_of(Dfaces):
        if e<=Cs and e not in cedges: return False
    return True
first_orders={}
for r in sorted(ROWS,key=lambda x:(x-3)%10):
    h,C,comp,phi=ROWS[r]
    HF=H[h]; HFs={frozenset(f) for f in HF}
    if any(frozenset(f) not in HFs for f in comp): fail('comp face not in H',r)
    compS={frozenset(f) for f in comp}
    D=[f for f in HF if frozenset(f) not in compS]
    okD,cD=is_disc(D); okc,cc=is_disc(comp)
    if not okD or not same_cycle(cD,C): fail('D not disc bounded by C',r,cD)
    if not okc or not same_cycle(cc,C): fail('H\\D not disc bounded by C',r,cc)
    if not chordless(D,C): fail('D not chordless',r)
    Sk=len(C); Sfaces,bdS=DISCS[Sk]
    if FAM[r]['S']!=Sk: fail('S mismatch',r)
    if FAM[r]['H']!=h: fail('H mismatch',r)
    # phi maps consecutive to consecutive
    n=len(C); fmap=dict(zip(C,phi))
    if sorted(phi)!=sorted(bdS): fail('phi not bijection onto dS',r)
    bdedges={frozenset((bdS[i],bdS[(i+1)%n])) for i in range(n)}
    if any(frozenset((fmap[C[i]],fmap[C[(i+1)%n]])) not in bdedges for i in range(n)): fail('phi not consecutive',r)
    # orientation: does phi preserve the cyclic order of C as listed vs dS as listed?
    pos=[bdS.index(fmap[c]) for c in C]; orient='preserving' if (pos[1]-pos[0])%n==1 else 'reversing'
    for d in (1,2,3,4,5):
        G,copy0,face0=build_Gd(d)
        Sset={frozenset(f) for f in Sfaces}
        keep=[f for f in G if f not in {tuple(face0[s]) for s in Sset}]
        assert len(keep)==len(G)-len(Sfaces)
        base=1+max(max(f) for f in G)
        Dv=set(v for f in D for v in f)
        m={}
        for v in Dv:
            m[v]=copy0[fmap[v]] if v in fmap else base+v
        new=keep+[tuple(m[v] for v in f) for f in D]
        ok,msg,deg=is_simple_sphere(new)
        if not ok: fail('G_d^D',r,d,msg); continue
        nn=len(deg); s,c=sp4(deg); c5=Counter(deg.values())
        w59=sum(c5[k] for k in range(5,10))
        if min(deg.values())<5: fail('mindeg',r,d)
        if w59!=s: fail('sp not attained by [5,9]',r,d)
        if s-T4(nn)!=eps(nn): fail('sp-T4 != eps',r,d,nn,s)
        if d==1:
            first_orders[r]=nn
            if nn!=FAM[r]['first']: fail('first order',r,nn)
            if dict(c5)!=FAM[r]['seq']: fail('degree seq',r,dict(c5),FAM[r]['seq'])
            if s-T4(nn)!=FAM[r]['exc']: fail('table exc',r)
            d1=c5
        else:
            exp=d1+Counter({5:8*(d-1),10:2*(d-1)})
            if c5!=exp: fail('degree growth',r,d)
    print('r=%d H%d |C|=%d |H\\D|=%d |D|=%d phi %s; G_1^D n=%d %s sp4-T4=%d  (d=1..5 ok)'%(
        r,h,len(C),len(comp),len(D),orient,first_orders.get(r,-1),dict(sorted(FAM[r]['seq'].items())),FAM[r]['exc']))

# ---------- tab:small arithmetic
small={14:{5:12,6:2},15:{5:12,6:3},23:{5:19,6:2,9:1,10:1},24:{5:20,6:2,10:2}}
for n in (17,19,20,21): small[n]={5:12,6:n-12}
for n,seq in small.items():
    if sum(seq.values())!=n or sum(d*c for d,c in seq.items())!=6*n-12: fail('small handshake',n)
    s=max(sum(seq.get(d,0) for d in range(a,a+5)) for a in range(1,20))
    if s-T4(n)!=eps(n): fail('small',n)
print('tab:small rows consistent (handshake, sp4-T4=eps)')
# ---------- coverage
covered=set()
for n in range(12,2000):
    if n%10==2: covered.add(n)
    elif n%10 in first_orders and n>=first_orders[n%10]: covered.add(n)
gaps=[n for n in range(12,2000) if n!=13 and n not in covered]
print('orders >=12, !=13, not covered by G_d or families:',gaps)
if gaps!=[15,17,19,20,21]: fail('coverage',gaps)
# check witness H graphs in tab:small
for h in (14,23,24):
    ok,msg,deg=is_simple_sphere(H[h]); 
    if dict(Counter(deg.values()))!=small[h]: fail('H in tab:small',h)
print('bad',bad)
