"""(a) Mondello-Panov l1-distance d_1(theta-1, Z^p_odd) for p cone points of angle 2pi*11/5, brute force.
(b) Binary icosahedral group 2I: number of p-tuples from the class of trace 2cos(6pi/5) whose product is 1.
(c) Arithmetic of Remark rem:57(2): which p admit an orientation-preserving automorphism of prime order."""
import itertools, math
from fractions import Fraction as Fr
# (a)
for p in range(1, 10):
    v = [Fr(6, 5)] * p
    best = None
    for z in itertools.product(range(-1, 4), repeat=p):
        if sum(z) % 2 == 1:
            d = sum(abs(a - b) for a, b in zip(v, z))
            best = d if best is None or d < best else best
    print('p=%d  d_1 = %s  (p/5 = %s)' % (p, best, Fr(p, 5)))
# (b)
phi = (1 + 5 ** .5) / 2
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
def key(q): return tuple(round(x, 6) + 0.0 for x in q)
G = set()
for i in range(4):
    for s in (1, -1):
        q = [0, 0, 0, 0]; q[i] = s; G.add(key(q))
for s in itertools.product((.5, -.5), repeat=4): G.add(key(s))
base = (0, .5, .5 / phi, .5 * phi)
evens = [p for p in itertools.permutations(range(4)) if sum(1 for i in range(4) for j in range(i) if p[i] < p[j]) % 2 == 0]
for p in evens:
    for s in itertools.product((1, -1), repeat=4):
        G.add(key(tuple(s[k] * base[p[k]] for k in range(4))))
G = sorted(G)
print('|2I| =', len(G))
C = [g for g in G if abs(2 * g[0] - 2 * math.cos(6 * math.pi / 5)) < 1e-6]
print('class of trace 2cos(6pi/5): size', len(C))
cur = {key((1, 0, 0, 0)): 1}
one = key((1, 0, 0, 0))
for p in range(1, 10):
    nxt = {}
    for g, c in cur.items():
        for h in C:
            k = key(qmul(g, h)); nxt[k] = nxt.get(k, 0) + c
    cur = nxt
    print('p=%d: #(g_1..g_p in C, product = 1) = %d' % (p, cur.get(one, 0)))
# (c)
print('Remark rem:57(2): p (number of degree-11 vertices) for which a rotation of prime order q is not excluded')
for p in range(1, 16):
    ok = []
    if p % 2 == 0: ok.append(2)
    if p % 3 == 0: ok.append(3)
    if p % 5 == 0: ok.append(5)
    if p % 11 in (0, 1, 2): ok.append(11)
    print('  p=%2d: q in %s' % (p, ok))
# p=5: are all solutions coaxial (all five elements in one cyclic subgroup)?
sols = []
for t in itertools.product(C, repeat=4):
    g = (1, 0, 0, 0)
    for h in t: g = qmul(g, h)
    inv = key((g[0], -g[1], -g[2], -g[3]))
    if inv in set(C): sols.append(t + (inv,))
print('p=5 solutions:', len(sols), ' all of the form (g,g,g,g,g):', all(len(set(s)) == 1 for s in sols))
