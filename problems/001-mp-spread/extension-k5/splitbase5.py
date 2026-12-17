"""Upper bound T5+1 for the exceptional residue n = 6 (mod 12) and for n = 42.  Take a base (capbuild.py output)
of order n0, split one vertex v away from the first tube band (v and the two neighbours that gain a degree are not
on the rings R0, R1), and keep the result if it is a triangulation with minimum degree >= 5 and
sp_5 <= T5(n0+1)+1.  The kept graph keeps the base's rings and walk, so verifybase5.py-style insertion applies.
Usage: python3 splitbase5.py OUT.json bases/capbase5_n53.json"""
import sys, os, json
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capbuild_lib as L
def sp5(deg):
    c=Counter(deg.values()); return max(sum(c[a+t] for t in range(6)) for a in range(5,60))
def link(F,v):
    es=[tuple(x for x in f if x!=v) for f in F if v in f]
    g={}
    for a,b in es: g.setdefault(a,[]).append(b); g.setdefault(b,[]).append(a)
    cyc=[es[0][0]]; prev=None
    while True:
        cur=cyc[-1]; nx=g[cur][0] if g[cur][0]!=prev else g[cur][1]
        if nx==cyc[0]: break
        prev=cur; cyc.append(nx)
    return cyc
out=sys.argv[1]; w=json.load(open(sys.argv[2])); F=[tuple(f) for f in w['faces']]
R0,R1=w['rings'][0],w['rings'][1]; ban=set(R0)|set(R1)
n0=max(max(f) for f in F)+1; nv=n0; target=L.T5(n0+1)+1
best=None
for v in range(n0):
    if v in ban: continue
    cyc=link(F,v); d=len(cyc)
    for i in range(d):
        for j in range(i+2,d if i else d-1):   # ui, uj non-adjacent in the link
            ui,uj=cyc[i],cyc[j]
            if ui in ban or uj in ban: continue
            keepv=set(cyc[i:j+1])
            G=[]
            for f in F:
                if v in f:
                    a,b=[x for x in f if x!=v]
                    if a in keepv and b in keepv and not ({a,b}=={ui,uj}): G.append(f)
                    else: G.append(tuple(nv if x==v else x for x in f))
                else: G.append(f)
            G+= [(v,ui,nv),(v,uj,nv)]
            deg=L.charcheck(G)
            if deg is None or min(deg.values())<5: continue
            s=sp5(deg)
            if s<=target:
                best=G; break
        if best: break
    if best: break
if best is None: print('none', sys.argv[2]); sys.exit(1)
c=Counter(L.charcheck(best).values())
w2=dict(w); w2['faces']=[list(f) for f in best]; w2['n']=n0+1; w2['seq']=dict(sorted(c.items())); w2['split_from']=sys.argv[2]
json.dump(w2,open(out,'w')); print('ok n',n0+1,'sp5',sp5(L.charcheck(best)),'T5+1',target,dict(sorted(c.items())))
