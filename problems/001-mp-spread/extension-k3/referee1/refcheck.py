"""Referee 1 (k=3) independent checker.  Written from scratch; does not import or copy checkwit3.py,
verifybase3.py or findtube.py.

For every data/witness3_n*.json and data/base3*.json:
  * the face list is a triangulation of the sphere: faces are 3-sets of distinct vertices, no repeated face,
    every edge lies in exactly two faces, the link of every vertex is one cycle, the graph is connected,
    V - E + F = 2;
  * recompute degrees, min degree, sp3 = max_d (n_d+...+n_{d+3}), T3 = ceil((3n+12)/4), e = sp3 - T3;
  * compare with Table 1 of paper-k3/main.tex (parsed from the .tex) and with the "seq" field of the file.
For base files additionally:
  * P8 as printed in the paper (typed in below by hand) is a valid band pattern (paper-k2 Def.), with
    u, d, lambda as printed;
  * the recorded rings are 24 distinct vertices and P8(R0,R1) u P8(R1,R2) are faces; the "pattern" field
    of the file equals P8;
  * G_t built from the definition (cut along R2, insert t bands) is a triangulation for t <= TMAX with
    degree multiset base + t*lambda, min degree 5 and sp3 = T3 + e.
Usage: python3 -I refcheck.py DATA_DIR TEX_FILE TMAX
"""
import sys, json, glob, os, re
from collections import Counter, defaultdict

DATA, TEX, TMAX = sys.argv[1], sys.argv[2], int(sys.argv[3])


def is_sphere(faces):
    """Return (ok, message, degree dict)."""
    fs = [tuple(f) for f in faces]
    for f in fs:
        if len(f) != 3 or len(set(f)) != 3:
            return False, 'bad face %r' % (f,), None
    sets = [frozenset(f) for f in fs]
    if len(set(sets)) != len(sets):
        return False, 'repeated face', None
    edge = Counter()
    link = defaultdict(list)
    for f in fs:
        a, b, c = f
        for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
            edge[frozenset((x, y))] += 1
            link[x].append((y, z))
    if any(v != 2 for v in edge.values()):
        return False, 'edge not in exactly two faces', None
    V = set(link)
    deg = {}
    for v, es in link.items():
        adj = defaultdict(list)
        for y, z in es:
            adj[y].append(z)
            adj[z].append(y)
        if any(len(l) != 2 for l in adj.values()):
            return False, 'link of %r not 2-regular' % v, None
        # walk the cycle
        start = next(iter(adj))
        prev, cur, seen = None, start, {start}
        while True:
            nxt = adj[cur][0] if adj[cur][0] != prev else adj[cur][1]
            if nxt == start:
                break
            if nxt in seen:
                return False, 'link walk error', None
            seen.add(nxt)
            prev, cur = cur, nxt
        if len(seen) != len(adj):
            return False, 'link of %r is not a single cycle' % v, None
        if len(adj) != len(es):
            return False, 'link size mismatch', None
        deg[v] = len(adj)
    # connectivity
    nb = defaultdict(set)
    for e in edge:
        x, y = tuple(e)
        nb[x].add(y)
        nb[y].add(x)
    st = [next(iter(V))]
    seen = {st[0]}
    while st:
        x = st.pop()
        for y in nb[x]:
            if y not in seen:
                seen.add(y)
                st.append(y)
    if seen != V:
        return False, 'not connected', None
    if len(V) - len(edge) + len(fs) != 2:
        return False, 'Euler characteristic != 2', None
    for v in V:
        if len(nb[v]) != deg[v]:
            return False, 'degree mismatch', None
    return True, 'ok', deg


def T3(n):
    return -(-(3 * n + 12) // 4)


def sp3(degs):
    c = Counter(degs)
    return max(sum(c[d + j] for j in range(4)) for d in range(min(c), max(c) + 1))


def seqstr(degs):
    c = Counter(degs)
    return ' '.join('%d^%d' % (d, c[d]) for d in sorted(c))


def parse_table1(tex):
    s = open(tex).read()
    i = s.index('label{tab:wit}')
    j = s.rindex('\\midrule', 0, i)
    k = s.index('\\bottomrule', j)
    body = s[j + len('\\midrule'):k]
    out = {}
    for row in body.split('\\\\'):
        cells = [c.strip() for c in row.split('&')]
        for q in range(0, len(cells) - 2, 3):
            nn, dg, e = cells[q:q + 3]
            if not nn:
                continue
            star = nn.endswith('*')
            nn = int(nn.rstrip('*'))
            parts = re.findall(r'(\d+)\^\{(\d+)\}', dg)
            out[nn] = (' '.join('%s^%s' % p for p in parts), int(e), star)
    return out


# ---------------- P8 typed in from paper-k3/main.tex lines 171-172 ----------------
P8_TXT = ('a0a1b0 a1a2b0 a2a3b0 a3b0b1 a3a4b1 a4b1b2 a4a5b2 a5b2b3 '
          'a5b3b4 a5b4b5 a5b5b6 a5b6b7 a5a6b7 a6b7b0 a6a7b0 a0a7b0')
M = 8


def parse_pat(txt):
    P = []
    for w in txt.split():
        P.append(frozenset((w[k], int(w[k + 1])) for k in (0, 2, 4)))
    return P


P8 = parse_pat(P8_TXT)


def check_pattern(P, m):
    msgs = []
    for t in P:
        a = sorted(i for s, i in t if s == 'a')
        b = sorted(i for s, i in t if s == 'b')
        ok = (len(a) == 2 and len(b) == 1 and (a[1] - a[0]) % m in (1, m - 1)) or \
             (len(a) == 1 and len(b) == 2 and (b[1] - b[0]) % m in (1, m - 1))
        if not ok:
            msgs.append('bad triple %r' % (t,))
    for s in 'ab':
        for i in range(m):
            pr = {(s, i), (s, (i + 1) % m)}
            cnt = sum(1 for t in P if pr <= t)
            if cnt != 1:
                msgs.append('pair %s%d%s%d in %d triples' % (s, i, s, (i + 1) % m, cnt))
    u, dd = [], []
    for s in 'ab':
        for i in range(m):
            v = (s, i)
            ed = [tuple(t - {v}) for t in P if v in t]
            adj = defaultdict(list)
            for x, y in ed:
                adj[x].append(y)
                adj[y].append(x)
            ends = [x for x in adj if len(adj[x]) == 1]
            want = {(s, (i - 1) % m), (s, (i + 1) % m)}
            # path: connected, all degrees <=2, two ends = want, |E| = |V|-1
            okp = set(ends) == want and all(len(l) <= 2 for l in adj.values()) and len(ed) == len(adj) - 1
            if okp:
                st, seen = [ends[0]], {ends[0]}
                while st:
                    x = st.pop()
                    for y in adj[x]:
                        if y not in seen:
                            seen.add(y)
                            st.append(y)
                okp = len(seen) == len(adj)
            if not okp:
                msgs.append('link of %s%d not a path %r' % (s, i, sorted(want)))
            other = 'b' if s == 'a' else 'a'
            k = len({x for x in adj if x[0] == other})
            (u if s == 'a' else dd).append(k)
    # u_P(i) = #j with a_i b_j in a triple, d_P(i) = #j with a_j b_i in a triple
    lam = [2 + dd[i] + u[i] for i in range(m)]
    return msgs, u, dd, lam


def band(P, R, S):
    return [frozenset(R[i] if s == 'a' else S[i] for s, i in t) for t in P]


def build_Gt(faces, rings, P, t):
    R0, R1, R2 = rings
    F = [frozenset(f) for f in faces]
    bands = set(band(P, R0, R1)) | set(band(P, R1, R2))
    caps = [f for f in F if f not in bands]
    nxt = max(max(f) for f in F) + 1
    Rs = [R0, R1, R2]
    for k in range(t):
        Rs.append(list(range(nxt, nxt + M)))
        nxt += M
    phi = {R2[i]: Rs[2 + t][i] for i in range(M)}
    Ft = [frozenset(phi.get(x, x) for x in f) for f in caps]
    for k in range(0, 2 + t):
        Ft += band(P, Rs[k], Rs[k + 1])
    return [tuple(f) for f in Ft]


def main():
    tab = parse_table1(TEX)
    print('Table 1 parsed: %d rows' % len(tab))
    bad = 0
    msgs, u, dd, lam = check_pattern(P8, M)
    print('P8 checks:', 'OK' if not msgs else msgs)
    print('  u =', u, ' d =', dd, ' lambda =', lam, ' #triples =', len(P8))
    if msgs or u != [1, 1, 1, 2, 2, 6, 2, 1] or dd != [6, 2, 2, 1, 1, 1, 1, 2] or lam != [9, 5, 5, 5, 5, 9, 5, 5]:
        print('  MISMATCH with paper'); bad += 1
    files = sorted(glob.glob(os.path.join(DATA, 'witness3_n*.json'))) + sorted(glob.glob(os.path.join(DATA, 'base3*.json')))
    seen_n = {}
    for fn in files:
        d = json.load(open(fn))
        ok, msg, deg = is_sphere(d['faces'])
        name = os.path.basename(fn)
        if not ok:
            print(name, 'NOT A SPHERE TRIANGULATION:', msg); bad += 1; continue
        n = len(deg)
        dv = list(deg.values())
        s = seqstr(dv)
        e = sp3(dv) - T3(n)
        line = '%-22s n=%2d mindeg=%d sp3=%d T3=%d e=%d  %s' % (name, n, min(dv), sp3(dv), T3(n), e, s)
        prob = []
        if min(dv) != 5: prob.append('min degree != 5')
        if sorted(set(d['faces'][0])) and set(deg) != set(range(n)): prob.append('labels not 0..n-1 (harmless)')
        fseq = ' '.join(sorted(d['seq'].split(), key=lambda x: int(x.split('^')[0])))
        norm = lambda q: ' '.join('%s^%s' % (a, b) for a, b in sorted((int(x.split('^')[0]), int(x.split('^')[1]) if '^' in x else 1) for x in q.split()))
        if norm(d['seq']) != s: prob.append('file seq %s differs' % d['seq'])
        if 'excess' in d and d['excess'] != e: prob.append('file excess %s differs' % d['excess'])
        if name.startswith('witness') or n in (47, 48, 51, 52, 53, 54, 58):
            if name.startswith('base3_n') and n in (55, 59, 61):
                pass
            elif n in tab:
                ts, te, star = tab[n]
                if ts != s: prob.append('Table 1 seq %s differs' % ts)
                if te != e: prob.append('Table 1 e=%d differs' % te)
                seen_n[n] = name
            else:
                prob.append('not in Table 1')
        if name.startswith('base3'):
            R = d['rings']
            Pfile = [frozenset((x[0], int(x[1])) for x in tr) for tr in d['pattern']]
            if set(Pfile) != set(P8) or len(Pfile) != len(P8): prob.append('file pattern != paper P8')
            if d.get('lambda') != lam: prob.append('file lambda differs')
            if len(R) != 3 or any(len(r) != M for r in R) or len(set(R[0] + R[1] + R[2])) != 3 * M:
                prob.append('rings not 24 distinct vertices')
            Fs = set(frozenset(f) for f in d['faces'])
            if not all(f in Fs for f in band(P8, R[0], R[1]) + band(P8, R[1], R[2])):
                prob.append('bands not faces')
            # cap faces meeting both R0 and R2 (paper remark)
            bands = set(band(P8, R[0], R[1])) | set(band(P8, R[1], R[2]))
            both = [f for f in Fs if f not in bands and f & set(R[0]) and f & set(R[2])]
            capR1 = [f for f in Fs if f not in bands and f & set(R[1])]
            if capR1: prob.append('cap face meets R1')
            base = Counter(dv)
            tok = 0
            for t in range(TMAX + 1):
                Ft = build_Gt(d['faces'], R, P8, t)
                ok2, m2, dg2 = is_sphere(Ft)
                if not ok2: prob.append('G_%d not sphere: %s' % (t, m2)); break
                c2 = Counter(dg2.values())
                want = base + Counter({x: t * y for x, y in Counter(lam).items()})
                n2 = len(dg2)
                if n2 != n + 8 * t or c2 != want or min(c2) != 5 or sp3(list(dg2.values())) - T3(n2) != e:
                    prob.append('G_%d wrong: n=%d sp3-T3=%d' % (t, n2, sp3(list(dg2.values())) - T3(n2))); break
                tok = t
            line += '  [tube ok; G_t ok t<=%d; caps meeting R0&R2: %d]' % (tok, len(both))
        print(line, ('  PROBLEMS: ' + '; '.join(prob)) if prob else '')
        bad += bool([p for p in prob if 'harmless' not in p])
    missing = sorted(set(tab) - set(seen_n))
    print('Table 1 rows without a checked file:', missing)
    if missing: bad += 1
    print('bad', bad)


main()
