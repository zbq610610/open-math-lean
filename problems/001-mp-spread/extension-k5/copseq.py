# Usage: python3 copseq.py n TIMEOUT cop|m6  -- degrees coprime to 6 (cop) or = 5 mod 6 (m6); data/coprime6_seqs.txt
import sys,subprocess
# all degree sequences (min deg 5) with every degree in DEGS, sum (6-d)=12, n vertices; run vgen
n=int(sys.argv[1]); TO=int(sys.argv[2]); mode=sys.argv[3]
if mode=='cop': degs=[d for d in range(5,min(n,40)) if d%2 and d%3]
else: degs=[d for d in range(5,min(n,40)) if d%6==5]
res=[]
def rec(i,left,cnt,acc):
    if i==len(degs):
        if left==0 and cnt==0: res.append(dict(acc))
        return
    d=degs[i]
    for c in range(cnt+1):
        if d>6 and c*(d-6)>-left+ 10**6*(0): pass
        acc[d]=c; rec(i+1,left-c*(6-d),cnt-c,acc); del acc[d]
rec(0,12,n,{})
for s in res:
    s={d:c for d,c in s.items() if c}
    args=['%d:%d'%(d,c) for d,c in sorted(s.items())]
    try:
        out=subprocess.run(['/tmp/k1/vg/vgen64',str(n)]+args+['-1'],capture_output=True,text=True,timeout=TO).stdout
        r='yes' if 'labelled_solutions=1' in out else ('no' if 'labelled_solutions=0' in out else 'bad')
    except subprocess.TimeoutExpired: r='timeout'
    print(n,mode,' '.join(args),r,flush=True)
