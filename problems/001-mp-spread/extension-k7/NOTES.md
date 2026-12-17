# k=7 (window of 8 consecutive degrees), minimum degree 5

T7(n) = ceil((7n+12)/8).  c(d) = d-5 (d<=12), d-13 (d>=13).  s(n) = 8 T7 - 7n - 12 ≡ n+4 (mod 8).
n ≡ 4 (mod 8): s=0, so sp7 = T7 iff the triangulation is a pure {5,13}-triangulation, n = 12+8p, 5^(12+7p) 13^p.

Tools: the general-k scripts of ../extension-k6 with KWIN=7 (lib_k.py, capbuild_k.py, verifybase_k.py,
allseq_k.py, tubecycles_k.py 7 8).  Band patterns of ring length 8: 51416; shortest cycle of the pattern graph 2,
so one period adds 16 vertices (14 of degree 5, 2 of degree 13) and raises sp7 and T7 by 14.

- run_small.sh n...: small orders, output data/small_k7_*.txt.
- capbuild run 1 (sources: all earlier bases/witnesses, k=2..6): 38 bases, orders 32-35, 40-44, 46-51, 53-60,
  62-67, 71-75, 80-83 (bases/); verifybase7_out.txt (all 41 bases): 164 graphs (j<=3), 0 bad.
- Residues mod 16 without a base after run 1: 4 and 13.
  * n ≡ 4 (mod 16) means odd p for {5,13}: p=1 excluded (Mondello-Panov / DDS Thm 1); p=3 (n=36): DDS Thm 3
    says ({5,b},3)-spheres with three b-gons need b ≡ 2,4,5,6,8 mod 10, and 13 ≡ 3, so none.  p=5 (n=52):
    exhaustive vgen run for 5:47 13:5 not completed (stopped); open.  This is the analogue of the k=5 question (odd p for {5,11}).
  * residue 13: capbuild run 2 targeted (MODT=16 TARGET=13; data/capbuild7_run2.txt) added bases 61, 77, 93 to bases/, 41 bases in all.
- n=45: vgen witnesses 5^40 6 13^4 and 5^41 13^3 14 (wit/).
- Residue 4 mod 16 at T7+1: splitbase_k.py (extension-k6) on bases 35/51/67/83 -> bases_plus1/ orders 36/52/68/84;
  verifybase SLACK=1: 20 graphs, 0 bad.
- 2I test (extension-k5/holo2i.py): {5,13} p=1,3 EXCLUDED; p=2,4,5,6,7,8,9,10 pass.
- Small orders: X7 ∩ [12,39] = {20..25, 29, 36}; n=29 rerun in data/small_k7_n29.txt (the first run was killed); n=35-39 in data/small_k7_c.txt (n=35: 73 sequences, 40 realisable; n=36: only 5^33 13^3, none). Witnesses for 26-31, 37-39 and 45 in wit/.
