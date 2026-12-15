import sys,subprocess,re
from collections import defaultdict,Counter
line=open(sys.argv[1]).readline().split()
T=[tuple(map(int,t.split(','))) for t in line]
n=max(max(t) for t in T)+1
ef=defaultdict(list)
for i,t in enumerate(T):
    for a,b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])): ef[frozenset((a,b))].append(i)
assert all(len(v)==2 for v in ef.values())
O=[None]*len(T); O[0]=T[0]; st=[0]
while st:
    i=st.pop(); a,b,c=O[i]
    for x,y in ((a,b),(b,c),(c,a)):
        for j in ef[frozenset((x,y))]:
            if j==i: continue
            t=T[j]; z=[v for v in t if v not in (x,y)][0]
            f=(y,x,z)
            if O[j] is None: O[j]=f; st.append(j)
            else:
                s=set();ok=False
                for k in range(3):
                    if (O[j][k],O[j][(k+1)%3])==(y,x): ok=True
                assert ok,"non-orientable"
inp="%d %d\n"%(n,3*len(O))+"".join("%d %d %d\n%d %d %d\n%d %d %d\n"%(a,b,c,b,c,a,c,a,b) for a,b,c in O)
out=subprocess.run(['./vc'],input=inp,capture_output=True,text=True).stdout
print(out.strip().splitlines()[-2:])
h={int(a):int(b) for a,b in re.findall(r'(\d+):(\d+)',out.split('}')[0])}
print("sp1=",max(h.get(d,0)+h.get(d+1,0) for d in h),"target",(n+12)//2)
import json; json.dump({'n':n,'darts':[[a,b,c] for a,b,c in O]},open(sys.argv[2],'w'))
