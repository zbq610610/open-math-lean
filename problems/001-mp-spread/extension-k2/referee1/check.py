#!/usr/bin/env python3
"""referee1: independent checker for witness / base files and for the tube families.

check.py files...        check each JSON file (faces; for base files also rings/pattern/tubes t=0..TMAX)
"""
import json, sys, os, re
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seqs import T

TMAX = int(os.environ.get("TMAX", "20"))


def check_triangulation(faces):
    """faces: iterable of 3-sets. Returns (ok, msg, degree Counter by vertex)."""
    F = [frozenset(f) for f in faces]
    if any(len(f) != 3 for f in F):
        return False, "a face does not have 3 distinct vertices", None
    if len(set(F)) != len(F):
        return False, "repeated face", None
    V = set().union(*F)
    edge_faces = Counter()
    link = defaultdict(lambda: defaultdict(set))
    for f in F:
        a, b, c = sorted(f)
        for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
            edge_faces[frozenset((x, y))] += 1
            link[z][x].add(y)
            link[z][y].add(x)
    if any(k != 2 for k in edge_faces.values()):
        return False, "some edge not in exactly two faces", None
    deg = {}
    for v in V:
        L = link[v]
        if any(len(s) != 2 for s in L.values()):
            return False, f"link of {v} not 2-regular", None
        # connected?
        start = next(iter(L))
        seen = {start}
        st = [start]
        while st:
            x = st.pop()
            for y in L[x]:
                if y not in seen:
                    seen.add(y); st.append(y)
        if len(seen) != len(L):
            return False, f"link of {v} is not a single cycle", None
        deg[v] = len(L)
    # connectivity of graph
    adj = defaultdict(set)
    for e in edge_faces:
        x, y = tuple(e)
        adj[x].add(y); adj[y].add(x)
    start = next(iter(V)); seen = {start}; st = [start]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y); st.append(y)
    if len(seen) != len(V):
        return False, "graph disconnected", None
    chi = len(V) - len(edge_faces) + len(F)
    if chi != 2:
        return False, f"Euler characteristic {chi}", None
    return True, "ok", deg


def sp2_of(degs):
    cnt = Counter(degs.values())
    return max(sum(cnt.get(d + i, 0) for i in range(3)) for d in range(min(cnt), max(cnt) + 1)), cnt


def seqstr(cnt):
    return " ".join(f"{d}^{c}" for d, c in sorted(cnt.items()))


def parse_pattern(pat, m):
    P = []
    for s in pat:
        toks = re.findall(r"([ab])(\d+)", s)
        assert "".join(t + i for t, i in toks) == s and len(toks) == 3, s
        P.append(tuple((t, int(i)) for t, i in toks))
    return P


def check_pattern(P, m):
    """definition from paper-k1 main.tex; returns lambda list"""
    pair_count = Counter()
    for tri in P:
        As = sorted(i for t, i in tri if t == "a")
        Bs = sorted(i for t, i in tri if t == "b")
        if len(As) == 2:
            i, j = As
            assert (j - i) % m == 1 or (i - j) % m == 1, ("not consecutive a", tri)
            pair_count[("a", frozenset(As))] += 1
        elif len(Bs) == 2:
            i, j = Bs
            assert (j - i) % m == 1 or (i - j) % m == 1, ("not consecutive b", tri)
            pair_count[("b", frozenset(Bs))] += 1
        else:
            raise AssertionError(("bad triple", tri))
    for i in range(m):
        assert pair_count[("a", frozenset((i, (i + 1) % m)))] == 1
        assert pair_count[("b", frozenset((i, (i + 1) % m)))] == 1
    assert len(pair_count) == 2 * m
    lam = []
    for i in range(m):
        for sym, nb in (("a", "a"), ("b", "b")):
            v = (sym, i)
            L = defaultdict(set)
            for tri in P:
                if v in tri:
                    x, y = [w for w in tri if w != v]
                    L[x].add(y); L[y].add(x)
            ends = [x for x in L if len(L[x]) == 1]
            assert all(len(s) <= 2 for s in L.values())
            assert sorted(ends) == sorted([(nb, (i - 1) % m), (nb, (i + 1) % m)]), (v, ends)
            # path: connected, edges = vertices - 1
            ne = sum(len(s) for s in L.values()) // 2
            assert ne == len(L) - 1
            seen = {ends[0]}; st = [ends[0]]
            while st:
                x = st.pop()
                for y in L[x]:
                    if y not in seen:
                        seen.add(y); st.append(y)
            assert len(seen) == len(L)
        u = len({j for tri in P if ("a", i) in tri for t, j in tri if t == "b"})
        d = len({j for tri in P if ("b", i) in tri for t, j in tri if t == "a"})
        lam.append(2 + u + d)
    return lam


def band(P, R, S):
    return {frozenset(R[i] if t == "a" else S[i] for t, i in tri) for tri in P}


def check_base(d, F, n, log):
    R0, R1, R2 = d["rings"]
    m = len(R0)
    assert len(R1) == m == len(R2)
    assert len(set(R0) | set(R1) | set(R2)) == 3 * m, "rings not disjoint"
    P = parse_pattern(d["pattern"], m)
    lam = check_pattern(P, m)
    log(f"  pattern valid, m={m}, {len(P)} triples, lambda={lam} (file says {d.get('lambda')})")
    assert lam == d.get("lambda", lam)
    B = band(P, R0, R1) | band(P, R1, R2)
    Fs = set(F)
    assert B <= Fs, "bands are not faces of G"
    caps = Fs - B
    nmax = 0
    for t in range(0, TMAX + 1):
        if t == 0:
            Ft = set(Fs)
        else:
            nxt = max(max(f) for f in F) + 1
            rings = [list(R0), list(R1), list(R2)]
            for k in range(t):
                rings.append(list(range(nxt, nxt + m))); nxt += m
            Rlast = rings[2 + t]
            phi = {R2[i]: Rlast[i] for i in range(m)}
            Ft = {frozenset(phi.get(x, x) for x in f) for f in caps}
            for k in range(0, 2 + t):
                Ft |= band(P, rings[k], rings[k + 1])
        ok, msg, deg = check_triangulation(Ft)
        assert ok, f"t={t}: {msg}"
        nt = len(deg)
        assert nt == n + m * t
        sp, cnt = sp2_of(deg)
        assert min(cnt) >= 5, f"t={t}: min degree {min(cnt)}"
        assert sp == T(nt), f"t={t}: sp2={sp} T={T(nt)}"
        if t == 0:
            base_cnt = cnt
        else:
            exp = Counter(base_cnt)
            for l in lam:
                exp[l] += t
            assert cnt == exp, f"t={t}: degree multiset {cnt} != predicted {exp}"
        nmax = nt
    log(f"  G_t for t=0..{TMAX}: all sphere triangulations, min deg 5, degree multiset = base + t*lambda, "
        f"sp2(G_t)=T(n+{m}t); orders {n}..{nmax}")
    # cap faces meeting both R0 and R2?
    both = [f for f in caps if f & set(R0) and f & set(R2)]
    log(f"  cap faces meeting both R0 and R2: {len(both)}")


def main():
    allok = True
    for path in sys.argv[1:]:
        d = json.load(open(path))
        F = [frozenset(f) for f in d["faces"]]
        out = []
        log = out.append
        try:
            ok, msg, deg = check_triangulation(F)
            assert ok, msg
            n = len(deg)
            sp, cnt = sp2_of(deg)
            assert len(F) == 2 * n - 4
            log(f"{os.path.basename(path)}: n={n} faces={len(F)} sphere triangulation OK, degrees {seqstr(cnt)} "
                f"(file: {d.get('seq')}), min deg {min(cnt)}, sp2={sp}, T(n)={T(n)}, sp2-T={sp - T(n)}")
            assert min(cnt) >= 5
            fs = d.get("seq")
            if fs:
                assert fs.replace("^1", "^1") == seqstr(cnt) or Counter(
                    {int(a): int(b) for a, b in (x.split("^") for x in fs.split())}) == cnt, "seq field mismatch"
            if "rings" in d:
                check_base(d, F, n, log)
        except AssertionError as e:
            allok = False
            log(f"{os.path.basename(path)}: FAIL {e}")
        print("\n".join(out), flush=True)
    print("ALL OK" if allok else "SOME FAILURES")


if __name__ == "__main__":
    main()
