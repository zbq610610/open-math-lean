# all degree sequences (min deg 5) of n-vertex sphere triangulations with sp_k <= B;
# run tri_seq on each (exhaustive per sequence).  Usage: allseq_k.py n k B /abs/path/tri_seq [first]
# with "first": stop after the first sequence that has a solution.
import sys, subprocess
n=int(sys.argv[1]); k=int(sys.argv[2]); B=int(sys.argv[3]); exe=sys.argv[4]
first=len(sys.argv)>5 and sys.argv[5]=='first'
def seqs(n):
    res=[]
    def rec(d, left, excess, cur):
        if d>n-1:
            c5=12+excess; c6=left-c5
            if c5>=0 and c6>=0:
                s=dict(cur); s[5]=c5; s[6]=c6; res.append({a:b for a,b in s.items() if b})
            return
        c=0
        while left-c >= 12+excess+c*(d-6) and c<=left:
            if c: cur[d]=c
            rec(d+1,left-c,excess+c*(d-6),cur)
            cur.pop(d,None); c+=1
    rec(7,n,0,{})
    return res
def spk(s): return max(sum(s.get(d+j,0) for j in range(k+1)) for d in range(5,n+1))
for s in sorted(seqs(n), key=lambda s:(spk(s),max(s))):
    if spk(s)>B: continue
    args=[exe,str(n)]+['%d:%d'%(d,c) for d,c in sorted(s.items())]
    import re, os
    try:
        r=subprocess.run(args,capture_output=True,text=True,timeout=int(os.environ.get('SEQ_TIMEOUT','3000')))
        m=re.search(r"labelled_solutions=(\d+)", r.stdout+r.stderr); cnt=m.group(1) if m else "ERR"
    except subprocess.TimeoutExpired:
        cnt="TIMEOUT"
    print(spk(s), ' '.join(args[2:]), 'labelled_solutions=', cnt, flush=True)
    if first and cnt.strip() not in ('0','TIMEOUT'): break
