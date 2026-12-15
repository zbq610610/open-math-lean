"""Exhaustive search for sphere triangulations with prescribed degree counts
(n5 vertices of degree 5, n7 of degree 7) by vertex completion.
Usage: python3 enum57.py n5 n7   -> prints number of labelled solutions found and
whether the search ever got stuck (stuck>0 means the search was NOT exhaustive)."""
import sys
sys.setrecursionlimit(10000)
N5,N7=int(sys.argv[1]),int(sys.argv[2]); N=N5+N7
D=[]            # target degree
nbr=[]          # set of neighbours
nxt=[]          # dict a->b : link dart of v (face (v,a,b))
darts=set()
cnt={5:0,7:0}
sols=0; stuck=0; nodes=0
def addv(d):
    D.append(d); nbr.append(set()); nxt.append({}); cnt[d]+=1
def popv():
    d=D.pop(); nbr.pop(); nxt.pop(); cnt[d]-=1
def can_face(a,b,c):
    return (a,b) not in darts and (b,c) not in darts and (c,a) not in darts
def add_face(a,b,c):
    added=[]
    for x,y,z in ((a,b,c),(b,c,a),(c,a,b)):
        darts.add((x,y)); nxt[x][y]=z
        if y not in nbr[x]: nbr[x].add(y); nbr[y].add(x); added.append((x,y))
    return added
def rem_face(a,b,c,added):
    for x,y,z in ((a,b,c),(b,c,a),(c,a,b)):
        darts.discard((x,y)); del nxt[x][y]
    for x,y in added: nbr[x].discard(y); nbr[y].discard(x)
def complete(v):
    return len(nxt[v])==D[v] and len(nbr[v])==D[v]
def path(v):
    """if the partial link of v is a single directed path, return its vertex list"""
    m=nxt[v]
    if not m: return None
    heads=set(m)-set(m.values())
    if len(heads)!=1: return None
    u=heads.pop(); p=[u]
    while p[-1] in m: p.append(m[p[-1]])
    if len(p)!=len(m)+1: return None
    return p
def search():
    global sols,stuck,nodes
    nodes+=1
    inc=[v for v in range(len(D)) if not complete(v)]
    if not inc:
        if len(D)==N and cnt[5]==N5 and cnt[7]==N7:
            E=sum(len(s) for s in nbr)//2; F=len(darts)//3
            def onecycle(v):
                m=nxt[v]; a=next(iter(m)); b=m[a]; k=1
                while b!=a: b=m[b]; k+=1
                return k==len(m)
            if len(D)-E+F==2 and all(onecycle(v) for v in range(len(D))): sols+=1
        return
    for w in inc:
        m=nxt[w]
        if m and not (set(m)-set(m.values())): return   # closed link of wrong length: dead end
    v=None
    for w in inc:
        if len(nxt[w])<D[w] and path(w) is not None: v=w; break
    if v is None:
        # every incomplete vertex has a link made of several paths: extend one by a single face
        stuck+=1
        for w0 in inc:
            m=nxt[w0]
            if m: break
        m=nxt[w0]; heads=set(m)-set(m.values()); tails=set(m.values())-set(m)
        if not tails: return
        w=min(tails)
        cands=list(heads)+[x for x in range(len(D)) if x!=w0 and x not in nbr[w0] and not complete(x)]
        for x in cands+['new5','new7']:
            created=False
            if x=='new5' or x=='new7':
                d=5 if x=='new5' else 7
                if len(D)>=N or cnt[d]>=(N5 if d==5 else N7): continue
                addv(d); x=len(D)-1; created=True
            if x!=w and can_face(w0,w,x):
                ad=add_face(w0,w,x)
                if all(len(nbr[y])<=D[y] for y in (w0,w,x)): search()
                rem_face(w0,w,x,ad)
            if created: popv()
        return
    p=path(v); u,w=p[0],p[-1]; j=D[v]-len(p)
    if j<0: return
    # choose x_1..x_j : existing incomplete vertices not in link, or new vertices
    seq=[w]
    def rec(i):
        # i = number of x chosen so far; last=seq[-1]
        if i==j:
            a=seq[-1]
            if not can_face(v,a,u): return
            if a==u: return
            ad=add_face(v,a,u)
            ok=all(len(nbr[x])<=D[x] for x in (v,a,u))
            if ok: search()
            rem_face(v,a,u,ad); return
        a=seq[-1]
        cands=[x for x in range(len(D)) if x!=v and x not in nbr[v] and x not in seq and x!=u and not complete(x)]
        for x in cands+['new5','new7']:
            created=False
            if x=='new5' or x=='new7':
                d=5 if x=='new5' else 7
                if len(D)>=N or cnt[d]>=(N5 if d==5 else N7): continue
                addv(d); x=len(D)-1; created=True
            if can_face(v,a,x):
                ad=add_face(v,a,x)
                if all(len(nbr[y])<=D[y] for y in (v,a,x)):
                    seq.append(x); rec(i+1); seq.pop()
                rem_face(v,a,x,ad)
            if created: popv()
    rec(0)
# start: vertex 0 of degree 7 if any, else 5, with all its neighbours new
d0=7 if N7>0 else 5
addv(d0)
import itertools
for degs in itertools.product((5,7),repeat=d0):
    if sum(1 for d in degs if d==7)+(d0==7)>N7 or sum(1 for d in degs if d==5)+(d0==5)>N5: continue
    for d in degs: addv(d)
    fs=[(0,1+i,1+(i+1)%d0) for i in range(d0)]
    ads=[add_face(*f) for f in fs]
    if all(len(nbr[y])<=D[y] for y in range(len(D))): search()
    for f,ad in zip(reversed(fs),reversed(ads)): rem_face(*f,ad)
    for _ in degs: popv()
print("n5=%d n7=%d labelled_solutions=%d multi_fan_steps=%d nodes=%d"%(N5,N7,sols,stuck,nodes))
