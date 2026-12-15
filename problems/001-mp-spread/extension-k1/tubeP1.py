import itertools,sys
m=int(sys.argv[1]); sols=[]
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
        d=[2+dn[v]+up[v] for v in range(m)]
        if all(x in (5,7) for x in d): sols.append((''.join(w),off,d))
print(m,len(sols)); print(sols[:5])
