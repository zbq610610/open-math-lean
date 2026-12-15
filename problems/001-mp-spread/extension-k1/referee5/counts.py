import sys, subprocess, os
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'independent'))
from canon import canon, parse
from collections import Counter
def seqs(n):
    res=[]
    def rec(d,left,excess,cur):
        if d>n-1:
            c5=12+excess; c6=left-c5
            if c5>=0 and c6>=0:
                s=dict(cur); s[5]=c5; s[6]=c6; res.append({k:v for k,v in s.items() if v})
            return
        c=0
        while left-c>=12+excess+c*(d-6) and c<=left:
            if c: cur[d]=c
            rec(d+1,left-c,excess+c*(d-6),cur); cur.pop(d,None); c+=1
    rec(7,n,0,{}); return res
env=dict(os.environ,FACES='1')
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    classes={}; nlab=0; minsp=None
    for s in seqs(n):
        r=subprocess.run([os.environ.get('TRI_SEQ', './tri_seq'),str(n)]+['%d:%d'%kv for kv in sorted(s.items())],capture_output=True,text=True,env=env)
        for line in r.stdout.splitlines():
            if '|' not in line: continue
            nlab+=1
            c=canon(parse(line.split('|')[1]))
            classes[c]=s
    sps=[max(s.get(d,0)+s.get(d+1,0) for d in range(5,n)) for s in classes.values()]
    print(n,'seqs',len(seqs(n)),'labelled',nlab,'classes',len(classes),'min sp1',min(sps) if sps else None,flush=True)
