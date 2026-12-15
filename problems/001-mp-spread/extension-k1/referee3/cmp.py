import sys; sys.path.insert(0,'/tmp/referee3/mine')
from mycanon import canon_aut
def S(p):
    s=set()
    for l in open(p):
        if l.strip(): s.add(canon_aut([tuple(map(int,x.split(','))) for x in l.split()])[0])
    return s
for n in sys.argv[1:]:
    a=S('g_%s.txt'%n); b=S('../faces_%s.txt'%n); print(n, len(a), len(b), a==b)
