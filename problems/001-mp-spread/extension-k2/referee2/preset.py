# For each base file: which band patterns P (lambda multiset 5^4 8^2) have P(R0,R1) u P(R1,R2) subset of faces with
# R0=(0..5), R1=(6..11), R2=(12..17), i.e. the start configuration used by tubesearch.py; and is it P6?
import json, sys
sys.path.insert(0,'..')
from collections import Counter
from bandpatterns import patterns
P6=["a0a1b0","a1a2b0","a2b0b1","a2a3b1","a3b1b2","a3b2b3","a3a4b3","a4a5b3","a5b3b4","a0a5b4","a0b4b5","a0b0b5"]
P6s=frozenset(frozenset((s[i],int(s[i+1])) for i in (0,2,4)) for s in P6)
pats=[(Pk,lam) for Pk,lam in patterns(6).items() if Counter(lam)==Counter([5,5,5,5,8,8])]
print('patterns with lambda multiset 5^4 8^2:',len(pats),'; P6 among them:',any(Pk==P6s for Pk,_ in pats),
      '; index of P6 in tubesearch order:',[j for j,(Pk,_) in enumerate(pats) if Pk==P6s])
R=[list(range(k*6,(k+1)*6)) for k in range(3)]
def band(Pk,lo,hi): return [frozenset((lo if c=='a' else hi)[i] for c,i in t) for t in Pk]
for fn in sys.argv[1:]:
    Fs=set(frozenset(f) for f in json.load(open(fn))['faces'])
    hits=[j for j,(Pk,lam) in enumerate(pats) if set(band(Pk,R[0],R[1])+band(Pk,R[1],R[2]))<=Fs]
    print(fn,'preset-layout patterns present:',hits,[pats[j][1] for j in hits],'P6?',[pats[j][0]==P6s for j in hits])
