import json, sys
from collections import defaultdict, Counter
import os; D=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data') + '/'
def load(path):
    if path.endswith('.json'):
        d=json.load(open(path)); s=set()
        for t in d['darts']: s.add(frozenset(t))
        assert all(len(f)==3 for f in s)
        return [tuple(sorted(f)) for f in s], d['n']
    line=open(path).readline().split()
    fs=[tuple(map(int,x.split(','))) for x in line]
    assert len(set(map(frozenset,fs)))==len(fs)
    return fs, None
def check(F):
    F=[frozenset(f) for f in F]; assert len(set(F))==len(F)
    V=set().union(*F); E=set()
    link=defaultdict(lambda: defaultdict(list))
    for f in F:
        for v in f:
            x,y=sorted(f-{v}); link[v][x].append(y); link[v][y].append(x)
        a,b,c=sorted(f); E|={(a,b),(a,c),(b,c)}
    for v in V:
        L=link[v]
        assert all(len(l)==2 and len(set(l))==2 for l in L.values()),v
        s=next(iter(L)); seen={s}; st=[s]
        while st:
            x=st.pop()
            for y in L[x]:
                if y not in seen: seen.add(y); st.append(y)
        assert len(seen)==len(L),('link',v)
    adj=defaultdict(set)
    for a,b in E: adj[a].add(b); adj[b].add(a)
    s=next(iter(V)); seen={s}; st=[s]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    assert len(seen)==len(V)
    assert len(V)-len(E)+len(F)==2
    deg={v:len(adj[v]) for v in V}
    return deg
def sp1(deg):
    c=Counter(deg.values()); return max(c[d]+c[d+1] for d in range(3,max(c)+1))
def T(n): return -(-(n+12)//2)
def seqstr(deg):
    c=Counter(deg.values()); return ' '.join(f'{d}^{c[d]}' for d in sorted(c))
if __name__=='__main__':
    files={12:None,14:'small_n14.json',15:'small_n15_k1.json',16:'small_n16.json',17:'small_n17_k1.json'}
    for n in range(18,30): files[n]=f'small_n{n}.json'
    files[30]='n30_57_example.json'; files[31]='base_n31.json'; files[32]='base_n32.json'; files[33]='base_n33.json'; files[34]='n34_57_example.json'
    files[38]='n38_57_tube8_labelled.txt'; files[42]='n42_57_tube8_labelled.txt'
    for n,f in files.items():
        if f is None: continue
        F,nn=load(D+f); deg=check(F)
        assert len(deg)==n and (nn is None or nn==n), (n,len(deg))
        print(n, seqstr(deg), 'sp',sp1(deg),'T',T(n), 'min',min(deg.values()))
    for f in ['small_n30.json','base_n30_x.json','base_n34_x.json','base_n35.json','n38_57_tube8_example.json','n42_57_tube8_example.json']:
        F,nn=load(D+f); deg=check(F); print(f, len(deg), seqstr(deg), sp1(deg), T(len(deg)))
