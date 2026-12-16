"""k=3 tube bases from caps.  For each band pattern P of ring length 8 with lambda multiset {5^6,9^2}
(bandpatterns.py, same-orientation only), place the tube P(R0,R1) u P(R1,R2) on R0=0..7, R1=8..15, R2=16..23 and
fill each of the two remaining discs (bounded by R0 and by R2) with a triangulated disc ("cap"): interior vertices of
degree in S, ring vertices getting total degree in BT.  The disc filler is a hole-filling search adapted from
../extension-k2/referee4/holefill.py.  For every pair of caps found, the base is checked with charcheck (findtube.py)
and its sp_3 is compared with T3(n) = ceil((3n+12)/4).
Usage: python3 capsearch.py KMAX S BT [maxpatterns]   e.g.  python3 capsearch.py 8 5,9 5,9
Prints one line per (pattern, capA size, capB size, base sequence) found, and writes the first base for each
order n to bases/base_n<n>.json (faces and rings)."""
import sys, os, json, itertools
from collections import Counter, defaultdict
KMAX=int(sys.argv[1]); S=sorted(map(int,sys.argv[2].split(','))); BT=sorted(map(int,sys.argv[3].split(',')))
MAXP=int(sys.argv[4]) if len(sys.argv)>4 else 10**9
sys.argv=['x','8','5,5,5,5,5,5,9,9','0']
exec(open('findtube.py').read().split('for line in sys.stdin')[0])
K3=3
def T3(n): return -(-(3*n+12)//4)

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

os.makedirs('bases',exist_ok=True)
seen=set()
for pi,(P,lam) in enumerate(pats[:MAXP]):
    R0,R1,R2=list(range(8)),list(range(8,16)),list(range(16,24))
    B=band(P,R0,R1)+band(P,R1,R2)
    adj0=defaultdict(set)
    for f in B:
        for x in f:
            for y in f:
                if x!=y: adj0[x].add(y)
    bdeg={v:len(adj0[v]) for v in R0+R2}
    cA=caps(R0,bdeg,adj0,24)
    cB=caps(R2,bdeg,adj0,1000)
    print('pattern',pi,'lambda',lam,'capsA',len(cA),'capsB',len(cB),flush=True)
    for (sa,ra),FA in cA.items():
        for (sb,rb),FB in cB.items():
            relab={v:v for v in range(24+sa)}
            relab.update({1000+i:24+sa+i for i in range(sb)})
            F=[tuple(f) for f in B]+[tuple(f) for f in FA]+[tuple(relab.get(v,v) for v in f) for f in FB]
            d=charcheck(F)
            if isinstance(d,str): continue
            n=len(d); c=Counter(d.values())
            sp=max(sum(c[a+j] for j in range(K3+1)) for a in c)
            seq=' '.join('%d^%d'%(x,y) for x,y in sorted(c.items()))
            tag='AT_BOUND' if sp==T3(n) else 'sp3=%d T3=%d'%(sp,T3(n))
            if (n,seq) in seen: continue
            seen.add((n,seq))
            print(' n',n,seq,tag,flush=True)
            fn='bases/base_n%d.json'%n
            if sp==T3(n) and not os.path.exists(fn):
                json.dump({'seq':seq,'faces':[list(f) for f in F],'rings':[R0,R1,R2],
                           'pattern':sorted([sorted(list(x)) for x in P]),'lambda':list(lam),
                           'found_by':'capsearch.py KMAX=%d S=%s BT=%s pattern index %d'%(KMAX,S,BT,pi)},open(fn,'w'))
