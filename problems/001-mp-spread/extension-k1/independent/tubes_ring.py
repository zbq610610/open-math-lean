import itertools,sys
m=int(sys.argv[1])
def bandF(w,off,lo,hi):
    i=0;j=off;F=[]
    for s in w:
        if s=='A': F.append((lo[i%m],lo[(i+1)%m],hi[j%m])); i+=1
        else: F.append((lo[i%m],hi[(j+1)%m],hi[j%m])); j+=1
    return F
k=0
for pos in itertools.combinations(range(1,2*m),m-1):
    w=['B']*(2*m); w[0]='A'
    for p in pos: w[p]='A'
    for off in range(m):
        i=0;j=off;E=set();up=[0]*m;dn=[0]*m
        for s in w:
            E.add((i%m,j%m))
            if s=='A': i+=1
            else: j+=1
        if len(E)!=2*m: continue
        for a,b in E: up[a]+=1;dn[b]+=1
        if all(2+dn[v]+up[v] in (5,7) for v in range(m)):
            R=[list(range(r*m,(r+1)*m)) for r in range(3)]
            F=bandF(w,off,R[0],R[1])+bandF(w,off,R[1],R[2])
            open('t%d_%d.txt'%(m,k),'w').write(''.join('%d %d %d\n'%f for f in F)); k+=1
print(k)
