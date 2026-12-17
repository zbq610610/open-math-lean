# k=7 (window of 8 consecutive degrees), minimum degree 5

T7(n) = ceil((7n+12)/8).  c(d) = d-5 (d<=12), d-13 (d>=13).  s(n) = 8 T7 - 7n - 12 ≡ n+4 (mod 8).
n ≡ 4 (mod 8): s=0, so sp7 = T7 iff the triangulation is a pure {5,13}-triangulation, n = 12+8p, 5^(12+7p) 13^p.

Tools: the general-k scripts of ../extension-k6 with KWIN=7 (lib_k.py, capbuild_k.py, verifybase_k.py,
allseq_k.py, tubecycles_k.py 7 8).  Band patterns of ring length 8: 51416; shortest cycle of the pattern graph 2,
so one period adds 16 vertices (14 of degree 5, 2 of degree 13) and raises sp7 and T7 by 14.

- run_small.sh n...: small orders, output data/small_k7_*.txt.
- capbuild run 1 (sources: all earlier bases/witnesses, k=2..6): 38 bases, orders 32-35, 40-44, 46-51, 53-60,
  62-67, 71-75, 80-83 (bases/); verifybase7_out.txt: 152 graphs (j<=3), 0 bad.
- Residues mod 16 without a base after run 1: 4 and 13.
  * n ≡ 4 (mod 16) means odd p for {5,13}: p=1 excluded (Mondello-Panov / DDS Thm 1); p=3 (n=36): DDS Thm 3
    says ({5,b},3)-spheres with three b-gons need b ≡ 2,4,5,6,8 mod 10, and 13 ≡ 3, so none.  p=5 (n=52):
    vgen 5:47 13:5 running.  This is the analogue of the k=5 question (odd p for {5,11}).
  * residue 13: capbuild run 2 targeted (bases2/).
