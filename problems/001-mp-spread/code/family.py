"""Tube insertion: from a base graph (cap + tube + cap) build G_t for t = 0..T
and check each with verify.check. The tube has rings of 3 vertices; ring k is
{3k, 3k+1, 3k+2}; bands alternate between the two patterns below. Inserting one
period (2 bands, 2 rings) adds exactly two vertices each of degree 5, 6, 7 and
leaves every other degree unchanged."""
import json, sys
from verify import check
BANDS = [('aababb', 0), ('aabbab', 1)]

def bandfaces(L, U, w, off):
    s = len(L); i = 0; j = off; out = []
    for c in w:
        if c == 'a': out.append((L[i % s], L[(i + 1) % s], U[j % s])); i += 1
        else: out.append((L[i % s], U[(j + 1) % s], U[j % s])); j += 1
    return out

def tube_faces(nb):
    rings = [[3 * k, 3 * k + 1, 3 * k + 2] for k in range(nb + 1)]
    out = []
    for k in range(nb):
        w, off = BANDS[k % 2]
        out += bandfaces(rings[k], rings[k + 1], w, off)
    return out

def canon(f):
    i = f.index(min(f)); return tuple(f[i:] + f[:i])

def family(base, T):
    m = base["m"]; nb = 2 * m + 2; ntube = 3 * (nb + 1)
    faces = {canon(tuple(d)) for d in base["darts"]}
    tf = {canon(f) for f in tube_faces(nb)}
    assert tf <= faces, "base does not contain the tube"
    cap = faces - tf
    for t in range(T + 1):
        nbt = nb + 2 * t
        def rl(v):
            if v < 3 * nb: return v            # rings 0..nb-1 keep labels
            if v < ntube: return v + 6 * t     # last ring moves up
            return v + 6 * t                   # cap B / cap A vertices shift
        newf = [tuple(rl(v) for v in f) for f in cap] + tube_faces(nbt)
        darts = []
        for (x, y, z) in newf:
            darts += [[x, y, z], [y, z, x], [z, x, y]]
        yield t, check(darts)

if __name__ == "__main__":
    T = int(sys.argv[1])
    for path in sys.argv[2:]:
        base = json.load(open(path))
        for t, (n, cnt, rep) in family(base, T):
            print(f"{path} t={t}: n={n} degrees={cnt} rep={rep} OK")
