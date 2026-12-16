"""Branched covers of the icosahedron.  A permutation (voltage) on some edges of the icosahedron I defines a
d-sheeted cover: faces (f,i), and crossing edge {x,y} (x<y) from the face in which x->y is a ccw edge to the other
face moves sheet i to pi(i) (inverse in the other direction).  Corners are identified across edges with union-find.
The result is checked to be a triangulation of the sphere (charcheck from findtube.py) with degrees in {5,10}.
Usage: python3 icocover.py DMAX   (tries the 'dihedral chain' monodromy on all choices of u1,u2,a,b,c,e)"""
import sys, itertools, json, os
from collections import Counter, defaultdict
# icosahedron: vertices 0 (top), 1..5 upper ring, 6..10 lower ring, 11 bottom
def ico():
    F=[]
    for i in range(5):
        a=1+i; b=1+(i+1)%5; c=6+i; d=6+(i+1)%5
        F.append((0,a,b)); F.append((a,c,b)); F.append((b,c,d)); F.append((11,d,c))
    return F
IF=ico()
def orient_ok(F):
    E=Counter()
    for a,b,c in F:
        for e in ((a,b),(b,c),(c,a)): E[e]+=1
    return all(v==1 for v in E.values()) and all(E[(b,a)]==1 for (a,b) in E)
assert orient_ok(IF)
nb=defaultdict(set)
for a,b,c in IF:
    for x,y in ((a,b),(b,c),(c,a)): nb[x].add(y)
def cover(volt,d):
    """volt: dict {(x,y) with x<y: perm tuple}.  Returns faces of the cover as triples of class ids, or None."""
    fid={}
    for k,(a,b,c) in enumerate(IF):
        for e in ((a,b),(b,c),(c,a)): fid[e]=k
    par={}
    def find(x):
        while par.setdefault(x,x)!=x:
            par[x]=par[par[x]]; x=par[x]
        return x
    def union(x,y): par[find(x)]=find(y)
    ident=tuple(range(d))
    for (x,y),f in fid.items():
        if x>y: continue
        g=fid[(y,x)]; p=volt.get((x,y),ident)
        for i in range(d):
            # face f sheet i  ->  face g sheet p[i]; shared corners x,y
            union((x,f,i),(x,g,p[i])); union((y,f,i),(y,g,p[i]))
    faces=[tuple(find((v,k,i)) for v in IF[k]) for k in range(len(IF)) for i in range(d)]
    lab={}
    faces=[tuple(lab.setdefault(c,len(lab)) for c in t) for t in faces]
    return faces
sys_argv=sys.argv
sys.argv=['x','5','5,5,5,5,5','0']
exec(open('findtube.py').read().split('pats=')[0].split('m=int(sys.argv[1])')[0])
exec('def charcheck'+open('findtube.py').read().split('def charcheck')[1].split('\ndef ')[0])
sys.argv=sys_argv
def perm_mul(p,q):  # first q then p
    return tuple(p[q[i]] for i in range(len(q)))
def inv(p):
    r=[0]*len(p)
    for i,x in enumerate(p): r[x]=i
    return tuple(r)
def chainperms(d):
    s1=list(range(d)); s2=list(range(d))
    for i in range(0,d-1,2): s1[i],s1[i+1]=i+1,i
    for i in range(1,d-1,2): s2[i],s2[i+1]=i+1,i
    return tuple(s1),tuple(s2)
if __name__=='__main__':
    DMAX=int(sys.argv[1]); OUT=os.environ.get('OUT')
    for d in range(2,DMAX+1):
        s1,s2=chainperms(d); found=False
        for u1 in range(12):
            for u2 in sorted(nb[u1]):
                for a,b in itertools.permutations(sorted(nb[u1]-{u2}),2):
                    for c,e in itertools.permutations(sorted(nb[u2]-{u1,a,b}),2):
                        for t in (perm_mul(s1,s2),perm_mul(s2,s1)):
                            volt={}
                            def put(x,y,p):
                                if x<y: volt[(x,y)]=p
                                else: volt[(y,x)]=inv(p)
                            put(u1,a,s1); put(u1,b,s2); put(u1,u2,t); put(u2,c,s2); put(u2,e,s1)
                            F=cover(volt,d)
                            r=charcheck(F)
                            if isinstance(r,str): continue
                            cnt=Counter(r.values())
                            if set(cnt)<= {5,10}:
                                n=len(r); print('d',d,'n',n,dict(sorted(cnt.items())),'u1,u2,a,b,c,e',(u1,u2,a,b,c,e),flush=True)
                                if OUT: json.dump({'seq':' '.join('%d^%d'%x for x in sorted(cnt.items())),'faces':[list(f) for f in F],'found_by':'icocover.py chain monodromy d=%d'%d},open('%s/witness4_n%d.json'%(OUT,n),'w'))
                                found=True; break
                        if found: break
                    if found: break
                if found: break
            if found: break
        if not found: print('d',d,'none',flush=True)
