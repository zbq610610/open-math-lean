#!/usr/bin/env python3
"""Referee 2: fresh checker (written from scratch, no code reused from checkwit3/verifybase3/refcheck).

For every face list given on the command line:
  * faces are 3-sets of distinct vertices, no repeated face, vertices 0..n-1;
  * every edge lies in exactly two faces;
  * every vertex link is a single cycle (walked explicitly) of length deg(v);
  * connected; V - E + F = 2  => triangulated sphere (and, being a simplicial
    complex with these properties, a maximal planar graph);
  * degree multiset, min degree, sp3 = max window count over {d..d+3}, T3, e;
  * components of the subgraph induced by degree-9 vertices;
  * exhaustive search for a P8-tube (any placement of rings R0,R1,R2).
"""
import json, sys
from collections import Counter, defaultdict

P8 = [("a0","a1","b0"),("a1","a2","b0"),("a2","a3","b0"),("a3","b0","b1"),("a3","a4","b1"),
      ("a4","b1","b2"),("a4","a5","b2"),("a5","b2","b3"),("a5","b3","b4"),("a5","b4","b5"),
      ("a5","b5","b6"),("a5","b6","b7"),("a5","a6","b7"),("a6","b7","b0"),("a6","a7","b0"),
      ("a0","a7","b0")]

def T3(n): return -(-(3*n+12)//4)

def check_sphere(faces):
    F = [tuple(f) for f in faces]
    assert all(len(set(f)) == 3 for f in F), "degenerate face"
    S = [frozenset(f) for f in F]
    assert len(set(S)) == len(S), "repeated face"
    V = sorted(set(x for f in F for x in f))
    n = len(V)
    assert V == list(range(n)), "labels not 0..n-1"
    ecount = Counter()
    for f in S:
        a, b, c = sorted(f)
        for e in ((a,b),(a,c),(b,c)): ecount[e] += 1
    assert all(v == 2 for v in ecount.values()), "edge not in exactly 2 faces"
    E = len(ecount)
    adj = defaultdict(set)
    for (a,b) in ecount: adj[a].add(b); adj[b].add(a)
    # links
    link = defaultdict(lambda: defaultdict(list))
    for f in S:
        a, b, c = tuple(f)
        for x, y, z in ((a,b,c),(b,a,c),(c,a,b)):
            link[x][y].append(z); link[x][z].append(y)
    for v in range(n):
        L = link[v]
        assert all(len(L[u]) == 2 for u in L), "link not 2-regular"
        start = next(iter(L)); prev, cur, steps = None, start, 0
        while True:
            nx = [w for w in L[cur] if w != prev]
            nxt = nx[0] if prev is not None else L[cur][0]
            prev, cur = cur, nxt; steps += 1
            if cur == start: break
            assert steps <= len(L)
        assert steps == len(L) == len(adj[v]), "link of %d not a single cycle" % v
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    assert len(seen) == n, "disconnected"
    assert n - E + len(S) == 2, "Euler"
    return n, adj, set(S)

def seqstr(deg):
    c = Counter(deg.values())
    return " ".join("%d^%d" % (d, c[d]) for d in sorted(c))

def sp3(deg):
    c = Counter(deg.values())
    return max(sum(c[d+i] for i in range(4)) for d in range(0, max(c)+1))

def clusters9(adj, deg):
    nine = {v for v in deg if deg[v] == 9}
    comps = []; seen = set()
    for v in sorted(nine):
        if v in seen: continue
        comp = {v}; st = [v]; seen.add(v)
        while st:
            x = st.pop()
            for y in adj[x]:
                if y in nine and y not in seen: seen.add(y); comp.add(y); st.append(y)
        comps.append(sorted(comp))
    return sorted(comps, key=len, reverse=True)

def tube_triples():
    T = []
    for (x,y,z) in P8:   # band P(R0,R1): a->A, b->B ; band P(R1,R2): a->B, b->C
        T.append(tuple(("A" if s[0]=="a" else "B") + s[1] for s in (x,y,z)))
        T.append(tuple(("B" if s[0]=="a" else "C") + s[1] for s in (x,y,z)))
    return T

def find_tubes(adj, faceset, limit=10**9):
    """All assignments of the 24 symbols A0..7,B0..7,C0..7 to distinct vertices with
    every triple of P8(A,B) u P8(B,C) a face.  Returns list of assignments."""
    T = tube_triples()
    third = defaultdict(list)   # edge -> list of third vertices
    for f in faceset:
        a, b, c = tuple(f)
        third[frozenset((a,b))].append(c); third[frozenset((a,c))].append(b); third[frozenset((b,c))].append(a)
    sols = []
    def extend(asg, used):
        # check fully assigned triples, find a triple with exactly 2 assigned
        best = None
        for t in T:
            k = [s for s in t if s in asg]
            if len(k) == 3:
                if frozenset(asg[s] for s in t) not in faceset: return
            elif len(k) == 2 and best is None:
                best = t
        if best is None:
            if len(asg) == 24: sols.append(dict(asg))
            else: raise RuntimeError("pattern not edge-connected")
            return
        x, y = [s for s in best if s in asg]; z = [s for s in best if s not in asg][0]
        for w in third.get(frozenset((asg[x], asg[y])), []):
            if w in used: continue
            asg[z] = w; used.add(w)
            extend(asg, used)
            del asg[z]; used.discard(w)
            if len(sols) >= limit: return
    # B0 and B1 are adjacent (triple a3 b0 b1); seed with every ordered edge
    for u in adj:
        for v in adj[u]:
            extend({"B0": u, "B1": v}, {u, v})
            if len(sols) >= limit: break
    return sols

def main():
    for path in sys.argv[1:]:
        d = json.load(open(path))
        n, adj, fs = check_sphere(d["faces"])
        deg = {v: len(adj[v]) for v in adj}
        s = sp3(deg); e = s - T3(n)
        cl = clusters9(adj, deg)
        tubes = find_tubes(adj, fs)
        ok_seq = (seqstr(deg) == d.get("seq"))
        msg = "%s n=%d seq=%s (file %s) mindeg=%d sp3=%d T3=%d e=%d file_excess=%s deg9_clusters=%s P8tubes=%d" % (
            path.split("/")[-1], n, seqstr(deg), "agrees" if ok_seq else "DISAGREES:" + str(d.get("seq")),
            min(deg.values()), s, T3(n), e, d.get("excess", "-"), [len(c) for c in cl], len(tubes))
        if "rings" in d:
            R0, R1, R2 = d["rings"]
            rec = {**{"A%d"%i: R0[i] for i in range(8)}, **{"B%d"%i: R1[i] for i in range(8)}, **{"C%d"%i: R2[i] for i in range(8)}}
            msg += " recorded_rings_are_a_tube=%s" % (rec in tubes)
        print(msg, flush=True)

if __name__ == "__main__":
    main()
