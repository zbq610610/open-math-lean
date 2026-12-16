"""Referee 1: structure of G_2 (is it the 10-gonal antiprism with two apexes, as main.tex line 257 says?)"""
import sys
from collections import Counter, deque
sys.argv=[sys.argv[0],'1']
exec(open('indep_check.py').read().split('# (D) families')[0].split('bad=0\n')[0])
F,_=build_cover(2); deg=check_sphere(F)
adj={v:set() for v in deg}
for f in F:
    for x in f:
        adj[x]|=set(f)-{x}
hubs=[v for v in deg if deg[v]==10]; a,b=hubs
def bfs(s):
    D={s:0}; q=deque([s])
    while q:
        x=q.popleft()
        for y in adj[x]:
            if y not in D: D[y]=D[x]+1; q.append(y)
    return D
print('distance between the two degree-10 vertices:',bfs(a)[b],' common neighbours:',len(adj[a]&adj[b]))
# antiprism + two apexes: build it and compare invariants
A=[]
for i in range(10):
    u=('u',i); u1=('u',(i+1)%10); l=('l',i); l1=('l',(i+1)%10)
    A+=[('N',u,u1),(u,l,u1),(u1,l,l1),('S',l1,l)]
dA=check_sphere(A); adjA={v:set() for v in dA}
for f in A:
    for x in f: adjA[x]|=set(f)-{x}
print('antiprism+apexes: degrees',Counter(dA.values()),' apex distance 2? common nbrs',len(adjA['N']&adjA['S']))
