import re
from collections import defaultdict
txt=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'independent', 'allseq_results.txt')).read()
blocks=defaultdict(list)
n=None
for line in txt.splitlines():
    m=re.match(r'## n=(\d+)',line)
    if m: n=int(m.group(1)); continue
    parts=line.split()
    sp=int(parts[0]); seq={int(a):int(b) for a,b in (p.split(':') for p in parts[1:-2])}
    cnt=int(parts[-1]); blocks[n].append((sp,seq,cnt))
def gen(n):
    # all multisets of degrees >=5 with sum(6-d)=12 and count n
    res=[]
    def rec(d, rem_n, rem_ex, cur):
        # rem_ex = sum over chosen d>=7 of (d-6) remaining; n5 determined
        pass
    out=[]
    # n5 = 12 + sum_{d>=7}(d-6)n_d ; n6 = n - n5 - sum_{d>=7} n_d
    def parts(total, maxpart):  # partitions of excess into parts (d-6)>=1
        if total==0: yield []; return
        for p in range(min(total,maxpart),0,-1):
            for rest in parts(total-p,p): yield [p]+rest
    for ex in range(0, n):
        for pr in parts(ex, n):
            n5=12+ex; k=len(pr); n6=n-n5-k
            if n6<0: continue
            seq=defaultdict(int); seq[5]=n5
            if n6: seq[6]=n6
            for p in pr: seq[6+p]+=1
            if max(seq)>n-1: continue
            out.append(dict(seq))
    return out
def sp1(seq): return max(seq.get(d,0)+seq.get(d+1,0) for d in range(4,40))
for n in range(12,21):
    want=sorted(tuple(sorted(s.items())) for s in gen(n))
    have=sorted(tuple(sorted(s.items())) for _,s,_ in blocks[n])
    spok=all(sp==sp1(s) for sp,s,_ in blocks[n])
    nonzero=[sp for sp,s,c in blocks[n] if c>0]
    print(n, 'seqs match' if want==have else ('MISMATCH',set(want)^set(have)), 'sp col ok' if spok else 'sp col BAD', 'min sp', min(nonzero) if nonzero else None)
