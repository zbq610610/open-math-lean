"""Two-band periods for k=3: pairs (P1,P2) of same-orientation band patterns of ring length 8 such that
both ring types R (between P1 and P2: degree 2+d_P1+u_P2) and R' (between P2 and P1: 2+d_P2+u_P1) have degree
multiset {5^6,9^2}.  Prints counts and saves the list of (u1,d1,u2,d2) classes to data/pairbands.txt."""
import itertools, json
from collections import Counter, defaultdict
from bandpatterns import patterns
P=patterns(8)
UD=defaultdict(int)
for key in P:
    pairs=set()
    for tr in key:
        for p in tr:
            for q in tr:
                if p[0]=='a' and q[0]=='b': pairs.add((p[1],q[1]))
    u=tuple(sum(1 for (i,j) in pairs if i==v) for v in range(8))
    d=tuple(sum(1 for (i,j) in pairs if j==v) for v in range(8))
    UD[(u,d)]+=1
byu=defaultdict(list)
for (u,d) in UD: byu[u].append(d)
rs=set(itertools.permutations([5]*6+[9]*2))
out=[]
for (u1,d1) in UD:
    for r1 in rs:
        u2=tuple(r-2-a for r,a in zip(r1,d1))
        if min(u2)<0 or u2 not in byu: continue
        for d2 in byu[u2]:
            r2=tuple(2+a+b for a,b in zip(d2,u1))
            if Counter(r2)==Counter({5:6,9:2}): out.append((u1,d1,u2,d2))
print('patterns',len(P),'(u,d) classes',len(UD),'pairs',len(out))
single=sum(1 for (u1,d1,u2,d2) in out if (u1,d1)==(u2,d2))
print('of which P1,P2 in the same (u,d) class',single)
with open('data/pairbands.txt','w') as f:
    for t in out: f.write(json.dumps(t)+'\n')
