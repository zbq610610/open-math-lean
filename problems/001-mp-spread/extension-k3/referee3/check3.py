#!/usr/bin/env python3
"""Referee 3 (fresh code, does not import any author or earlier-referee module).
- sphere(F): Lemma 4 of paper-k2 checks: faces distinct 3-sets, every edge in exactly two faces, every link a
  single cycle (walked), connected, V-E+F=2.  Returns degree dict.
- P8 is transcribed from the printed list in paper-k3/main.tex (and, separately, parsed from the TeX source).
- base files: rings carry P8 bands, 24 distinct ring vertices, cap faces meeting R1 / both R0,R2, and the family
  G_t built here from the definition (paper-k2 Sec.3): F_t = phi_t(C) u U_{k=0}^{1+t} P(R_k,R_{k+1}).
Usage: check3.py TMAX files..."""
import json, sys, re
from collections import Counter, defaultdict

def T3(n): return -(-(3*n+12)//4)
def sp3(degs):
    c = Counter(degs); return max(sum(c[d+j] for j in range(4)) for d in range(1, max(c)+1))

def sphere(F):
    F = [tuple(f) for f in F]
    S = [frozenset(f) for f in F]
    assert all(len(s) == 3 for s in S), "non-3-set"
    assert len(set(S)) == len(S), "repeated face"
    ecount = Counter()
    link = defaultdict(lambda: defaultdict(list))
    for s in S:
        a, b, c = sorted(s)
        for x, y, z in ((a, b, c), (a, c, b), (b, c, a)):
            ecount[frozenset((x, y))] += 1
            link[z][x].append(y); link[z][y].append(x)
    assert all(v == 2 for v in ecount.values()), "edge not in exactly 2 faces"
    deg = {}
    for v, L in link.items():
        assert all(len(nb) == 2 for nb in L.values()), "link vertex not of degree 2"
        start = next(iter(L)); prev, cur, cnt = None, start, 0
        while True:
            nxt = L[cur][0] if L[cur][0] != prev else L[cur][1]
            prev, cur = cur, nxt; cnt += 1
            if cur == start: break
            assert cnt <= len(L)
        assert cnt == len(L), "link not one cycle"
        deg[v] = len(L)
    V = set(deg); adj = defaultdict(set)
    for e in ecount:
        x, y = tuple(e); adj[x].add(y); adj[y].add(x)
    for v in V: assert len(adj[v]) == deg[v]
    seen = {min(V)}; st = [min(V)]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    assert seen == V, "disconnected"
    assert len(V) - len(ecount) + len(S) == 2, "Euler"
    return deg

# P8 typed by hand from the paper's printed display (Section 3)
P8_TXT = ("a0a1b0 a1a2b0 a2a3b0 a3b0b1 a3a4b1 a4b1b2 a4a5b2 a5b2b3 "
          "a5b3b4 a5b4b5 a5b5b6 a5b6b7 a5a6b7 a6b7b0 a6a7b0 a0a7b0")
def parse_pat(txt):
    out = []
    for w in txt.split():
        toks = re.findall(r'([ab])_?\{?(\d)\}?', w)
        assert len(toks) == 3, w
        out.append(frozenset((s, int(i)) for s, i in toks))
    return out
P8 = parse_pat(P8_TXT)

def pattern_props(P, m=8):
    assert len(P) == len(set(P)) == 2*m
    for t in P:
        A = sorted(i for s, i in t if s == 'a'); B = sorted(i for s, i in t if s == 'b')
        assert (len(A) == 2 and (A[1]-A[0]) % m in (1, m-1) and len(B) == 1) or \
               (len(B) == 2 and (B[1]-B[0]) % m in (1, m-1) and len(A) == 1), t
    for s in 'ab':
        for i in range(m):
            pr = frozenset(((s, i), (s, (i+1) % m)))
            assert sum(1 for t in P if pr <= t) == 1
            # link of s_i is a path from s_{i-1} to s_{i+1}
            L = defaultdict(list)
            for t in P:
                if (s, i) in t:
                    x, y = sorted(t - {(s, i)}); L[x].append(y); L[y].append(x)
            ends = [x for x in L if len(L[x]) == 1]
            assert sorted(ends) == sorted([(s, (i-1) % m), (s, (i+1) % m)]), (s, i, ends)
            assert all(len(L[x]) <= 2 for x in L)
            # connected path
            seen = {ends[0]}; st = [ends[0]]
            while st:
                x = st.pop()
                for y in L[x]:
                    if y not in seen: seen.add(y); st.append(y)
            assert seen == set(L)
    u = [len({j for t in P for (s, j) in t if s == 'b' and ('a', i) in t}) for i in range(m)]
    d = [len({j for t in P for (s, j) in t if s == 'a' and ('b', i) in t}) for i in range(m)]
    return u, d, [2+u[i]+d[i] for i in range(m)]

def band(P, R, S):
    return [frozenset((R if s == 'a' else S)[i] for s, i in t) for t in P]

def family(F, rings, P, t):
    R0, R1, R2 = rings
    Fs = {frozenset(f) for f in F}
    bands = set(band(P, R0, R1)) | set(band(P, R1, R2))
    assert bands <= Fs and len(bands) == 32
    C = Fs - bands
    if t == 0: return [tuple(f) for f in Fs]
    nxt = max(max(f) for f in F) + 1
    R = [R0, R1, R2]
    for k in range(t):
        R.append(list(range(nxt, nxt+8))); nxt += 8
    phi = {R2[i]: R[2+t][i] for i in range(8)}
    Ft = [tuple(phi.get(x, x) for x in f) for f in C]
    for k in range(0, 2+t):
        Ft += [tuple(f) for f in band(P, R[k], R[k+1])]
    return Ft

def main():
    TMAX = int(sys.argv[1])
    u, d, lam = pattern_props(P8)
    print("P8 (typed from paper): u =", u, "d =", d, "lambda =", lam)
    # cross-check against the TeX source
    tex = open('/home/user/open-math-lean/problems/001-mp-spread/paper-k3/main.tex').read()
    blk = tex[tex.index('P_8=\\{'):]; blk = blk[:blk.index('\\}.')]
    Ptex = [frozenset((s, int(i)) for s, i in re.findall(r'([ab])_(\d)', w)) for w in re.split(r',\s*|\\\\\s*&', blk[6:]) if w.strip(' \\&')]
    Ptex = [p for p in Ptex if p]
    print("P8 parsed from TeX equals typed P8:", set(Ptex) == set(P8), len(Ptex))
    for fn in sys.argv[2:]:
        D = json.load(open(fn)); F = D['faces']
        deg = sphere(F); n = len(deg); c = Counter(deg.values())
        seq = ' '.join('%d^%d' % (k, c[k]) for k in sorted(c))
        line = f"{fn.split('/')[-1]}: n={n} seq={seq} (file: {D.get('seq')}) min={min(c)} sp3={sp3(deg.values())} T3={T3(n)} e={sp3(deg.values())-T3(n)}"
        if 'rings' in D:
            R0, R1, R2 = D['rings']
            filepat = [frozenset((s, int(i)) for s, i in t) for t in D['pattern']]
            Fs = {frozenset(f) for f in F}
            bands = set(band(P8, R0, R1)) | set(band(P8, R1, R2))
            C = Fs - bands
            line += f"\n   file pattern == printed P8: {set(filepat)==set(P8)}; lambda field == {D.get('lambda')==lam}; bands are faces: {bands <= Fs}; 24 distinct ring vtx: {len(set(R0+R1+R2))==24}"
            line += f"; cap faces meeting R1: {sum(1 for f in C if f & set(R1))}; cap faces meeting R0 and R2: {sum(1 for f in C if f & set(R0) and f & set(R2))}"
            base = Counter(deg.values()); okall = True
            for t in range(TMAX+1):
                dt = sphere(family(F, D['rings'], P8, t)); nt = len(dt); ct = Counter(dt.values())
                exp = base + Counter({x: t*y for x, y in Counter(lam).items()})
                ok = (nt == n+8*t and ct == exp and min(ct) >= 5 and sp3(dt.values()) == T3(nt)+D.get('excess', 0))
                if not ok:
                    okall = False; line += f"\n   G_{t} FAIL n={nt} {sorted(ct.items())} sp3={sp3(dt.values())} T3={T3(nt)}"
            line += f"\n   G_t for t<=%d: {'all ok' if okall else 'FAIL'}" % TMAX
        print(line, flush=True)

if __name__ == '__main__':
    main()
