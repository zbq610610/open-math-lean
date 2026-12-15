import sys; sys.path.insert(0,'/tmp/referee3/mine')
from sphere import verify, sp1
from collections import defaultdict, Counter
def rot(tris):
    # orient: pick face 0 orientation, propagate via dart pairing
    D = {}
    U = [tuple(t) for t in tris]
    e2f = defaultdict(list)
    for i,t in enumerate(U):
        for j in range(3): e2f[frozenset((t[j],t[(j+1)%3]))].append(i)
    ori = {0: U[0]}; q=[0]
    while q:
        i=q.pop(0); t=ori[i]
        for j in range(3):
            x,y=t[j],t[(j+1)%3]
            for k in e2f[frozenset((x,y))]:
                if k==i: continue
                z=(set(U[k])-{x,y}).pop(); want=(y,x,z)
                if k in ori:
                    o=ori[k]; assert want in (o,(o[1],o[2],o[0]),(o[2],o[0],o[1]))
                else: ori[k]=want; q.append(k)
    nxt=defaultdict(dict)   # around vertex a: neighbour b -> next neighbour c (face a,b,c)
    for a,b,c in ori.values(): nxt[a][b]=c; nxt[b][c]=a; nxt[c][a]=b
    return nxt
def code(nxt, u, v, flip):
    lab={u:1}; q=[u]; first={u:v}; out=[]; qi=0
    while qi<len(q):
        x=q[qi]; qi+=1; s=first[x]; w=s
        while True:
            if w not in lab: lab[w]=len(q)+1; q.append(w); first[w]=x
            out.append(lab[w])
            w = nxt[x][w] if not flip else next(k for k,val in nxt[x].items() if val==w)
            if w==s: break
        out.append(0)
    return tuple(out)
def canon_aut(tris):
    nxt=rot(tris); best=None; cnt=0
    for u in nxt:
        for v in nxt[u]:
            for f in (0,1):
                c=code(nxt,u,v,f)
                if best is None or c<best: best=c; cnt=1
                elif c==best: cnt+=1
    return best,cnt
if __name__=='__main__':
    path=sys.argv[1]
    cls={}; lab=0; tot=0
    for line in open(path):
        if not line.strip(): continue
        tris=[tuple(map(int,x.split(','))) for x in line.split()]
        deg=verify(tris); assert min(deg)>=5
        c,a=canon_aut(tris); lab+=1
        if c not in cls: cls[c]=(a,deg)
    s=sum(6*len(tris)/a for a,_ in cls.values()) if cls else 0
    print(path,'labelled',lab,'classes',len(cls),'sum 6F/|Aut| =',s)
    bys=Counter(); minsp=None
    for a,deg in cls.values():
        key=' '.join('%d^%d'%(d,k) for d,k in sorted(Counter(deg).items())); bys[key]+=1
        minsp = sp1(deg) if minsp is None else min(minsp,sp1(deg))
    for k,v in sorted(bys.items()): print('   ',k,':',v,'classes')
    print('   min sp1 =',minsp)
