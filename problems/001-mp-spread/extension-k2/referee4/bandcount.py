"""Referee 4: count band patterns of length m directly from the definition in paper-k2 (Definition before
Lemma 4), without using bandpatterns.py for the enumeration.  A pattern is determined by
  f(i) = the j with a_i a_{i+1} b_j in P   and   g(j) = the i with a_i b_j b_{j+1} in P
(each ring pair lies in exactly one triple).  We enumerate f in full and, for each a_i, the arc of the b-cycle
that must form the b-part of the link of a_i, then check every condition of the definition explicitly.
Output: number of patterns, split by whether every a-link uses the forward (j increasing) arc
('same direction'), the backward arc ('opposite'), or a mixture; and how many have a given lambda multiset.
Also compares the same-direction ones with bandpatterns.patterns(m).
Usage: python3 bandcount.py m [5,5,5,5,8,8]"""
import sys, itertools, os
from collections import Counter, defaultdict

m = int(sys.argv[1])
tgt = Counter(map(int, sys.argv[2].split(','))) if len(sys.argv) > 2 else None


def is_path(edges, s, t):
    adj = defaultdict(list)
    for x, y in edges: adj[x].append(y); adj[y].append(x)
    if s == t or s not in adj or t not in adj: return False
    if any(len(v) > 2 for v in adj.values()): return False
    if len(adj[s]) != 1 or len(adj[t]) != 1: return False
    if len(adj) != len(edges) + 1: return False
    prev, cur, k = None, s, 0
    while cur != t:
        nx = [y for y in adj[cur] if y != prev]
        if not nx: return False
        prev, cur = cur, nx[0]; k += 1
    return k == len(edges)


def check(P):
    """all conditions of the definition, returns lambda vector or None"""
    P = set(P)
    if len(P) != 2 * m: return None
    for i in range(m):
        if sum(1 for t in P if ('a', i) in t and ('a', (i + 1) % m) in t) != 1: return None
        if sum(1 for t in P if ('b', i) in t and ('b', (i + 1) % m) in t) != 1: return None
    for c in 'ab':
        for v in range(m):
            x = (c, v)
            ed = [tuple(sorted(t - {x})) for t in P if x in t]
            if not is_path(ed, (c, (v - 1) % m), (c, (v + 1) % m)): return None
    u = [len({j for t in P for (cc, j) in t if cc == 'b' and ('a', i) in t}) for i in range(m)]
    d = [len({i for t in P for (cc, i) in t if cc == 'a' and ('b', j) in t}) for j in range(m)]
    return tuple(2 + d[i] + u[i] for i in range(m))


found = {}
for f in itertools.product(range(m), repeat=m):
    # arc choices for the b-part of link(a_i): from b_{f(i-1)} to b_{f(i)}
    choices = []
    for i in range(m):
        s, t = f[(i - 1) % m], f[i]
        if s == t: choices.append([()]); continue
        fw = tuple((s + k) % m for k in range((t - s) % m))      # b-edges b_j b_{j+1}, j = s..t-1
        bw = tuple((t + k) % m for k in range((s - t) % m))      # j = t..s-1 (edges traversed backwards)
        choices.append([('F', fw), ('B', bw)])
    for ch in itertools.product(*choices):
        used = Counter(j for c in ch if c for j in c[1])
        if len(used) != m or any(v != 1 for v in used.values()): continue
        P = [frozenset({('a', i), ('a', (i + 1) % m), ('b', f[i])}) for i in range(m)]
        for i, c in enumerate(ch):
            if c:
                for j in c[1]: P.append(frozenset({('a', i), ('b', j), ('b', (j + 1) % m)}))
        lam = check(P)
        if lam is None: continue
        dirs = {c[0] for c in ch if c}
        kind = 'same' if dirs == {'F'} else 'opposite' if dirs == {'B'} else 'mixed'
        found[frozenset(P)] = (lam, kind)

tot = Counter(k for _, k in found.values())
print('m', m, 'patterns (definition)', len(found), dict(tot))
if tgt:
    sel = {P: v for P, v in found.items() if Counter(v[0]) == tgt}
    print('with lambda multiset', sorted(tgt.elements()), ':', len(sel), dict(Counter(k for _, k in sel.values())))
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    from bandpatterns import patterns
    bp = {P: lam for P, lam in patterns(m).items() if Counter(lam) == tgt}
    same = {P for P, v in sel.items() if v[1] == 'same'}
    print('bandpatterns.py gives', len(bp), '; equal to the same-direction set:', set(bp) == same)
    P6 = ['a0a1b0', 'a1a2b0', 'a2b0b1', 'a2a3b1', 'a3b1b2', 'a3b2b3', 'a3a4b3', 'a4a5b3', 'a5b3b4', 'a0a5b4', 'a0b4b5', 'a0b0b5']
    if m == 6:
        P6s = frozenset(frozenset((w[k], int(w[k + 1])) for k in (0, 2, 4)) for w in P6)
        print('P6 (as printed) satisfies the definition:', P6s in found, found.get(P6s))
