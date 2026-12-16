"""Referee 1: re-check data/witness4_n*.json with the independent test of indep_check.py, compare with Table 2
of main.tex, and check the claim that G_2 is the 10-gonal antiprism with two apexes."""
import json, glob, sys
from collections import Counter
sys.argv=[sys.argv[0],'1']
src=open('indep_check.py').read().split('# (D) families')[0]
exec(src.split('bad=0\n')[0])
T4=lambda n:-(-(4*n+12)//5)
table={12:'5^12',14:'5^12 6^2',15:'5^12 6^3',16:'5^12 6^4',22:'5^20 10^2',23:'5^19 6^2 9^1 10^1',24:'5^20 6^2 10^2',
 25:'5^20 6^3 10^2',26:'5^20 6^4 10^2',27:'5^20 6^5 10^2',28:'5^20 6^6 10^2',29:'5^20 6^7 10^2',30:'5^20 6^8 10^2',
 31:'5^20 6^9 10^2',33:'5^27 6^2 9^1 10^3',35:'5^28 6^3 10^4',37:'5^29 6^3 7^1 10^4',39:'5^30 6^4 8^1 10^4',
 40:'5^28 6^8 10^4',41:'5^30 6^5 7^2 10^4'}
for n in range(17,22): table[n]='5^12 6^%d'%(n-12)
E={0,1,3,7,8,9}; bad=0
for fn in sorted(glob.glob('../data/witness4_n*.json'),key=lambda s:int(s.split('_n')[1].split('.')[0])):
    J=json.load(open(fn)); F=[tuple(f) for f in J['faces']]; res=check_sphere(F)
    if isinstance(res,str): print(fn,res); bad+=1; continue
    c=Counter(res.values()); n=len(res); seq=' '.join('%d^%d'%x for x in sorted(c.items()))
    sp=max(sum(c.get(x+j,0) for j in range(5)) for x in range(1,max(c)+1))
    ok=min(c)>=5 and sp==T4(n)+(n%10 in E) and (n not in table or table[n]==seq)
    bad+=not ok
    print(fn.split('/')[-1],'n',n,seq,'sp-T4',sp-T4(n),'table' if n in table else '-', 'ok' if ok else 'BAD')
# G_2 antiprism
F,_=build_cover(2); deg=check_sphere(F); hubs=[v for v in deg if deg[v]==10]
nb=lambda v:set(x for f in F if v in f for x in f)-{v}
a,b=hubs
print('G_2 hubs adjacent:',b in nb(a),' links disjoint and cover the rest:',not (nb(a)&nb(b)) and len(nb(a)|nb(b))==20)
print('bad',bad)
