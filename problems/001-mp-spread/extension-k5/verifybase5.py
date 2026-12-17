"""Check the infinite families built on the k=5 bases.  For each base (capbuild.py output) insert j = 0..J copies
of a shortest closed walk of the pattern graph through the first band of the base (between the first two rings),
rebuild the face list, and check: a triangulation of the sphere (every edge in two faces, Euler, vertex links
are cycles), minimum degree >= 5, and sp_5 = T5(n) (or T5(n)+SLACK). Usage: python3 verifybase5.py J bases/capbase5_n*.json"""
import sys, os, json, pickle
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capbuild_lib as L
J=int(sys.argv[1]); bad=0; tot=0; SLACK=int(os.environ.get("SLACK","0"))  # SLACK=1 for the T5+1 families (splitbase5.py)
for f in sys.argv[2:]:
    w=json.load(open(f)); F=[tuple(x) for x in w['faces']]; R=w['rings']
    K0=L.key_of(w['walk'][0]); cyc=L.shortest_cycle(K0)
    R0,R1=R[0],R[1]; S=set(R0)|set(R1)
    rest=[fc for fc in F if not set(fc)<=S]
    assert len(rest)==len(F)-len(L.band(L.P6[K0],R0,R1)), f
    nxt=max(max(fc) for fc in F)+1
    for j in range(J+1):
        seq=[K0]+[k for _ in range(j) for k in cyc[1:]]  # W0, C1..C_{L-1}, W0, ... ; last band before R1 is W0
        if j: seq=[K0]+[k for _ in range(j) for k in cyc[1:]]
        rings=[R0]; v=nxt
        for _ in range(len(seq)-1):
            rings.append(list(range(v,v+6))); v+=6
        rings.append(R1)
        G=list(rest)
        for i,K in enumerate(seq): G+=L.band(L.P6[K],rings[i],rings[i+1])
        deg=L.charcheck(G); tot+=1
        ok=deg is not None and min(deg.values())>=5
        if ok:
            n=len(deg); c=Counter(deg.values()); sp=max(sum(c[a+t] for t in range(6)) for a in range(5,40))
            ok=(sp==L.T5(n)+SLACK)
        if not ok: bad+=1; print('BAD',f,j)
    print(f,'n0',len(set(v for fc in F for v in fc)),'cycle length',len(cyc)-1,'checked j<=%d'%J,flush=True)
print('checked',tot,'bad',bad)
