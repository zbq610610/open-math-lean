# all degree sequences (min deg 5) of n-vertex sphere triangulations with sp1 <= B; run tri_seq on each
import sys, subprocess, itertools
n=int(sys.argv[1]); B=int(sys.argv[2]); exe=sys.argv[3]
def seqs(n):
    res=[]
    def rec(d, left, excess, cur):
        # excess = sum over chosen d>=7 of (d-6); need c5 = 12 + excess, c6 = rest
        if d>n-1:
            c5=12+excess; c6=left-c5
            if c5>=0 and c6>=0:
                s=dict(cur); s[5]=c5; s[6]=c6; res.append({k:v for k,v in s.items() if v})
            return
        c=0
        while left-c >= 12+excess+c*(d-6) + 0 and c<=left:
            if c: cur[d]=c
            rec(d+1,left-c,excess+c*(d-6),cur)
            cur.pop(d,None); c+=1
    rec(7,n,0,{})
    return res
def sp1(s): return max(s.get(d,0)+s.get(d+1,0) for d in range(5,n+1))
out=[]
for s in sorted(seqs(n), key=sp1):
    if sp1(s)>B: continue
    args=[exe,str(n)]+['%d:%d'%(d,c) for d,c in sorted(s.items())]
    r=subprocess.run(args,capture_output=True,text=True,timeout=3000)
    cnt=r.stderr.strip().split('labelled_solutions=')[-1]
    print(sp1(s), ' '.join(args[2:]), 'labelled_solutions=', cnt, flush=True)
