import itertools, sys
from collections import Counter
def words(s):
    res=set()
    for pos in itertools.combinations(range(2*s),s):
        w=''.join('a' if k in pos else 'b' for k in range(2*s))
        if w[0]!='a': continue
        res.add(w)
    return sorted(res)
def band(s,w,off):
    # returns cross-edge multiset (lower idx, upper idx)
    i=0;j=off;E=[]
    for c in w:
        E.append((i%s,j%s))
        if c=='a': i+=1
        else: j+=1
    return E
def check(s,bands):
    p=len(bands)
    # ring k lower of band k, upper ring k+1 (mod p) periodic
    deg=[[2]*s for _ in range(p)]
    for k,(w,off) in enumerate(bands):
        E=band(s,w,off)
        if len(set(E))<len(E): return None
        for (a,b) in E:
            deg[k][a]+=1; deg[(k+1)%p][b]+=1
    flat=[d for r in deg for d in r]
    c=Counter(flat)
    if set(c)<= {5,6,7} and c[5]==c[6]==c[7]:
        return deg
    return None
found=0
for s in range(3,7):
    W=words(s)
    for p in range(1,4):
        if (s*p)%3: continue
        for combo in itertools.product(W,repeat=p):
            for offs in itertools.product(range(s),repeat=p):
                if offs[0]!=0 and False: pass
                d=check(s,list(zip(combo,offs)))
                if d:
                    print(s,p,combo,offs,d); found+=1
                    if found>12: sys.exit()
            
print('done',found)
