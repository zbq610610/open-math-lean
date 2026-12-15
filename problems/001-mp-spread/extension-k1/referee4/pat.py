import re, sys
from collections import defaultdict
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chk import load, check, D
P4="a0a1b2, a1a2b2, a2b2b3, a2a3b3, a3b3b0, a3b0b1, a3a0b1, a0b1b2"
P8="a0a1b5, a1b5b6, a1a2b6, a2a3b6, a3b6b7, a3b7b0, a3a4b0, a4b0b1, a4b1b2, a4a5b2, a5b2b3, a5a6b3, a6b3b4, a6a7b4, a7b4b5, a7a0b5"
P8p="a0a1b2, a1a2b2, a2a3b2, a3b2b3, a3a4b3, a4a5b3, a5b3b4, a5a6b4, a6b4b5, a6b5b6, a6a7b6, a7b6b7, a7b7b0, a7b0b1, a7a0b1, a0b1b2"
def parse(s):
    return [tuple((x[0],int(x[1:])) for x in re.findall(r'[ab]\d+',t)) for t in s.split(',')]
def is_path(edges, s, e, verts_expected=None):
    adj=defaultdict(list)
    for x,y in edges: adj[x].append(y); adj[y].append(x)
    if any(len(v)>2 for v in adj.values()): return False
    if len(adj[s])!=1 or len(adj[e])!=1: return False
    if any(len(adj[v])!=2 for v in adj if v not in (s,e)): return False
    # connected
    seen={s}; st=[s]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return len(seen)==len(adj) and len(edges)==len(adj)-1
def check_pattern(name,s,m):
    P=parse(s); ok=True
    S=[frozenset(t) for t in P]
    if len(set(S))!=len(S) or len(P)!=2*m: print(name,'count/dup'); ok=False
    for t in P:
        A=sorted(i for c,i in t if c=='a'); B=sorted(i for c,i in t if c=='b')
        if len(A)==2: good = (A[1]-A[0])%m in (1,m-1)
        else: good = (B[1]-B[0])%m in (1,m-1)
        if not good: print(name,'bad form',t); ok=False
    for i in range(m):
        for c in 'ab':
            pr=frozenset({(c,i),(c,(i+1)%m)}); k=sum(pr<=f for f in S)
            if k!=1: print(name,'ring pair',pr,k); ok=False
        for j in range(m):
            pr=frozenset({('a',i),('b',j)}); k=sum(pr<=f for f in S)
            if k not in (0,2): print(name,'ab pair',i,j,k); ok=False
    lam=[]
    for i in range(m):
        for c in 'ab':
            v=(c,i); edges=[tuple(f-{v}) for f in S if v in f]
            if not is_path(edges,(c,(i-1)%m),(c,(i+1)%m)): print(name,'link',v,edges); ok=False
        u=sum(1 for j in range(m) if any(frozenset({('a',i),('b',j)})<=f for f in S))
        d=sum(1 for j in range(m) if any(frozenset({('a',j),('b',i)})<=f for f in S))
        lam.append(2+u+d)
    print(name,'ok' if ok else 'FAIL','lambda',lam)
    return P
def find_tube(F,P,m,restrict=True):
    Fs=set(frozenset(f) for f in F)
    # triangles over variables (k,i)
    tris=[]
    for t in P: tris.append(tuple((0 if c=='a' else 1,i) for c,i in t))
    for t in P: tris.append(tuple((1 if c=='a' else 2,i) for c,i in t))
    V=sorted(set().union(*Fs))
    order=[]
    for t in tris:
        for x in t:
            if x not in order: order.append(x)
    sols=[]
    def dom(var):
        k,i=var
        return range(k*m,(k+1)*m) if restrict else V
    def ok(assign):
        for t in tris:
            if all(x in assign for x in t):
                if frozenset(assign[x] for x in t) not in Fs: return False
        return True
    def bt(idx,assign,used):
        if idx==len(order): sols.append(dict(assign)); return
        var=order[idx]
        for v in dom(var):
            if v in used: continue
            assign[var]=v; used.add(v)
            if ok(assign): bt(idx+1,assign,used)
            del assign[var]; used.discard(v)
    bt(0,{},set())
    return sols
if __name__=='__main__':
    pats={'P4':(check_pattern('P4',P4,4),4),'P8':(check_pattern('P8',P8,8),8),"P8'":(check_pattern("P8'",P8p,8),8)}
    for f,pn in [('base_n31.json','P4'),('base_n32.json','P4'),('base_n33.json','P4'),('n38_57_tube8_labelled.txt','P8'),('n42_57_tube8_labelled.txt',"P8'"),('n38_57_tube8_example.json','P8'),('n42_57_tube8_example.json',"P8'")]:
        F,_=load(D+f); P,m=pats[pn]
        s=find_tube(F,P,m,True)
        print(f,pn,'tubes on rings 0..3m-1:',len(s), s[:1])
        if pn!='P4' and not s:
            for q in pats:
                print('  try',q,len(find_tube(F,*pats[q],True)))
