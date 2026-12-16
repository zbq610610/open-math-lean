#!/usr/bin/env python3
"""Referee 2: vgen-style canonical code (BFS over rotation system, min over roots, first neighbours and both
orientations) of a face-list JSON; compared with the codes printed by `vgen -c`.
Usage: python3 canon2.py file.json [codes.txt]"""
import json, sys
from collections import defaultdict
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from check2 import check_sphere

def orient(faces):
    faces = [tuple(f) for f in faces]
    edge_faces = defaultdict(list)
    for i, f in enumerate(faces):
        for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])): edge_faces[frozenset((a, b))].append(i)
    ori = {0: faces[0]}; st = [0]
    while st:
        i = st.pop(); a, b, c = ori[i]
        for x, y in ((a, b), (b, c), (c, a)):
            for j in edge_faces[frozenset((x, y))]:
                if j in ori: continue
                f = faces[j]; z = [v for v in f if v not in (x, y)][0]
                ori[j] = (y, x, z)   # neighbour must traverse the shared edge in reverse
                st.append(j)
    used = {}
    for (a, b, c) in ori.values():
        for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
            assert (x, y) not in used; used[(x, y)] = z
    return used

def canon(faces):
    n, adj, _ = check_sphere(faces)
    used = orient(faces)
    best = None
    for r in range(n):
        for f in adj[r]:
            for d in (0, 1):
                lab = {r: 0}; first = {r: f}; q = [r]; code = []; qh = 0
                while qh < len(q):
                    u = q[qh]; qh += 1; st = first[u]; x = st
                    while True:
                        if x not in lab: lab[x] = len(lab); first[x] = u; q.append(x)
                        code.append(lab[x])
                        x = used[(u, x)] if d else used[(x, u)]
                        if x == st: break
                    code.append(99)
                if best is None or code < best: best = code
    return "".join("." if v == 99 else chr(65 + v) for v in best)

if __name__ == "__main__":
    c = canon(json.load(open(sys.argv[1]))["faces"])
    print(c)
    if len(sys.argv) > 2:
        codes = {l.strip() for l in open(sys.argv[2]) if not l.startswith("RESULT")}
        print("distinct codes in file:", len(codes), "; witness code among them:", c in codes)
