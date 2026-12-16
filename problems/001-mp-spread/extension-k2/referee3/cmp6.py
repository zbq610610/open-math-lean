import sys
sys.argv=['x','6']
src=open('patterns3.py').read()
src=src.replace("print('m',m","pass #").replace("for k,v in sorted(c.items()): print(k,v)","")
exec(src.split("P6=[")[0])
sys.path.insert(0,'..')
from bandpatterns import patterns
theirs=patterns(6)
print('theirs subset of mine:', all(P in pats and pats[P]==l for P,l in theirs.items()), len(theirs), len(pats))
# orientation: a pattern is coherent if f is weakly 'increasing' -- test: mapping b_j -> b_{-j} of a coherent pattern
def refl(P): return frozenset(frozenset((c,(-i)%6) if c=='b' else (c,i) for c,i in t) for t in P)
extra=[P for P in pats if P not in theirs]
print('extra', len(extra), 'all extra are b-reflections of theirs:', all(refl(P) in theirs for P in extra))
tg=[P for P in extra if sorted(pats[P])==[5,5,5,5,8,8]]
print('extra with 5^4 8^2:', len(tg))
