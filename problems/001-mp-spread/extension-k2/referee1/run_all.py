#!/usr/bin/env python3
"""Run vgen on degree sequences.
  run_all.py count N1 N2 [d0opt]   : for every degree sequence (min deg 5) of every n in [N1,N2],
                                      count isomorphism classes (canonical codes) -> totals per n
  run_all.py low n1 n2 ...         : for each n, every sequence with sp_2 <= T(n): exhaustive search
"""
import subprocess, sys, os, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seqs

HERE = os.path.dirname(os.path.abspath(__file__))
VGEN = os.path.join(HERE, os.environ.get("VGEN_BIN", "vgen"))


def run_codes(n, cnt, extra=(), tlimit=2400):
    t = time.time()
    p = subprocess.run(["timeout", str(tlimit), VGEN, str(n)] + seqs.fmt(cnt).split() + ["-c"] + list(extra),
                       capture_output=True, text=True)
    lines = p.stdout.split("\n")
    res = [l for l in lines if l.startswith("RESULT")]
    codes = set(l for l in lines if l and not l.startswith("RESULT"))
    if not res:
        return n, cnt, None, None, time.time() - t
    return n, cnt, len(codes), res[0], time.time() - t


def main():
    mode = sys.argv[1]
    if mode == "count":
        N1, N2 = int(sys.argv[2]), int(sys.argv[3])
        extra = sys.argv[4:]
        jobs = [(n, c) for n in range(N1, N2 + 1) for c in seqs.sequences(n)]
        tot = {}
        with ThreadPoolExecutor(4) as ex:
            for n, cnt, k, res, dt in ex.map(lambda j: run_codes(j[0], j[1], extra), jobs):
                print(f"n={n} {seqs.pretty(cnt):28s} sp2={seqs.sp2(cnt):2d} iso_classes={k} [{res}] {dt:.1f}s", flush=True)
                if k is None:
                    tot[n] = None
                elif tot.get(n, 0) is not None:
                    tot[n] = tot.get(n, 0) + k
        for n in range(N1, N2 + 1):
            print(f"TOTAL n={n} triangulations with min degree >=5: {tot.get(n)}")
    elif mode == "low":
        ns = [int(x) for x in sys.argv[2:]]
        jobs = [(n, c) for n in ns for c in seqs.sequences(n) if seqs.sp2(c) <= seqs.T(n)]
        with ThreadPoolExecutor(4) as ex:
            for n, cnt, k, res, dt in ex.map(lambda j: run_codes(j[0], j[1]), jobs):
                print(f"n={n} T={seqs.T(n)} {seqs.pretty(cnt):28s} sp2={seqs.sp2(cnt)} iso_classes={k} [{res}] {dt:.1f}s", flush=True)


if __name__ == "__main__":
    main()
