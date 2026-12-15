import subprocess, sys, os
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import defaultdict

def gen(n):
    out=[]
    def parts(total,maxpart):
        if total==0: yield []; return
        for p in range(min(total,maxpart),0,-1):
            for r in parts(total-p,p): yield [p]+r
    for ex in range(0,n):
        for pr in parts(ex,n):
            n5=12+ex;k=len(pr);n6=n-n5-k
            if n6<0: continue
            s=defaultdict(int); s[5]=n5
            if n6: s[6]=n6
            for p in pr: s[6+p]+=1
            out.append(dict(s))
    return out
def orient(faces):
    faces=[tuple(f) for f in faces]
    edge2f=defaultdict(list)
    for i,f in enumerate(faces):
        for a,b in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])):
            edge2f[frozenset((a,b))].append(i)
    o=[None]*len(faces); o[0]=faces[0]; st=[0]
    while st:
        i=st.pop(); f=o[i]
        for a,b in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])):
            for j in edge2f[frozenset((a,b))]:
                if j==i: continue
                g=faces[j]; c=[x for x in g if x not in (a,b)][0]
                want=(b,a,c)
                if o[j] is None: o[j]=want; st.append(j)
                else:
                    rot=[o[j],(o[j][1],o[j][2],o[j][0]),(o[j][2],o[j][0],o[j][1])]
                    assert want in rot, 'non-orientable?'
    return o
def canon(faces):
    of=orient(faces)
    best=None
    for rev in (False,True):
        nxt={}
        for (a,b,c) in of:
            if rev: a,b,c=a,c,b
            nxt[(a,b)]=c; nxt[(b,c)]=a; nxt[(c,a)]=b
        # rotation at v: after neighbour w comes nxt[(v,w)]
        for (v,w) in list(nxt):
            lab={v:0}; order=[v]; first={v:w}; code=[]; qi=0
            while qi<len(order):
                x=order[qi]; qi+=1
                y0=first[x]; y=y0
                while True:
                    if y not in lab:
                        lab[y]=len(order); order.append(y); first[y]=x
                    code.append(lab[y])
                    y=nxt[(x,y)]
                    if y==y0: break
                code.append(-1)
            t=tuple(code)
            if best is None or t<best: best=t
    return best
res={}
for n in range(12,21):
    total=set(); minsp=None
    for s in gen(n):
        args=[os.environ.get('TRI_SEQ', './tri_seq'),str(n)]+['%d:%d'%(d,c) for d,c in sorted(s.items())]
        r=subprocess.run(args,capture_output=True,text=True,env=dict(os.environ,FACES='1'))
        cl=set()
        for line in r.stdout.splitlines():
            if '|' not in line: continue
            fs=[tuple(int(x) for x in tok.split(',')) for tok in line.split('|')[1].split()]
            assert len(fs)==2*n-4
            cl.add(canon(fs))
        if cl:
            sp=max(s.get(d,0)+s.get(d+1,0) for d in range(4,40))
            minsp=sp if minsp is None else min(minsp,sp)
        total|=cl
    print(n,'classes',len(total),'minsp',minsp,flush=True)
