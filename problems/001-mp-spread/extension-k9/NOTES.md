# k=9 (window [a,a+9]), delta=5 — working notes (started 2026-12-17, partial)

Nothing here is reviewed; no paper yet.

- T9(n) = ceil((9n+12)/10); s(n) = 10*T9 - 9n - 12 ≡ n+8 (mod 10), with s(n) = sum c(d) n_d,
  c(d) = d-5 (d <= 14), d-15 (d >= 15). s=0 iff n ≡ 2 (mod 10): then every graph with sp_9 = T9 is a pure
  {5,15}-triangulation, n = 12+10p, 5^(12+9p) 15^p. In the icosahedral metric theta_v - 1 = d/5 - 1 is 0 for d=5
  and 2 for d=15, so the Mondello-Panov distance to Z_odd is exactly 1 (coaxial case) and excludes no p;
  p=1 (n=22) is excluded by DDS Thm 1 and by the exhaustive run.
- Small orders (run_small.sh, data/small_k9_a.txt n=12..28, small_k9_b.txt n=29..31, small_k9_c.txt n=32..34):
  n = 12..34 all exhaustive; no realisation at T9 for n = 22..27 and n = 33 (n=13 has no triangulation with min degree 5); each of these
  is realised at T9+1 (5^12 6^(n-12) for n=22..27, 5^21 6^11 15^1 for n=33).
- Claimed formula (see the end of this file for its status):
  MP(n,5,9) = T9(n) + [22 <= n <= 27 or n ≡ 3 (mod 10)] for n >= 12, n != 13.
- No-genus rerun of the exceptions: VGEN=/tmp/k1/vg/vgen_ng64 ./run_small.sh 22 .. 27 (vgen64.c built with
  -DNOGENUS) > data/small_k9_exc_nogenus.txt: 45 sequences at T9, none realised.
- Pure {5,15}: EXISTS for p = 2, 3, 4, 5 (n = 32, 42, 52, 62; data/wit/vgen_*.txt, wit/*.json). p = 1 does not exist.
- n ≡ 3 (mod 10), n = 13+10p, has s = 1: the only sequences with sp_9 = T9 are 5^(9p+12) 6^1 15^p and
  5^(9p+13) 15^(p-1) 16^1. In each, one vertex has theta - 1 = 1/5 or 11/5 and all others have even integer
  theta - 1, so the Mondello-Panov distance is 4/5 < 1: no such triangulation exists (the same argument as for
  the residues E in paper-k4; equivalently, a spherical metric with exactly one cone angle outside 2*pi*Z has
  trivial monodromy around that point, which is impossible). Hence MP(n,5,9) >= T9+1 for every n ≡ 3 (mod 10).
  Agrees with the complete vgen64 runs at n = 33, 43 (data/wit/vgen_43_5-39_6-1_15-3.txt, vgen_43_5-40_15-2_16-1.txt;
  vgen_ng64 agrees for n = 33 and 43). T9+1 is reached at n = 33, 43, 53, 63 (5^(9q+12) 6^11 15^q, wit/).
- Witnesses at T9 (wit/, all sp-T 0 except n = 33, 43, 53, 63 at T9+1): every n = 28..64 with n ≢ 3 (mod 10).
  Families used: 5^21 6^(n-22) 15^1 (n=28..31), 5^30 6^(n-32) 15^2 (n=32..41), 5^39 6^(n-42) 15^3 (n=42..51),
  5^48 6^(n-52) 15^4 (n=52..61), 5^57 6^(n-62) 15^5 (n=62, 64).
- So the conjectured formula above holds for every n <= 64 (vgen64 has MAXN 64).
- Checked by tools/chk9.py (independent of lib_k: edges in two faces, Euler characteristic 2, each link one cycle).
- (paper-k9 draft written 2026-12-18.)
- Pattern graph for ring length 10: bandpatterns.py 10 finishes in ~4 min (923680 patterns), but
  extension-k6/tubecycles_k.py 9 10 and the lib_k pattern graph (KWIN=9) ran out of memory (>10 GB on 15 GB).
  tools/tubecycles_lean.py streams the patterns and keeps only (u,d) classes; on k=8 it reproduces the k=8 numbers
  (218709 patterns, 18 classes with a loop, 1116 on a 2-cycle). For k=9 (m=10, ~4 min): 923680 patterns,
  923030 classes, 510000 edges, no loop, 1600 classes on a 2-cycle (shortest cycle 2). So period-20 tubes exist
  (insertion adds 5^18 15^2).
- tools/build_pg_lean.py k out.pkl builds pg<k>.pkl keeping only the patterns on cycles (all that capbuild_k and
  verifybase_k use). On k=8 its patterns and edges equal those of extension-k6/pg8.pkl restricted to oncyc
  (1134 patterns, 10206 edges). For k=9: 1600 patterns, 16000 edges, ~7 min, little memory. Install as
  extension-k6/pg9.pkl (not committed; *.pkl is ignored), then KWIN=9 capbuild_k.py / verifybase_k.py work as usual.
- capbuild (TMAX=1 unless noted), run from a scratch directory, bases copied to bases/ (57 files, one per n):
  run A (sources wit n=28..42) data/capbuild9_runA.txt; run B (wit n=44..64) data/capbuild9_runB.txt;
  run C (MODT=20 TARGET=2,4,5, TMAX=2, sources n=32,34,42,44,52,62,64) data/capbuild9_runC.txt.
  Run C found the odd-p pure bases 82 = 5^75 15^7 and 102 = 5^93 15^9 (t=2), and 62, 64, 65.
  Run D (MODT=20 TARGET=6 NMAX=90, TMAX=2, sources wit n=30..64; stopped after it found 66 and 86)
  data/capbuild9_runD.txt.
  verifybase (J=3) on all 57 bases in bases/: data/verifybase9_out.txt, 228 graphs, 0 bad.
- Smallest base per residue mod 20: 0:60 1:41 2:62 4:64 5:65 6:66 7:47 8:48 9:49 10:50 11:51 12:52 14:54
  15:55 16:56 17:57 18:58 19:59. With the witnesses for n <= 64 this gives sp_9 = T9 for every n >= 28 with
  n ≢ 3 (mod 10) (computer-assisted, unreviewed; same insertion lemma as paper-k8).
- T9+1 bases for n ≡ 3 (mod 10): run E (SLACK=1 MODT=20 TARGET=3,13 NMAX=120, TMAX=1, sources wit n=33,43,44,53,
  62,63,64; stopped after 7 bases) data/capbuild9_runE_plus1.txt, bases in bases_plus1/: n = 43, 53, 63, 73, 83,
  93, 103. SLACK=1 verifybase9 (J=3): data/verifybase9_plus1_out.txt, 28 graphs, 0 bad.
  With n=33 (wit) this gives sp_9 = T9+1 for every n ≡ 3 (mod 10), n >= 33.
- So, computer-assisted and unreviewed: MP(n,5,9) = T9(n) + [22 <= n <= 27 or n ≡ 3 (mod 10)] for all n >= 12,
  n != 13 (lower bounds: exhaustive n <= 34, Mondello-Panov for n ≡ 3 (mod 10); upper bounds: witnesses n <= 64,
  bases + insertion). Next: paper-k9 and three review rounds.
