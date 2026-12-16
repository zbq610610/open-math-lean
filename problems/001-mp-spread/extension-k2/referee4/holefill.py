"""Referee 4: a third, independently written exhaustive search for sphere triangulations with a prescribed
degree sequence ("hole filling").  Method (different from tri_seq/tri_init and from vgen.c):

  * Start: the closed wheel of a vertex v0 of a chosen degree D (default: the largest degree); the degrees of
    its D neighbours are branched over (all ordered assignments from the remaining multiset, up to rotation of
    the first neighbour's value only by trying every assignment -- no symmetry reduction).
  * The not-yet-filled part of the sphere is kept as a list of HOLES.  Each hole is a disc bounded by a simple
    cycle of placed vertices; every occurrence of a vertex on a hole carries the number r of edges that the
    vertex still has to receive INSIDE that hole.  A vertex on several holes has its remaining degree split
    between its occurrences (the split is branched over when it is created).
  * Step: take an occurrence a with smallest r (over all holes), let b be its successor on the hole, and branch
    over the third vertex c of the triangle on the hole side of the edge ab:
       - a new vertex, with any degree still available in the multiset (needs r_a, r_b >= 1);
       - any other occurrence c on the same hole (planarity: the triangle lies in the hole, so c is in its
         closure).  Edges ac, bc that are not hole edges are new: they need r >= 1 at both ends and must not
         already exist (simple graph).  The hole splits into two holes along ac and bc; a hole of length 2
         disappears and then its occurrences must have r = 0; c's remaining degree is split between the two
         new holes in every possible way.
  * A solution is reached when no hole is left and the multiset is used up.  Every solution is re-checked
    from its face list (each edge in two faces, links are single cycles, connected, V-E+F=2, degrees).

  Isomorphism classes are counted with a canonical code (BFS over darts, both orientations), to validate the
  program against OEIS A081621.

Usage:  python3 holefill.py seq n d:c ...            count labelled solutions and iso classes of one sequence
        python3 holefill.py census N1 N2             all min-degree-5 triangulations, n = N1..N2, class totals
        python3 holefill.py seq n d:c ... --start d  start from a vertex of degree d instead of the largest
"""
import sys
from collections import Counter, defaultdict
from itertools import product

sys.setrecursionlimit(10000)


def all_sequences(n):
    """degree multisets with min degree 5, n vertices, sum(6-d)=12"""
    out = []
    def rec(d, left, excess, cur):
        # vertices of degree >= d still to choose; excess = sum (d-6) over chosen degrees >= 7
        if d > n - 1:
            c5 = 12 + excess; c6 = left - c5
            if c5 >= 0 and c6 >= 0:
                s = dict(cur); s[5] = c5; s[6] = c6
                out.append({a: b for a, b in s.items() if b})
            return
        c = 0
        while c <= left and left - c >= 12 + excess + c * (d - 6):
            if c: cur[d] = c
            rec(d + 1, left - c, excess + c * (d - 6), cur)
            cur.pop(d, None); c += 1
    rec(7, n, 0, {})
    return out


class Search:
    def __init__(self, n, seq, start=None):
        self.n = n; self.seq = Counter(seq)
        assert sum(self.seq.values()) == n and sum(c * (6 - d) for d, c in self.seq.items()) == 12
        self.start = max(self.seq) if start is None else start
        self.solutions = []; self.nodes = 0

    def run(self):
        D = self.start
        rem = Counter(self.seq); rem[D] -= 1
        if rem[D] < 0: return
        # neighbours 1..D, degrees assigned in every way from the multiset
        vals = sorted(d for d in rem if rem[d] > 0)
        def assign(i, cur, rem):
            if i == D:
                self.begin(D, cur, rem); return
            for d in vals:
                if rem[d] > 0:
                    rem[d] -= 1; cur.append(d); assign(i + 1, cur, rem); cur.pop(); rem[d] += 1
        assign(0, [], rem)

    def begin(self, D, nbdeg, rem):
        self.target = [D] + list(nbdeg)
        self.adj = defaultdict(set)
        self.faces = []
        for i in range(D):
            a, b = 1 + i, 1 + (i + 1) % D
            self.faces.append((0, a, b))
            for x, y in ((0, a), (a, b)):
                self.adj[x].add(y); self.adj[y].add(x)
        # outer hole: cycle 1..D, each has degree 3 now
        hole = [[1 + i, self.target[1 + i] - 3] for i in range(D)]
        if any(r < 0 for _, r in hole): return
        self.rem = Counter(rem)
        self.nv = D + 1
        self.rec([hole])

    def rec(self, holes):
        self.nodes += 1
        if not holes:
            if self.nv == self.n and sum(self.rem.values()) == 0:
                self.solutions.append(list(self.faces))
            return
        # occurrence with smallest r
        best = None
        for hi, H in enumerate(holes):
            for i, (v, r) in enumerate(H):
                if best is None or r < best[0]: best = (r, hi, i)
        _, hi, i = best
        H = holes[hi]; others = holes[:hi] + holes[hi + 1:]
        L = len(H)
        a, ra = H[i]; b, rb = H[(i + 1) % L]
        # (1) new vertex c
        if ra >= 1 and rb >= 1 and self.nv < self.n:
            for d in sorted(self.rem):
                if self.rem[d] <= 0: continue
                c = self.nv
                self.rem[d] -= 1; self.nv += 1; self.target.append(d)
                self.faces.append((a, b, c)); self.adj[a].add(c); self.adj[c].add(a); self.adj[b].add(c); self.adj[c].add(b)
                NH = [list(x) for x in H]
                NH[i][1] = ra - 1; NH[(i + 1) % L][1] = rb - 1
                NH.insert(i + 1, [c, d - 2])
                self.rec(others + [NH])
                self.adj[a].discard(c); self.adj[b].discard(c); del self.adj[c]
                self.faces.pop(); self.target.pop(); self.nv -= 1; self.rem[d] += 1
        # (2) existing occurrence c = H[j]
        for k in range(2, L):            # j = i + k (mod L); k = L-1 means c is the predecessor of a
            j = (i + k) % L
            c, rc = H[j]
            ac_hole = (k == L - 1); bc_hole = (k == 2)
            need_a = 0 if ac_hole else 1; need_b = 0 if bc_hole else 1
            if ra < need_a or rb < need_b: continue
            if not ac_hole and c in self.adj[a]: continue
            if not bc_hole and c in self.adj[b]: continue
            rcl = rc - need_a - need_b
            if rcl < 0: continue
            # H1 = b ... c (forward from b to c), H2 = c ... a (forward from c to a)
            H1 = [list(H[(i + 1 + s) % L]) for s in range(k)]          # b .. c
            H2 = [list(H[(j + s) % L]) for s in range(L - k + 1)]      # c .. a
            H1[0][1] = rb - need_b
            H2[-1][1] = ra - need_a
            new_edges = []
            if not ac_hole: new_edges.append((a, c))
            if not bc_hole: new_edges.append((b, c))
            for x, y in new_edges: self.adj[x].add(y); self.adj[y].add(x)
            self.faces.append((a, b, c))
            for s1 in range(rcl + 1):
                s2 = rcl - s1
                H1c = [list(x) for x in H1]; H2c = [list(x) for x in H2]
                H1c[-1][1] = s1; H2c[0][1] = s2
                ok = True; nh = list(others)
                for Hc in (H1c, H2c):
                    if len(Hc) == 2:
                        if Hc[0][1] != 0 or Hc[1][1] != 0: ok = False
                    else:
                        nh.append(Hc)
                if ok: self.rec(nh)
            self.faces.pop()
            for x, y in new_edges: self.adj[x].discard(y); self.adj[y].discard(x)


def check_faces(F, seq):
    """independent re-check of a solution"""
    E = Counter(); link = defaultdict(list); V = set()
    for f in F:
        assert len(set(f)) == 3
        V |= set(f)
        for x in f:
            y, z = [w for w in f if w != x]
            link[x].append((y, z))
        for p in ((f[0], f[1]), (f[0], f[2]), (f[1], f[2])): E[frozenset(p)] += 1
    assert len(set(frozenset(f) for f in F)) == len(F)
    assert all(c == 2 for c in E.values())
    assert len(V) - len(E) + len(F) == 2
    deg = {}
    for x, ed in link.items():
        g = defaultdict(list)
        for y, z in ed: g[y].append(z); g[z].append(y)
        assert all(len(t) == 2 for t in g.values())
        s = next(iter(g)); prev, cur, k = None, s, 0
        while True:
            nx = g[cur][0] if g[cur][0] != prev else g[cur][1]
            prev, cur = cur, nx; k += 1
            if cur == s: break
        assert k == len(g)
        deg[x] = k
    # connected
    adj = defaultdict(set)
    for e in E:
        x, y = tuple(e); adj[x].add(y); adj[y].add(x)
    st = [next(iter(V))]; seen = set(st)
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    assert seen == V
    assert Counter(deg.values()) == Counter(seq)
    return True


def canon(F):
    """canonical code of the triangulation up to isomorphism (incl. reflection)"""
    # orient faces coherently
    F = [tuple(f) for f in F]
    owner = {}
    for idx, f in enumerate(F):
        for e in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])):
            owner.setdefault(frozenset(e), []).append(idx)
    ori = {0: F[0]}; st = [0]
    while st:
        i = st.pop(); f = ori[i]
        for x, y in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])):
            for j in owner[frozenset((x, y))]:
                if j in ori: continue
                g = F[j]; z = [w for w in g if w not in (x, y)][0]
                ori[j] = (y, x, z); st.append(j)
    # rotation: for oriented face (x,y,z): around x, after y comes z
    nxt = defaultdict(dict)
    for f in ori.values():
        x, y, z = f
        nxt[x][y] = z; nxt[y][z] = x; nxt[z][x] = y
    prv = {x: {z: y for y, z in d.items()} for x, d in nxt.items()}
    best = None
    for rot in (nxt, prv):
        for v in rot:
            for w in rot[v]:
                num = {v: 0}; order = [v]; first = {v: w}; code = []
                q = 0
                while q < len(order):
                    x = order[q]; q += 1
                    y = first[x]; d = len(rot[x]); code.append(d)
                    for _ in range(d):
                        if y not in num:
                            num[y] = len(order); order.append(y); first[y] = x
                        code.append(num[y]); y = rot[x][y]
                code = tuple(code)
                if best is None or code < best: best = code
    return best


def run_seq(n, seq, start=None):
    S = Search(n, seq, start); S.run()
    classes = set()
    for F in S.solutions:
        check_faces(F, seq); classes.add(canon(F))
    return len(S.solutions), len(classes), S.nodes


if __name__ == '__main__':
    args = sys.argv[1:]
    if args[0] == 'census':
        for n in range(int(args[1]), int(args[2]) + 1):
            tot = 0
            for s in all_sequences(n):
                lab, cl, nodes = run_seq(n, s)
                tot += cl
            print('n', n, 'sequences', len(all_sequences(n)), 'iso classes', tot, flush=True)
    else:
        start = None
        if '--start' in args:
            k = args.index('--start'); start = int(args[k + 1]); args = args[:k] + args[k + 2:]
        n = int(args[1]); seq = {int(a.split(':')[0]): int(a.split(':')[1]) for a in args[2:]}
        lab, cl, nodes = run_seq(n, seq, start)
        print('n', n, ' '.join('%d^%d' % x for x in sorted(seq.items())), 'start', start or max(seq),
              'labelled', lab, 'classes', cl, 'nodes', nodes, flush=True)
