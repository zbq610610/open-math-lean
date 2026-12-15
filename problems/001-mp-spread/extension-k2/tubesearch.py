"""Search triangulations with a given degree sequence that contain a P-tube, for every band pattern P of
ring length m with a given lambda multiset: tri_init is started from P(R0,R1) u P(R1,R2) with
R0=0..m-1, R1=m..2m-1, R2=2m..3m-1, and stopped at the first completion.
Usage: python3 tubesearch.py m 5,5,5,5,8,8 /abs/tri_init TIMEOUT n d:c ...   (prints each hit with FACES)"""
import sys, os, subprocess
from collections import Counter
from bandpatterns import patterns
m=int(sys.argv[1]); tgt=Counter(map(int,sys.argv[2].split(','))); exe=sys.argv[3]; TO=float(sys.argv[4]); rest=sys.argv[5:]
R=[list(range(k*m,(k+1)*m)) for k in range(3)]
def band(P,lo,hi): return [tuple((lo if c=='a' else hi)[i] for c,i in sorted(t)) for t in P]
pats=[P for P,lam in patterns(m).items() if Counter(lam)==tgt]
found=0
for j,P in enumerate(pats):
    init=' '.join(','.join(map(str,f)) for f in band(P,R[0],R[1])+band(P,R[1],R[2]))
    env=dict(os.environ,INIT=init,STOP1='1',FACES='1')
    try:
        r=subprocess.run([exe]+rest,capture_output=True,text=True,timeout=TO,env=env); out=r.stdout.strip()
        st='hit' if out else 'none'
    except subprocess.TimeoutExpired: out=''; st='timeout'
    print('pattern',j,st,flush=True)
    if out: print(out,flush=True); found+=1
    if found and os.environ.get('ONE'): break
