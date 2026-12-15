import sys, json, glob; sys.path.insert(0,'/tmp/referee3/mine')
from sphere import *
from myinsert import prepare, insert
from collections import defaultdict
D='/tmp/referee3/ext/data/'
S={14,15,17,18,22,26}
def formula(n): return T(n)+(1 if n in S else 0)
wit={}
wit[12]=None  # icosahedron, built below
for n in range(14,30):
    p=D+('small_n%d_k1.json'%n if n in (15,17) else 'small_n%d.json'%n)
    wit[n]=('small',load(p)[0])
wit[30]=('n30_57',load(D+'n30_57_example.json')[0]); wit[34]=('n34_57',load(D+'n34_57_example.json')[0])
preps={}
for b in (31,32,33):
    preps[b]=(4,prepare(load(D+'base_n%d.json'%b)[0],4,[0,1,2,3],[4,5,6,7],[8,9,10,11]))
for b in (38,42):
    preps[b]=(8,prepare(load(D+'n%d_57_tube8_labelled.txt'%b)[0],8,list(range(8)),list(range(8,16)),list(range(16,24))))
NMAX=int(sys.argv[1])
for n in range(31,NMAX+1):
    if n%4==2:
        if n in (30,34): continue
        b = 38 if n%8==6 else 42
    else:
        b = {3:31,0:32,1:33}[n%4]
    m,P=preps[b]; t=(n-b)//m; assert b+m*t==n and t>=0
    wit[n]=('base%d+%d*ring%d'%(b,t,m), insert(P,m,list(range(m)),list(range(m,2*m)),t) if t>0 else [tuple(f) for f in P['lower']+P['upper']])
# icosahedron
ico=[(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1),(1,2,6),(2,3,7),(3,4,8),(4,5,9),(5,1,10),(6,7,2),(7,8,3),(8,9,4),(9,10,5),(10,6,1),(11,6,7),(11,7,8),(11,8,9),(11,9,10),(11,10,6)]
wit[12]=('icosahedron',ico)
def three_conn(tris,n):
    nb=defaultdict(set)
    for a,b,c in tris: nb[a]|={b,c}; nb[b]|={a,c}; nb[c]|={a,b}
    for x in range(n):
        for y in range(x+1,n):
            rest=[v for v in range(n) if v not in (x,y)]; s={rest[0]}; st=[rest[0]]
            while st:
                u=st.pop()
                for w in nb[u]:
                    if w not in (x,y) and w not in s: s.add(w); st.append(w)
            if len(s)!=n-2: return False
    return True
bad=0
for n in sorted(wit):
    name,tris=wit[n]; deg=verify(tris); assert len(deg)==n and min(deg)>=5
    s=sp1(deg)
    tc = three_conn(tris,n) if n<=60 else 'skip'
    if s!=formula(n) or n<=45: print(n,name,'sp1=',s,'formula=',formula(n),'3conn=',tc, 'OK' if s==formula(n) else 'MISMATCH')
    bad += s!=formula(n)
print('checked n=12,14..%d, mismatches:'%NMAX, bad)
