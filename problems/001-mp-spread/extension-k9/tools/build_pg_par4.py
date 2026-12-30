"""Parallel, low-memory pattern graph for lib_k (KWIN=k), same output format as build_pg_lean.py:
(P, UD, E, oncyc) with P = the band patterns of ring length m = k+1 that lie on a directed cycle of the pattern
graph.  Two savings over build_pg_lean.py:
  * only words whose first letter is A are read (every pattern has exactly one reading that starts with the
    triangle on the ring edge a_0a_1, so no deduplication is needed);
  * a pattern can lie on a cycle only if it has an arc out (2+d(i)+u'(i) in {5,b}, so d(i) <= 3 except at one i)
    and an arc in (u(i) <= 3 except at one i); only such patterns are kept in pass 1.
build_pg_par4: as build_pg_par3, but the words are generated with at most one long run of each letter
(see words()), so that the patterns that cannot pass candidate() are never built.
build_pg_par3: candidate classes kept as packed bytes, then trimmed (drop classes without an arc out or in, repeat)
before the strongly connected components are computed.
Usage: python3 build_pg_par4.py k out.pkl [workers]   (prints counts; with k = 8, 9 it reproduces pg8/pg9)"""
import sys, itertools, pickle
from collections import Counter, defaultdict
from multiprocessing import Pool
k = int(sys.argv[1]); m = k + 1; b = k + 6
W = int(sys.argv[3]) if len(sys.argv) > 3 else 4

def words():
    """words of length 2m with m letters A, first letter A, such that at most one cyclic run of A's and at most one
    cyclic run of B's has length >= 2.  A run of r letters B between two consecutive A's gives the vertex a_i
    exactly r+1 cross edges, so u(i) > 2 iff r >= 2 (and the same for d with the letters exchanged); hence these
    are exactly the words whose patterns can pass candidate().  The search prunes as soon as two completed runs of
    the same letter, other than the first run of the word (which may merge cyclically with the last), are long."""
    n = 2 * m
    def final_ok(w):
        s = ''.join(w); i0 = 0
        while i0 < n and s[i0] == s[0]: i0 += 1
        if i0 == n: return False
        t = s[i0:] + s[:i0]
        runs = []; cur = t[0]; c = 0
        for ch in t:
            if ch == cur: c += 1
            else: runs.append((cur, c)); cur = ch; c = 1
        runs.append((cur, c))
        return sum(1 for x, c in runs if x == 'A' and c >= 2) <= 1 and sum(1 for x, c in runs if x == 'B' and c >= 2) <= 1
    def rec(w, na, nb, longA, longB, first_done):
        # longA/longB: completed long runs that are not the first run of the word
        if len(w) == n:
            if final_ok(w): yield list(w)
            return
        for ch in 'AB':
            if ch == 'A' and na == m: continue
            if ch == 'B' and nb == m: continue
            la, lb, fd = longA, longB, first_done
            if w and ch != w[-1]:
                # the run of w[-1] ends here
                L = 1; k2 = len(w) - 1
                while k2 > 0 and w[k2 - 1] == w[-1]: k2 -= 1; L += 1
                if fd:
                    if L >= 2:
                        if w[-1] == 'A': la += 1
                        else: lb += 1
                else:
                    fd = True
                if la > 1 or lb > 1: continue
            w.append(ch)
            yield from rec(w, na + (ch == 'A'), nb + (ch == 'B'), la, lb, fd)
            w.pop()
    yield from rec(['A'], 1, 0, 0, 0, False)

def readings(part):
    """patterns from words with a letter A at position 0, the word index taken mod W."""
    idx = -1
    for w in words():
        idx += 1
        if idx % W != part: continue
        for off in range(m):
            i = 0; j = off; P = []
            for s in w:
                if s == 'A': P.append(frozenset((('a', i % m), ('a', (i + 1) % m), ('b', j % m)))); i += 1
                else: P.append(frozenset((('a', i % m), ('b', j % m), ('b', (j + 1) % m)))); j += 1
            if len(set(P)) != 2 * m: continue
            ok = True
            for c in 'ab':
                for v in range(m):
                    x = (c, v); edges = [tuple(t - {x}) for t in P if x in t]
                    adj = {}
                    for p, q in edges: adj.setdefault(p, []).append(q); adj.setdefault(q, []).append(p)
                    ends = sorted(u for u in adj if len(adj[u]) == 1)
                    want = sorted([(c, (v - 1) % m), (c, (v + 1) % m)])
                    if ends != want or any(len(a) > 2 for a in adj.values()) or len(adj) != len(edges) + 1:
                        ok = False; break
                if not ok: break
            if ok: yield frozenset(P)

def ud(key):
    pairs = set()
    for tr in key:
        for p in tr:
            for q in tr:
                if p[0] == 'a' and q[0] == 'b': pairs.add((p[1], q[1]))
    return (tuple(sum(1 for (i, j) in pairs if i == v) for v in range(m)),
            tuple(sum(1 for (i, j) in pairs if j == v) for v in range(m)))

def candidate(u, d):
    # an arc out of K forces d(i) = 3 - u'(i) <= 2 at all indices but one, an arc into K forces u(i) <= 2 likewise
    return sum(1 for x in d if x > 2) <= 1 and sum(1 for x in u if x > 2) <= 1

def pass1(part):
    n = 0; keep = set()
    for K in readings(part):
        n += 1
        u, d = ud(K)
        if candidate(u, d): keep.add(bytes(u + d))
    return n, keep

ONCLS = None
def pass2(part):
    out = []
    for K in readings(part):
        u, d = ud(K)
        if candidate(u, d) and (u, d) in ONCLS: out.append(K)
    return out

def succ(d, byu):
    for big in range(m):
        ch = tuple((b - 2 - a) if t == big else (3 - a) for t, a in enumerate(d))
        if min(ch) >= 0: yield from byu.get(ch, ())

if __name__ == '__main__':
    with Pool(W) as pool: res = pool.map(pass1, range(W))
    npat = sum(r[0] for r in res); C = set()
    for r in res: C |= r[1]
    del res
    print('patterns', npat, 'candidate classes', len(C), flush=True)
    def outs(bb, Uset):
        d = bb[m:]
        for big in range(m):
            vals = []
            for t, a in enumerate(d):
                v = (b - 2 - a) if t == big else (3 - a)
                if v < 0: break
                vals.append(v)
            else:
                ch = bytes(vals)
                if ch in Uset: yield ch
    while True:
        n0 = len(C)
        Uset = set(bb[:m] for bb in C)
        C = set(bb for bb in C if any(True for _ in outs(bb, Uset)))
        Uset = set(bb[:m] for bb in C)
        Tg = set()
        for bb in C:
            for ch in outs(bb, Uset): Tg.add(ch)
        C = set(bb for bb in C if bb[:m] in Tg)
        print('trim', n0, '->', len(C), flush=True)
        if len(C) == n0: break
    classes = sorted((tuple(bb[:m]), tuple(bb[m:])) for bb in C); del C
    byu = defaultdict(list)
    for i, (u, d) in enumerate(classes): byu[u].append(i)
    CE = {i: sorted(set(succ(d, byu))) for i, (u, d) in enumerate(classes)}
    index = {}; low = {}; onst = set(); st = []; comp = {}; cnt = 0; ncomp = 0
    for s in range(len(classes)):
        if s in index: continue
        work = [(s, iter(CE[s]))]; index[s] = low[s] = cnt; cnt += 1; st.append(s); onst.add(s)
        while work:
            v, it = work[-1]; adv = False
            for w in it:
                if w not in index:
                    index[w] = low[w] = cnt; cnt += 1; st.append(w); onst.add(w); work.append((w, iter(CE[w]))); adv = True; break
                elif w in onst: low[v] = min(low[v], index[w])
            if adv: continue
            work.pop()
            if work: low[work[-1][0]] = min(low[work[-1][0]], low[v])
            if low[v] == index[v]:
                while True:
                    w = st.pop(); onst.discard(w); comp[w] = ncomp
                    if w == v: break
                ncomp += 1
    size = Counter(comp.values())
    oncls = set(i for i in comp if size[comp[i]] > 1 or i in CE[i])
    loops = sum(1 for i in oncls if i in CE[i])
    print('class arcs', sum(map(len, CE.values())), 'classes on cycles', len(oncls), 'with a loop', loops, flush=True)
    ONCLS = set(classes[i] for i in oncls)
    with Pool(W) as pool: res = pool.map(pass2, range(W))
    P = [K for r in res for K in r]
    UD = [ud(K) for K in P]
    pbyu = defaultdict(list)
    for i, (u, d) in enumerate(UD): pbyu[u].append(i)
    E = defaultdict(set)
    for i, (u, d) in enumerate(UD):
        for j in succ(d, pbyu): E[i].add(j)
    print('patterns kept', len(P), 'edges', sum(map(len, E.values())), flush=True)
    pickle.dump((P, UD, dict(E), list(range(len(P)))), open(sys.argv[2], 'wb'))
