"""k=5 bases from caps cut out of known triangulations.
A cap is one side of a chordless separating 6-cycle C of a witness triangulation (the disc bounded by C).
Pattern graph (ring length 6): band patterns K -> K' when the ring between them gets degrees {5^5,11}.
A base is  capA - band K1 - ring - band K2 - ... - band Kt - capB  with every Ki on a cycle of the pattern graph.
Inserting a closed walk of the pattern graph at K1 adds 6L vertices 5^(5L) 11^L and raises sp5 and T5 by 5L,
so a base with sp5 = T5 gives an infinite family (n + 12j for all j >= 0, gcd of cycle lengths is 2).
Writes every base with sp5 = T5 found to bases/capbase5_n<n>.json (first one per n).
Usage: python3 capbuild.py TMAX witness.json [...]"""
import sys, os, json, pickle, itertools
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_pk=os.path.join(os.path.dirname(os.path.abspath(__file__)),'pg6.pkl')
if not os.path.exists(_pk):
    import subprocess; subprocess.run([sys.executable,'patterngraph5.py'],cwd=os.path.dirname(os.path.abspath(__file__)),check=True)
P6,UD,E,oncyc=pickle.load(open(_pk,'rb'))
TMAX=int(sys.argv[1])
PURE=bool(os.environ.get('PURE'))
TARGET=set(map(int,os.environ['TARGET'].split(','))) if os.environ.get('TARGET') else None
ON=set(oncyc)
def c5(d): return d-5 if d<=10 else d-11
def T5(n): return -(-(5*n+12)//6)
def caps_of(F):
    G=defaultdict(set)
    for a,b,c in F: G[a]|={b,c}; G[b]|={a,c}; G[c]|={a,b}
    V=sorted(G); seen=set(); out=[]
    def dfs(s,p):
        if len(p)==6:
            if s in G[p[-1]]: yield list(p)
            return
        for w in G[p[-1]]:
            if w>s and w not in p: yield from dfs(s,p+[w])
    for s in V:
        for c in dfs(s,[s]):
            k=frozenset(c)
            if k in seen: continue
            seen.add(k)
            if any(c[j] in G[c[i]] for i in range(6) for j in range(i+2,6) if not (i==0 and j==5)): continue
            rest=set(V)-k; comps=[]
            while rest:
                s0=rest.pop(); comp={s0}; st=[s0]
                while st:
                    x=st.pop()
                    for y in G[x]:
                        if y in rest: rest.discard(y); comp.add(y); st.append(y)
                comps.append(comp)
            if len(comps)!=2: continue
            for S in comps:
                faces=[f for f in F if set(f)<=S|k and set(f)&S]
                x=tuple(len(G[v]&S) for v in c)
                ideg={v:len(G[v]) for v in S}
                out.append((c,S,faces,x,ideg))
    return out
def orients(c):
    for r in range(6):
        cc=c[r:]+c[:r]; yield cc; yield [cc[0]]+cc[1:][::-1]
def band(K,lo,hi): return [tuple((lo if t=='a' else hi)[i] for t,i in tr) for tr in K]
def charcheck(F):
    F=[frozenset(f) for f in F]
    if any(len(f)!=3 for f in F) or len(set(F))!=len(F): return None
    Ecount=Counter(); V=set()
    for f in F:
        a,b,c=sorted(f,key=str); V|=f; Ecount[(a,b)]+=1; Ecount[(a,c)]+=1; Ecount[(b,c)]+=1
    if any(v!=2 for v in Ecount.values()): return None
    if len(V)-len(Ecount)+len(F)!=2: return None
    # links must be single cycles
    L=defaultdict(list)
    for f in F:
        for v in f: L[v].append(tuple(f-{v}))
    for v,es in L.items():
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
    for (a,b) in Ecount: deg[a]+=1; deg[b]+=1
    return deg
caps=[]
for f in sys.argv[2:]:
    if os.path.getsize(f)==0: continue
    w=json.load(open(f)); cs=caps_of(w['faces'])
    for cp in cs: caps.append((f,)+cp)
print('caps',len(caps),flush=True)
# compatibility tables: bottom (cap ring = 'a' side of K, uses u_K) and top (cap ring = 'b' side, uses d_K)
bot=defaultdict(list); top=defaultdict(list); seenb=defaultdict(set); seent=defaultdict(set)
byU=defaultdict(list); byD=defaultdict(list)
def _rings():
    vals=[(5,0),(11,0)] if PURE else [(d,c5(d)) for d in range(5,17)]
    out=[]
    def rec(i,acc,c):
        if i==6: out.append(tuple(acc)); return
        for d,cd in vals:
            if c+cd<=5: rec(i+1,acc+[d],c+cd)
    rec(0,[],0); return out
RINGS=_rings()
for K in ON: byU[UD[K][0]].append(K); byD[UD[K][1]].append(K)
for ci,(f,c,S,faces,x,ideg) in enumerate(caps):
    if PURE and not set(ideg.values())<={5,11}: continue
    dsum=tuple(sorted(Counter(ideg.values()).items()))
    xs={tuple(o):tuple(x[c.index(v)] for v in o) for o in orients(c)}
    for o,xo in xs.items():
        for ring in RINGS:
            uvec=tuple(r-2-a for r,a in zip(ring,xo))
            if min(uvec)<0: continue
            for K in byU.get(uvec,()):
                key=(ring,len(S),dsum)
                if key not in seenb[K]: seenb[K].add(key); bot[K].append((ci,o,ring))
            for K in byD.get(uvec,()):
                key=(ring,len(S),dsum)
                if key not in seent[K]: seent[K].add(key); top[K].append((ci,o,ring))
print('bottom-compatible',sum(map(len,bot.values())),'top-compatible',sum(map(len,top.values())),flush=True)
os.makedirs('bases',exist_ok=True)
found={}
def walks(t):
    if t==1:
        for K in ON: yield (K,)
        return
    for w in walks(t-1):
        for K2 in E.get(w[-1],()):
            if K2 in ON: yield w+(K2,)
for t in range(1,TMAX+1):
    for W in walks(t):
        if not bot.get(W[0]) or not top.get(W[-1]): continue
        inner=6*(t-1)  # rings strictly between bands: t-1 rings, each 5^5 11
        for (ca,oa,ra) in bot[W[0]]:
            A=caps[ca]
            for (cb,ob,rb) in top[W[-1]]:
                B=caps[cb]
                n=len(A[2])+len(B[2])+12+inner
                if TARGET is not None and n%12 not in TARGET: continue
                cnt=Counter(A[5].values())+Counter(B[5].values())+Counter(ra)+Counter(rb)
                cnt[5]+=5*(t-1); cnt[11]+=(t-1)
                sp=max(sum(cnt[a+j] for j in range(6)) for a in range(5,40))
                e=sp-T5(n)
                if e!=0 or n in found: continue
                # build and verify
                rings=[list(range(1000+6*i,1006+6*i)) for i in range(t+1)]
                F=[]
                for i,K in enumerate(W): F+=band(P6[K],rings[i],rings[i+1])
                mapA={v:rings[0][i] for i,v in enumerate(oa)}
                F+=[tuple(mapA.get(v,('A',v)) for v in fc) for fc in A[3]]
                mapB={v:rings[t][i] for i,v in enumerate(ob)}
                F+=[tuple(mapB.get(v,('B',v)) for v in fc) for fc in B[3]]
                deg=charcheck(F)
                if deg is None or len(deg)!=n or min(deg.values())<5: continue
                cc=Counter(deg.values()); sp2=max(sum(cc[a+j] for j in range(6)) for a in range(5,40))
                if sp2!=T5(n): continue
                lab={v:i for i,v in enumerate(sorted(deg,key=str))}
                FF=[[lab[v] for v in fc] for fc in F]
                seq=' '.join('%d^%d'%kv for kv in sorted(cc.items()))
                found[n]=seq
                json.dump({'seq':seq,'n':n,'faces':FF,'walk':[sorted([sorted(map(list,tr)) for tr in P6[K]]) for K in W],
                           'rings':[[lab[v] for v in r] for r in rings],'capA':A[0],'capB':B[0]},open('bases/capbase5_n%d.json'%n,'w'))
                print('BASE n',n,'n%12',n%12,seq,'t',t,'caps from',A[0],B[0],flush=True)
print('found n:',sorted(found))
