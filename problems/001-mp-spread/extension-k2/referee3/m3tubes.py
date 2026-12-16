# Search all data graphs for P-tubes with ring length 3 and lambda multiset {5,5,8}, for every band pattern
# of length 3 in the sense of the paper's definition (enumerated by patterns3.py logic, both orientations).
import json, glob, itertools, sys
sys.argv=['x','3']
exec(open('patterns3.py').read().split("print('m',m")[0])
pl=[P for P,l in pats.items() if sorted(l)==[5,5,8]]
print('m=3 patterns with lambda {5,5,8}:', len(pl))
def find(F,P):
    Fs=set(frozenset(f) for f in F); onedge={}
    for f in Fs:
        for e in itertools.combinations(sorted(f),2): onedge.setdefault(e,[]).append(f)
    trip=[tuple((k if c=='a' else k+1,i) for c,i in sorted(t)) for k in (0,1) for t in P]
    order=[trip[0]]; rest=trip[1:]
    while rest:
        seen=set(s for t in order for s in t)
        for t in rest:
            if sum(s in seen for s in t)>=2: order.append(t); rest.remove(t); break
        else: return 'order fail'
    def rec(j,asg,used):
        if j==len(order): return dict(asg)
        t=order[j]; kn=[s for s in t if s in asg]
        if len(kn)==3: return rec(j+1,asg,used) if frozenset(asg[s] for s in t) in Fs else None
        un=[s for s in t if s not in asg][0]; x,y=sorted(asg[s] for s in kn)
        for f in onedge.get((x,y),[]):
            w=next(iter(f-{x,y}))
            if w in used: continue
            asg[un]=w; used.add(w); r=rec(j+1,asg,used)
            if r: return r
            del asg[un]; used.discard(w)
        return None
    for f in Fs:
        for perm in itertools.permutations(f):
            r=rec(1,dict(zip(order[0],perm)),set(perm))
            if r: return r
    return None
for fn in sorted(glob.glob('../data/*.json')):
    F=json.load(open(fn))['faces']
    hits=[find(F,P) for P in pl]
    print(fn.split('/')[-1], 'm=3 {5,5,8}-tubes:', sum(1 for h in hits if h))
