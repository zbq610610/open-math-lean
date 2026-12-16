#!/usr/bin/env python3
"""Find a first solution with vgen for given sequences, re-check it with check.py, save to own_witnesses/."""
import subprocess, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check, seqs
HERE = os.path.dirname(os.path.abspath(__file__))
JOBS = [
    (12, "5:12"), (14, "5:12 6:2"), (16, "5:12 6:4"),
    (18, "5:16 8:2"), (20, "5:16 6:2 8:2"), (20, "5:18 9:2"), (21, "5:18 8:3"),
    (23, "5:18 6:2 8:3"), (23, "5:19 6:1 8:2 9:1"),
    # exceptional n at T(n)+1
    (15, "5:12 6:3"), (16, "5:14 7:2"), (17, "5:12 6:5"), (19, "5:14 6:4 8:1"), (22, "5:16 6:4 8:2"),
    # n=24..26 at T(n) (not needed for the claim, extra)
    (24, "5:20 8:4"), (25, "5:21 8:3 9:1"), (26, "5:20 6:2 8:4"),
]
os.makedirs(os.path.join(HERE, "own_witnesses"), exist_ok=True)
for n, s in JOBS:
    p = subprocess.run(["timeout", "1200", os.path.join(HERE, "vgen"), str(n)] + s.split() + ["-1", "-f"],
                       capture_output=True, text=True)
    fl = [l for l in p.stdout.split("\n") if l.startswith("FACES")]
    if not fl:
        print(n, s, "NO SOLUTION FOUND", p.stdout.strip()); continue
    faces = [tuple(map(int, x.split(","))) for x in fl[0].split()[1:]]
    ok, msg, deg = check.check_triangulation([frozenset(f) for f in faces])
    sp, cnt = check.sp2_of(deg)
    print(f"n={n} {s}: found; checker: {msg}; n={len(deg)} degrees {check.seqstr(cnt)} sp2={sp} T={seqs.T(n)}")
    json.dump({"seq": check.seqstr(cnt), "faces": faces, "found_by": f"referee1 vgen {n} {s} -1 -f"},
              open(os.path.join(HERE, "own_witnesses", f"n{n}_" + s.replace(' ', '_').replace(':', '-') + ".json"), "w"))
