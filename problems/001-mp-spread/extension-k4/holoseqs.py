# all degree sequences (n<=NMAX, degrees>=3, sum 6n-12) with at most 2 degrees not divisible by 5
import sys, itertools
NMAX=int(sys.argv[1])
for n in range(4,NMAX+1):
    S=6*n-12
    for D in (0,1,2):
        for bad in itertools.combinations_with_replacement([d for d in range(3,n) if d%5],D):
            rest=S-sum(bad); m=n-D
            # rest = 5*a+10*b+15*c with a+b+c=m, all multiples of 5 <= n-1
            for c in range(0,m+1):
                for b in range(0,m-c+1):
                    a=m-b-c
                    if 5*a+10*b+15*c!=rest: continue
                    if (c and 15>n-1) or (b and 10>n-1): continue
                    seq={}
                    for d in bad: seq[d]=seq.get(d,0)+1
                    for d,k in ((5,a),(10,b),(15,c)):
                        if k: seq[d]=seq.get(d,0)+k
                    r=[d%5 for d in bad]
                    pred = (D==0 and n%10==2) or (D==2 and (r[0]==r[1] or (r[0]+r[1])%5==0) and n%2==0)
                    print(n,D,int(pred),' '.join('%d:%d'%x for x in sorted(seq.items())))
