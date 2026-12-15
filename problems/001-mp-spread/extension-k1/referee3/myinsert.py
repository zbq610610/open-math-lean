import sys; sys.path.insert(0,'/tmp/referee3/mine')
from sphere import *
from collections import Counter, defaultdict

def prepare(tris, m, R0, R1, R2):
    U = [frozenset(t) for t in tris]
    deg = verify(tris)
    n = len(deg)
    S0, S1, S2 = set(R0), set(R1), set(R2)
    assert len(S0|S1|S2) == 3*m, 'rings not disjoint'
    E = set()
    for t in U:
        a,b,c = sorted(t); E |= {(a,b),(a,c),(b,c)}
    def has(x,y): return (min(x,y),max(x,y)) in E
    for R in (R0,R1,R2):
        assert all(has(R[i],R[(i+1)%m]) for i in range(m)), 'ring not a cycle'
    chords = [(R1[i],R1[j]) for i in range(m) for j in range(i+2,m) if not (i==0 and j==m-1) and has(R1[i],R1[j])]
    assert not chords, ('R1 has chords', chords)
    B01 = [t for t in U if t <= S0|S1 and t & S0 and t & S1]
    B12 = [t for t in U if t <= S1|S2 and t & S1 and t & S2]
    assert len(B01) == 2*m and len(B12) == 2*m, (len(B01), len(B12))
    phi = {R0[i]: R1[i] for i in range(m)}; phi.update({R1[i]: R2[i] for i in range(m)})
    same = set(frozenset(phi[x] for x in t) for t in B01) == set(B12)
    # components of G - R1
    nbr = defaultdict(set)
    for a,b in E: nbr[a].add(b); nbr[b].add(a)
    comp = {}; ncomp = 0
    for s in range(n):
        if s in S1 or s in comp: continue
        comp[s] = ncomp; st=[s]
        while st:
            x = st.pop()
            for y in nbr[x]:
                if y not in S1 and y not in comp: comp[y]=ncomp; st.append(y)
        ncomp += 1
    c0 = {comp[x] for x in R0}; c2 = {comp[x] for x in R2}
    assert ncomp == 2 and c0 != c2 and len(c0)==1 and len(c2)==1, ('separation', ncomp, c0, c2)
    up = c2.pop()
    upper, lower = [], []
    for t in U:
        cs = {comp[x] for x in t if x not in S1}
        assert len(cs) == 1, 'face entirely on R1 or straddling'
        (upper if cs.pop()==up else lower).append(t)
    return dict(n=n, deg=deg, B01=B01, same=same, upper=upper, lower=lower)

def insert(P, m, R0, R1, t):
    n = P['n']; faces = [tuple(f) for f in P['lower']]
    rings = [list(R1)] + [list(range(n+m*k, n+m*(k+1))) for k in range(t)]
    for k in range(1, t+1):
        psi = {R0[i]: rings[k-1][i] for i in range(m)}
        psi.update({R1[i]: rings[k][i] for i in range(m)})
        faces += [tuple(psi[x] for x in f) for f in P['B01']]
    ren = {R1[i]: rings[t][i] for i in range(m)}
    faces += [tuple(ren.get(x,x) for x in f) for f in P['upper']]
    return faces

if __name__ == '__main__':
    path, m, T_max = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    tris, _ = load(path)
    R0, R1, R2 = list(range(m)), list(range(m,2*m)), list(range(2*m,3*m))
    if len(sys.argv) > 4:   # ring-4 bases from k1family use R0=0..3,R1=4..7,R2=8..11 too
        pass
    P = prepare(tris, m, R0, R1, R2)
    bdeg = Counter()
    # degree contribution of the band type: dn(i)+up(i)+2 for ring vertex i
    print(path.split('/')[-1], 'n0=', P['n'], 'band B12 == shift(B01):', P['same'], 'lower faces', len(P['lower']), 'upper', len(P['upper']))
    base = Counter(P['deg'])
    newdeg_expected = None
    for t in range(1, T_max+1):
        G = insert(P, m, R0, R1, t)
        deg = verify(G)
        n = len(deg); c = Counter(deg)
        add = c - base
        assert not (base - c), 'lost degrees'
        if newdeg_expected is None: newdeg_expected = add
        assert all(add[d] == t*newdeg_expected[d] for d in set(add)|set(newdeg_expected)), ('not additive', t, add)
        s = sp1(deg)
        if t <= 3 or t == T_max or s != T(n):
            print('  t=%d n=%d deg=%s sp1=%d T(n)=%d %s' % (t, n, dict(sorted(c.items())), s, T(n), 'OK' if s==T(n) else 'MISMATCH'))
        pass
    print('  per-band degree increment:', dict(newdeg_expected), ' all t=1..%d verified' % T_max)
