"""Check the k=4 infinite families for d = 1..DMAX (default 12):
 - n = 10d+2: the chain cover G_d of the icosahedron (icocover.py) is a triangulation with degrees 5,10 and sp_4 = T4;
 - each data/family4_mod<r>.json: G_d with the sheet-0 copy of the disc S replaced by the disc B (recipe stored in the
   file) is a triangulation with minimum degree 5 and sp_4 = T4 + [r in {0,1,3,7,8,9}], for d = 1..DMAX.
The triangulation test here is written separately from charcheck: every edge in exactly two faces, no repeated faces,
every vertex link a single cycle, connected, V - E + F = 2.  Also checks that S avoids the vertices 0,1,2,3,5,10."""
import sys, json, glob, os
from collections import Counter, defaultdict
sys.argv=[sys.argv[0]]+['3']+sys.argv[1:]
src=open('coverglue.py').read().split('# discs S of the icosahedron')[0]
exec(src.replace("MMAX=int(sys.argv[1]); WF=sys.argv[2:]","MMAX=3; WF=[]"))
exec('def build'+open('coverglue.py').read().split('def build')[1].split('def faces_deg')[0])
DMAX=int(os.environ.get('DMAX','12'))
def is_sphere(F):
    if len(set(frozenset(f) for f in F))!=len(F) or any(len(set(f))<3 for f in F): return None
    E=Counter(); L=defaultdict(list); V=set()
    for f in F:
        V|=set(f)
        for i in range(3):
            a,b=f[i],f[(i+1)%3]; E[frozenset((a,b))]+=1
        for i in range(3): L[f[i]].append((f[(i+1)%3],f[(i+2)%3]))
    if any(c!=2 for c in E.values()) or len(V)-len(E)+len(F)!=2: return None
    nbr=defaultdict(set)
    for e in E:
        a,b=tuple(e); nbr[a].add(b); nbr[b].add(a)
    st=[next(iter(V))]; seen={st[0]}
    while st:
        x=st.pop()
        for y in nbr[x]:
            if y not in seen: seen.add(y); st.append(y)
    if seen!=V: return None
    deg={}
    for x,es in L.items():
        g=defaultdict(list)
        for a,b in es: g[a].append(b); g[b].append(a)
        if any(len(v)!=2 for v in g.values()): return None
        s=es[0][0]; prev=None; cur=s; k=0
        while True:
            nx=g[cur][0] if g[cur][0]!=prev else g[cur][1]; prev,cur=cur,nx; k+=1
            if cur==s: break
        if k!=len(g): return None
        deg[x]=len(g)
    return deg
bad=0
for d in range(1,DMAX+1):
    deg=is_sphere(cover(voltages(d) if d>=3 else voltages(d),d)) if d>1 else is_sphere(IF)
    c=Counter(deg.values()); n=len(deg); ok=set(c)<={5,10} and sp4(c)==T4(n) and n==10*d+2
    bad+=not ok; print('cover d',d,'n',n,dict(c),'ok' if ok else 'BAD')
for f in sorted(glob.glob('data/family4_mod*.json')):
    J=json.load(open(f)); R=J['recipe']; r=int(f.split('mod')[1].split('.')[0]); ex=1 if r in (0,1,3,7,8,9) else 0
    S=[tuple(x) for x in R['S']]; vs=set(v for t in S for v in t)
    strict=not (vs & {0,1,2,3,5,10})
    for d in range(1,DMAX+1):
        deg=is_sphere(build(d,S,R['cyc'],[tuple(x) for x in R['B']],R['Bcyc'],R['map']))
        if deg is None: bad+=1; print(f,'d',d,'NOT A TRIANGULATION'); continue
        c=Counter(deg.values()); n=len(deg)
        ok=min(c)>=5 and sp4(c)==T4(n)+ex and n%10==r and strict
        bad+=not ok
        if d in (1,2,3,DMAX) or not ok: print(f,'d',d,'n',n,' '.join('%d^%d'%x for x in sorted(c.items())),'sp4',sp4(c),'T4',T4(n),'ok' if ok else 'BAD')
print('bad',bad); sys.exit(1 if bad else 0)
