import itertools,sys
m=4
def bandF(w,off,lo,hi):
    i=0;j=off;F=[]
    for s in w:
        if s=='A': F.append((lo[i%m],lo[(i+1)%m],hi[j%m])); i+=1
        else: F.append((lo[i%m],hi[(j+1)%m],hi[j%m])); j+=1
    return F
types=[]
for pos in itertools.combinations(range(8),4):
    w=['B']*8
    for p in pos: w[p]='A'
    if w[0]!='A': continue
    for off in range(m):
        i=0;j=off;E=set();up=[0]*4;dn=[0]*4
        for s in w:
            E.add((i%m,j%m))
            if s=='A': i+=1
            else: j+=1
        if len(E)!=8: continue
        for a,b in E: up[a]+=1;dn[b]+=1
        if all(2+dn[v]+up[v] in (5,7) for v in range(4)): types.append((''.join(w),off))
for k,(w,off) in enumerate(types):
    F=bandF(w,off,[0,1,2,3],[4,5,6,7])+bandF(w,off,[4,5,6,7],[8,9,10,11])
    open('tube_%d.txt'%k,'w').write(''.join('%d %d %d\n'%f for f in F))
print(len(types),types)
