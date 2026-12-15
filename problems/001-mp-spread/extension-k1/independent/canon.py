import sys
from collections import defaultdict

def parse(line):
    return [tuple(map(int, t.split(','))) for t in line.split()]

def rotation(tris):
    # orient triangles consistently, then build rotation: for vertex v, succ[v][u] = next neighbour
    # oriented triangle (a,b,c) gives at a: b->c
    tris = [list(t) for t in tris]
    edge_owner = defaultdict(list)
    for i, t in enumerate(tris):
        for k in range(3):
            edge_owner[frozenset((t[k], t[(k+1) % 3]))].append(i)
    oriented = [None]*len(tris)
    oriented[0] = tuple(tris[0])
    stack = [0]
    while stack:
        i = stack.pop()
        a, b, c = oriented[i]
        for (x, y) in ((a, b), (b, c), (c, a)):
            for j in edge_owner[frozenset((x, y))]:
                if j == i: continue
                t = tris[j]
                z = [u for u in t if u != x and u != y][0]
                want = (y, x, z)  # opposite direction of shared edge
                if oriented[j] is None:
                    oriented[j] = want; stack.append(j)
                else:
                    o = oriented[j]
                    rots = {o, (o[1], o[2], o[0]), (o[2], o[0], o[1])}
                    assert want in rots, "non-orientable"
    succ = defaultdict(dict)
    for a, b, c in oriented:
        succ[a][b] = c; succ[b][c] = a; succ[c][a] = b
    return succ

def code_from(succ, u0, v0, mirror):
    # BFS canonical code (standard for planar embedded graphs)
    if mirror:
        s2 = defaultdict(dict)
        for a in succ:
            for b, c in succ[a].items():
                s2[a][c] = b
        succ = s2
    num = {u0: 0}; order = [u0]; first = {u0: v0}
    code = []
    i = 0
    while i < len(order):
        u = order[i]; start = first[u]; w = start
        while True:
            if w not in num:
                num[w] = len(order); order.append(w); first[w] = u
            code.append(num[w])
            w = succ[u][w]
            if w == start: break
        code.append(-1)
        i += 1
    return tuple(code)

def canon(tris):
    succ = rotation(tris)
    best = None
    for u in succ:
        for v in succ[u]:
            for m in (0, 1):
                c = code_from(succ, u, v, m)
                if best is None or c < best: best = c
    return best

if __name__ == '__main__':
    seen = {}
    for line in open(sys.argv[1]):
        if line.strip():
            t = parse(line)
            c = canon(t)
            seen.setdefault(c, t)
    print(sys.argv[1], 'iso classes:', len(seen))
    if len(sys.argv) > 2:
        for c, t in seen.items():
            deg = defaultdict(set)
            for a, b, cc in t:
                deg[a] |= {b, cc}; deg[b] |= {a, cc}; deg[cc] |= {a, b}
            print(sorted(len(s) for s in deg.values()))
