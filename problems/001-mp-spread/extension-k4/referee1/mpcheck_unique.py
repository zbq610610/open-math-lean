# Recount mpcheck statistics with duplicate degree sequences removed (same multiset counted once).
import sys, re
sys.path.insert(0,'..')
from mpcheck import mp_ok
seen={}
for f in sys.argv[1:]:
    for line in open(f):
        m=re.search(r'((?:\d+:\d+ ?)+)\s*labelled_solutions= ?(\d+)',line)
        if not m: continue
        seq={}
        for t in m.group(1).split():
            d,c=map(int,t.split(':')); seq[d]=seq.get(d,0)+c
        key=tuple(sorted(seq.items())); real=int(m.group(2))>0
        if key in seen and seen[key]!=real: print('CONFLICT',key)
        seen[key]=real
tot=sum(1 for k,r in seen.items() if not r); ex=sum(1 for k,r in seen.items() if not r and not mp_ok(dict(k)))
viol=sum(1 for k,r in seen.items() if r and not mp_ok(dict(k)))
print('unique sequences',len(seen),'realisable',len(seen)-tot,'non-realisable',tot,'explained',ex,'violations',viol)
