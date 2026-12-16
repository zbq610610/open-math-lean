"""k=5 tube bases from caps.  For each pair (P1,P2) of band patterns of ring length 6 whose rings have degrees
{5^5,11} (tubecycles.py), place R0 -P1- R1 -P2- R2 on R0=0..5, R1=6..11, R2=12..17 and fill the two discs bounded
by R0 and R2 with caps (interior degrees in S, boundary totals in BT; hole-filling code from
../extension-k3/capsearch.py).  Every base found is checked with charcheck and its sp_5 compared with
T5(n)=ceil((5n+12)/6).  Inserting one period (P2,P1) at R1 adds 12 vertices 5^10 11^2, so sp5-T5 is constant
along the family.  Usage: python3 capsearch5.py KMAX S BT [maxpairs]"""
import sys, os, json, itertools
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bandpatterns import patterns
KMAX=int(sys.argv[1]); S=sorted(map(int,sys.argv[2].split(','))); BT=sorted(map(int,sys.argv[3].split(',')))
MAXP=int(sys.argv[4]) if len(sys.argv)>4 else 10**9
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

def caps(ring, bdeg, adj0, first_label):
    """all caps (up to size KMAX, one per (size, interior-degree multiset, boundary targets)) of the disc bounded by
    ring; bdeg[v] = degree of v from the tube; adj0 = existing adjacency."""
    found={}
    m=len(ring)
    opts=[[t-bdeg[v] for t in BT if t-bdeg[v]>=0] for v in ring]
    for rs in itertools.product(*opts):
        hole=[[v,r] for v,r in zip(ring,rs)]
        adj=defaultdict(set,{k:set(s) for k,s in adj0.items()})
        faces=[]; st={'nv':first_label}
        out=[]
        def rec(holes):
            if len(out)>=1: return
            if not holes:
                out.append((list(faces), st['nv']-first_label)); return
            best=None
            for hi,H in enumerate(holes):
                for i,(v,r) in enumerate(H):
                    if best is None or r<best[0]: best=(r,hi,i)
            _,hi,i=best; H=holes[hi]; others=holes[:hi]+holes[hi+1:]; L=len(H)
            a,ra=H[i]; b,rb=H[(i+1)%L]
            if ra>=1 and rb>=1 and st['nv']-first_label<KMAX:
                for d in S:
                    c=st['nv']; st['nv']+=1
                    faces.append((a,b,c)); adj[a].add(c); adj[c].add(a); adj[b].add(c); adj[c].add(b)
                    NH=[list(x) for x in H]; NH[i][1]=ra-1; NH[(i+1)%L][1]=rb-1; NH.insert(i+1,[c,d-2])
                    rec(others+[NH])
                    adj[a].discard(c); adj[b].discard(c); del adj[c]; faces.pop(); st['nv']-=1
                    if out: return
            for k in range(2,L):
                j=(i+k)%L; c,rc=H[j]
                ac_hole=(k==L-1); bc_hole=(k==2)
                na=0 if ac_hole else 1; nb=0 if bc_hole else 1
                if ra<na or rb<nb: continue
                if not ac_hole and c in adj[a]: continue
                if not bc_hole and c in adj[b]: continue
                rcl=rc-na-nb
                if rcl<0: continue
                H1=[list(H[(i+1+s)%L]) for s in range(k)]; H2=[list(H[(j+s)%L]) for s in range(L-k+1)]
                H1[0][1]=rb-nb; H2[-1][1]=ra-na
                ne=[]
                if not ac_hole: ne.append((a,c))
                if not bc_hole: ne.append((b,c))
                for x,y in ne: adj[x].add(y); adj[y].add(x)
                faces.append((a,b,c))
                for s1 in range(rcl+1):
                    H1c=[list(x) for x in H1]; H2c=[list(x) for x in H2]; H1c[-1][1]=s1; H2c[0][1]=rcl-s1
                    ok=True; nh=list(others)
                    for Hc in (H1c,H2c):
                        if len(Hc)==2:
                            if Hc[0][1] or Hc[1][1]: ok=False
                        else: nh.append(Hc)
                    if ok: rec(nh)
                    if out: break
                faces.pop()
                for x,y in ne: adj[x].discard(y); adj[y].discard(x)
                if out: return
        rec([hole])
        if out:
            F,sz=out[0]
            key=(sz,rs)
            found.setdefault(key,F)
    return found


def T5(n): return -(-(5*n+12)//6)
m=6
P6=patterns(m)
def ud(key):
    pairs=set()
    for tr in key:
        for p in tr:
            for q in tr:
                if p[0]=='a' and q[0]=='b': pairs.add((p[1],q[1]))
    return (tuple(sum(1 for (i,j) in pairs if i==v) for v in range(m)), tuple(sum(1 for (i,j) in pairs if j==v) for v in range(m)))
UD={k:ud(k) for k in P6}
tgt=Counter({5:5,11:1})
pairs=[]
keys=list(P6)
byu=defaultdict(list)
for k in keys: byu[UD[k][0]].append(k)
for k1 in keys:
    u1,d1=UD[k1]
    for choice in itertools.product(*[(3-a,9-a) for a in d1]):
        if min(choice)<0 or Counter(2+a+b for a,b in zip(d1,choice))!=tgt: continue
        for k2 in byu.get(tuple(choice),[]):
            u2,d2=UD[k2]
            if Counter(2+a+b for a,b in zip(d2,u1))==tgt: pairs.append((k1,k2))
print('pairs',len(pairs),flush=True)
os.makedirs('bases',exist_ok=True)
seen=set(); best={}
for pi,(K1,K2) in enumerate(pairs[:MAXP]):
    R0,R1,R2=list(range(6)),list(range(6,12)),list(range(12,18))
    B=band(K1,R0,R1)+band(K2,R1,R2)
    adj0=defaultdict(set)
    for f in B:
        for x in f:
            for y in f:
                if x!=y: adj0[x].add(y)
    bdeg={v:len(adj0[v]) for v in R0+R2}
    cA=caps(R0,bdeg,adj0,18)
    cB=caps(R2,bdeg,adj0,1000)
    print('pair',pi,'capsA',len(cA),'capsB',len(cB),flush=True)
    for (sa,ra),FA in cA.items():
        for (sb,rb),FB in cB.items():
            relab={v:v for v in range(18+sa)}
            relab.update({1000+i:18+sa+i for i in range(sb)})
            F=[tuple(f) for f in B]+[tuple(f) for f in FA]+[tuple(relab.get(v,v) for v in f) for f in FB]
            d=charcheck(F)
            if isinstance(d,str): continue
            n=len(d); c=Counter(d.values())
            if min(c)<5: continue
            sp=max(sum(c[a+j] for j in range(6)) for a in c)
            seq=' '.join('%d^%d'%(x,y) for x,y in sorted(c.items()))
            e=sp-T5(n)
            if (n,seq) in seen: continue
            seen.add((n,seq))
            print(' n',n,'n%12',n%12,seq,'excess',e,flush=True)
            fn='bases/base5_n%d.json'%n
            if (n not in best or e<best[n]):
                best[n]=e
                json.dump({'seq':seq,'excess':e,'faces':[list(f) for f in F],'rings':[R0,R1,R2],
                           'P1':sorted([sorted(list(x)) for x in K1]),'P2':sorted([sorted(list(x)) for x in K2]),
                           'found_by':'capsearch5.py KMAX=%d S=%s BT=%s pair %d'%(KMAX,S,BT,pi)},open(fn,'w'))
print('best excess by n:',sorted(best.items()))
