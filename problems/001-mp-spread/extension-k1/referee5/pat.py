import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chk import *
def parse(s):
    out=[]
    for t in s.replace(' ','').split(','):
        syms=[]; i=0
        while i<len(t):
            c=t[i]; i+=1; j=i
            while j<len(t) and t[j].isdigit(): j+=1
            syms.append((c,int(t[i:j]))); i=j
        out.append(tuple(syms))
    return out
P4="a0a1b2,a1a2b2,a2b2b3,a2a3b3,a3b3b0,a3b0b1,a3a0b1,a0b1b2"
P8="a0a1b5,a1b5b6,a1a2b6,a2a3b6,a3b6b7,a3b7b0,a3a4b0,a4b0b1,a4b1b2,a4a5b2,a5b2b3,a5a6b3,a6b3b4,a6a7b4,a7b4b5,a7a0b5"
P8p="a0a1b2,a1a2b2,a2a3b2,a3b2b3,a3a4b3,a4a5b3,a5b3b4,a5a6b4,a6b4b5,a6b5b6,a6a7b6,a7b6b7,a7b7b0,a7b0b1,a7a0b1,a0b1b2"
def checkpat(P,m):
    T=[frozenset(t) for t in P]; assert len(set(T))==len(T)
    for t in P:
        a=sorted(i for c,i in t if c=='a'); b=sorted(i for c,i in t if c=='b')
        ok = (len(a)==2 and len(b)==1 and (a[1]-a[0])%m in (1,m-1)) or (len(a)==1 and len(b)==2 and (b[1]-b[0])%m in (1,m-1))
        assert ok,t
    for c in 'ab':
        for i in range(m):
            pr=frozenset({(c,i),(c,(i+1)%m)})
            assert sum(pr<=t for t in T)==1,(c,i)
    lam=[]
    for i in range(m):
        La=link(T,('a',i)); Lb=link(T,('b',i))
        assert is_path(La,('a',(i-1)%m),('a',(i+1)%m)),('a',i)
        assert is_path(Lb,('b',(i-1)%m),('b',(i+1)%m)),('b',i)
        u=len([x for x in La if x[0]=='b']); d=len([x for x in Lb if x[0]=='a'])
        lam.append(2+u+d)
    return lam
pats={'P4':(parse(P4),4),'P8':(parse(P8),8),'P8p':(parse(P8p),8)}
if __name__=='__main__':
    for k,(P,m) in pats.items(): print(k,len(P),checkpat(P,m))
