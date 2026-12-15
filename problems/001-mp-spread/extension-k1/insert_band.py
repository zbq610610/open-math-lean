# insert t copies of the period-1 band at ring 1 (vertices m..2m-1) of a tube-start solution
import sys
from collections import defaultdict
line=open(sys.argv[1]).readline().split(); m=int(sys.argv[2]); t=int(sys.argv[3])
F=[tuple(map(int,x.split(','))) for x in line]
n=1+max(max(f) for f in F)
R1=list(range(m,2*m)); R1s=set(R1)
ringE={frozenset((R1[i],R1[(i+1)%m])) for i in range(m)}
# dual adjacency not crossing ring1 edges
E2F=defaultdict(list)
for i,f in enumerate(F):
    for a,b in ((f[0],f[1]),(f[1],f[2]),(f[0],f[2])): E2F[frozenset((a,b))].append(i)
R2s=set(range(2*m,3*m))
start=list(range(2*m,4*m))
side=set(start); st=list(start)
while st:
    i=st.pop(); f=F[i]
    for a,b in ((f[0],f[1]),(f[1],f[2]),(f[0],f[2])):
        e=frozenset((a,b))
        if e in ringE: continue
        for j in E2F[e]:
            if j not in side: side.add(j); st.append(j)
band01=F[:2*m]; assert all(set(f)<=set(range(2*m)) for f in band01)
assert len(band01)==2*m and len(side)<len(F)
G=[f for i,f in enumerate(F) if i not in side]
prev=list(range(m))  # ring0 labels -> current ring
cur=R1
for k in range(t):
    new=list(range(n,n+m)); n+=m
    mp={}
    for i in range(m): mp[i]=cur[i]; mp[m+i]=new[i]
    G+= [tuple(mp[x] for x in f) for f in band01]
    cur=new
mpB={R1[i]:cur[i] for i in range(m)}
G+=[tuple(mpB.get(x,x) for x in F[i]) for i in side]
print(' '.join('%d,%d,%d'%f for f in G))
