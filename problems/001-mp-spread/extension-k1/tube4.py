import itertools,sys
m=int(sys.argv[1]); P=int(sys.argv[2])
def bands(m):
    out=set()
    for pos in itertools.combinations(range(2*m),m):
        w=['B']*(2*m)
        for p in pos: w[p]='A'
        if w[0]!='A': continue   # canonical-ish: start with A (rotations covered by offset)
        for off in range(m):
            i=0;j=off;E=set();down=[0]*m;up=[0]*m;ok=True
            for s in w:
                e=(i%m,j%m)
                E.add(e)
                if s=='A': i+=1
                else: j+=1
            if len(E)!=2*m: continue
            for (a,b) in E: up[a]+=1; down[b]+=1   # up: bottom vertex a's top-nbrs; down: top b's bottom nbrs
            out.add((tuple(up),tuple(down)))
    return sorted(out)
B=bands(m); print(len(B),"bands")
# ring degree = 2 + down(from band below) + up(from band above)
sols=0
for seq in itertools.product(range(len(B)),repeat=P):
    ok=True; degs=[]
    for t in range(P):
        below=B[seq[t-1]][1]; above=B[seq[t]][0]
        d=[2+below[v]+above[v] for v in range(m)]
        if any(x not in (5,7) for x in d): ok=False;break
        degs.append(d)
    if ok:
        sols+=1
        if sols<=5: print([B[s] for s in seq],degs)
print("solutions",sols)
