"""Infinite families from the icosahedral covers G_d (icocover.py, chain monodromy, d >= 3).
Remove from G_d the sheet-0 copy of a disc S of the icosahedron (S avoids the voltage edges and the branch vertices
2,10, so its copy in sheet 0 is the same for every d >= 3) and glue in a disc B cut from a witness W along a cycle of
the same length.  The degree sequence and sp_4 of the result do not depend on d except through the
5^8 10^2 added per sheet, so sp_4 - T4 is the same for all d.  Prints hits with sp_4 = T4 + EXTRA where the
residue of n mod 10 is in TARGETS, then re-checks d = 3..DCHK with charcheck.
Usage: python3 coverglue.py MMAX W.json [W2.json ...]  (env TARGETS=4,5,6 EXTRA=0 DCHK=7)"""
import sys, os, json, itertools
from collections import Counter, defaultdict
exec(open('icocover.py').read().split("if __name__=='__main__':")[0])
MMAX=int(sys.argv[1]); WF=sys.argv[2:]
TARGETS=set(map(int,os.environ.get('TARGETS','4,5,6').split(','))); EXTRA=int(os.environ.get('EXTRA','0'))
DCHK=int(os.environ.get('DCHK','7'))
U1,U2,A,B,C,E=0,1,2,3,5,10
def voltages(d):
    s1,s2=chainperms(d); t=perm_mul(s2,s1); volt={}
    def put(x,y,p):
        if x<y: volt[(x,y)]=p
        else: volt[(y,x)]=inv(p)
    put(U1,A,s1); put(U1,B,s2); put(U1,U2,t); put(U2,C,s2); put(U2,E,s1)
    return volt
VE=set(voltages(3).keys())
def T4(n): return -(-(4*n+12)//5)
def sp4(c): return max(sum(c.get(x+j,0) for j in range(5)) for x in range(3,max(c)+1))
def cycles(adj,m):
    """simple cycles of length m, each once (start = min vertex, direction fixed)"""
    out=[]
    for s in adj:
        def rec(path,used):
            v=path[-1]
            if len(path)==m:
                if s in adj[v] and path[1]<path[-1]: out.append(tuple(path))
                return
            for w in adj[v]:
                if w>s and w not in used:
                    used.add(w); path.append(w); rec(path,used); path.pop(); used.discard(w)
        rec([s],{s})
    return out
def sides(F,cyc):
    """the two face sets cut off by the cycle (or None if the cycle does not separate into two discs)"""
    ce=set(frozenset((cyc[i],cyc[(i+1)%len(cyc)])) for i in range(len(cyc)))
    byedge=defaultdict(list)
    for k,f in enumerate(F):
        for i in range(3):
            byedge[frozenset((f[i],f[(i+1)%3]))].append(k)
    comp=[-1]*len(F); nc=0
    for s in range(len(F)):
        if comp[s]>=0: continue
        st=[s]; comp[s]=nc
        while st:
            k=st.pop(); f=F[k]
            for i in range(3):
                e=frozenset((f[i],f[(i+1)%3]))
                if e in ce: continue
                for j in byedge[e]:
                    if comp[j]<0: comp[j]=nc; st.append(j)
        nc+=1
    if nc!=2: return None
    return [[F[k] for k in range(len(F)) if comp[k]==c] for c in (0,1)]
def adjof(F):
    adj=defaultdict(set)
    for f in F:
        for i in range(3): adj[f[i]].add(f[(i+1)%3]); adj[f[i]].add(f[(i-1)%3])
    return adj
# discs S of the icosahedron
Iadj=adjof(IF); Sdiscs=[]
for m in range(3,MMAX+1):
    for cyc in cycles(Iadj,m):
        sd=sides(IF,list(cyc))
        if not sd: continue
        for S in sd:
            vs=set(v for f in S for v in f)
            if vs & {A,E}: continue
            if os.environ.get('STRICT') and vs & {U1,U2,A,B,C,E}: continue
            if any((min(f[i],f[(i+1)%3]),max(f[i],f[(i+1)%3])) in VE for f in S for i in range(3)
                   if not (f[i] in cyc and f[(i+1)%3] in cyc and abs(cyc.index(f[i])-cyc.index(f[(i+1)%3])) in (1,m-1))): continue
            Sdiscs.append((cyc,S))
print('discs S:',len(Sdiscs),flush=True)
def build(d,S,cyc,Bfaces,Bcyc,mapC):
    """G_d minus sheet-0 copy of S, plus B glued with Bcyc[j] -> cyc[mapC[j]]"""
    F=cover(voltages(d),d)
    Sidx=set(IF.index(f) for f in S)
    keep=[F[k*d+i] for k in range(len(IF)) for i in range(d) if not (k in Sidx and i==0)]
    # cover label of cycle vertices in sheet 0: corner of a face of S
    lab={}
    for k in Sidx:
        for pos,v in enumerate(IF[k]): lab[v]=F[k*d][pos]
    nv=max(max(f) for f in F)+1
    phi={}
    for j,y in enumerate(Bcyc): phi[y]=lab[cyc[mapC[j]]]
    for f in Bfaces:
        for y in f:
            if y not in phi: phi[y]=nv; nv+=1
    G=keep+[tuple(phi[y] for y in f) for f in Bfaces]
    lab2={}
    return [tuple(lab2.setdefault(x,len(lab2)) for x in f) for f in G]
def faces_deg(F):
    c=Counter()
    for f in F: c.update(f)
    return c
hits=0; done_cls=set()
for wf in WF:
    W=[tuple(f) for f in json.load(open(wf))['faces']]; Wadj=adjof(W)
    for (cyc,S) in Sdiscs:
        m=len(cyc)
        # A = G_3 minus sheet-0 copy of S: degrees of non-seam vertices are fixed; seam degrees = facesA(x)+facesB(y)
        G3=cover(voltages(3),3); Sidx=set(IF.index(f) for f in S)
        keep=[G3[k*3+i] for k in range(len(IF)) for i in range(3) if not (k in Sidx and i==0)]
        lab={}
        for k in Sidx:
            for pos,v in enumerate(IF[k]): lab[v]=G3[k*3][pos]
        seam=[lab[v] for v in cyc]
        dA=faces_deg(keep); nA=len(dA)
        baseA=Counter(dA[x] for x in dA if x not in set(seam))
        for Wc in cycles(Wadj,m):
            sd=sides(W,list(Wc))
            if not sd: continue
            for Bf in sd:
                dB=faces_deg(Bf); intB=[y for y in dB if y not in set(Wc)]
                n=nA+len(intB)
                if n%10 not in TARGETS: continue
                cnt0=baseA+Counter(dB[y] for y in intB)
                for sgn in (1,-1):
                    for o in range(m):
                        mapC=[(o+sgn*j)%m for j in range(m)]
                        cnt=cnt0.copy()
                        for j,y in enumerate(Wc): cnt[dA[seam[mapC[j]]]+dB[y]]+=1
                        if min(cnt)<5: continue
                        if sp4(cnt)!=T4(n)+EXTRA: continue
                        G=build(3,S,cyc,Bf,list(Wc),mapC)
                        r=charcheck(G)
                        if isinstance(r,str): continue
                        okall=True
                        for d in range(4,DCHK+1):
                            Gd=build(d,S,cyc,Bf,list(Wc),mapC); rd=charcheck(Gd)
                            if isinstance(rd,str): okall=False; break
                            cd=Counter(rd.values())
                            if min(cd)<5 or sp4(cd)!=T4(len(rd))+EXTRA: okall=False; break
                        hits+=1
                        if os.environ.get('FIRST') and okall and n%10 in done_cls: continue
                        if okall: done_cls.add(n%10)
                        print('HIT n',n,'mod10',n%10,' '.join('%d^%d'%x for x in sorted(cnt.items())),'S',cyc,len(S),'W',wf,'Wcyc',Wc,'map',mapC,'d3..%d'%DCHK,'ok' if okall else 'FAIL',flush=True)
                        if okall and os.environ.get('OUT'):
                            json.dump({'seq':' '.join('%d^%d'%x for x in sorted(cnt.items())),'faces':[list(f) for f in G],
                                       'found_by':'coverglue.py: G_3 minus sheet-0 copy of disc %s, plus disc of %s cut along %s, map %s'%(list(cyc),wf,list(Wc),mapC),
                                       'recipe':{'S':[list(f) for f in S],'cyc':list(cyc),'B':[list(f) for f in Bf],'Bcyc':list(Wc),'map':mapC}},
                                      open('%s/cg_n%d_mod%d.json'%(os.environ['OUT'],n,n%10),'w'))
print('hits',hits)
