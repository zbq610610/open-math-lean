import itertools, subprocess, sys
N=int(sys.argv[1])
D=[9,13,17,21,25]
res=[]
def rec(i,rem_n,cur):
    pass
for b in range(0,8):
  for c in range(0,5):
    for e in range(0,4):
      for g in range(0,3):
        n5=12+3*b+7*c+11*e+15*g
        n=n5+b+c+e+g
        if n!=N: continue
        seq=[('5',n5)]+[(str(d),k) for d,k in zip(D,(b,c,e,g)) if k]
        args=[str(N)]+[f'{d}:{k}' for d,k in seq]
        r=subprocess.run(['./tri_seq']+args,capture_output=True,text=True,timeout=7200)
        print(N,' '.join(args[1:]),'b+e odd' if (b+e)%2 else 'b+e even',r.stderr.strip().split()[-1],flush=True)
