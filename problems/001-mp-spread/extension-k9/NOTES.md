# k=9 (window [a,a+9]), delta=5 — working notes (started 2026-12-17, partial)

Nothing here is reviewed; no paper yet.

- T9(n) = ceil((9n+12)/10); s(n) = 10*T9 - 9n - 12 ≡ n+8 (mod 10), with s(n) = sum c(d) n_d,
  c(d) = d-5 (d <= 14), d-15 (d >= 15). s=0 iff n ≡ 2 (mod 10): then every graph with sp_9 = T9 is a pure
  {5,15}-triangulation, n = 12+10p, 5^(12+9p) 15^p. In the icosahedral metric theta_v - 1 = d/5 - 1 is 0 for d=5
  and 2 for d=15, so the Mondello-Panov distance to Z_odd is exactly 1 (coaxial case) and excludes no p;
  p=1 (n=22) is excluded by DDS Thm 1 and by the exhaustive run.
- Small orders (run_small.sh, data/small_k9_a.txt n=12..28, small_k9_b.txt n=29..31, small_k9_c.txt n=32..34):
  no realisation at T9 for n = 22..27 and n = 33 (n=13 has no triangulation with min degree 5); each of these
  is realised at T9+1 (5^12 6^(n-12) for n=22..27, 5^21 6^11 15^1 for n=33).
- Conjecture (not proved; upper bounds for large n need the insertion argument):
  MP(n,5,9) = T9(n) + [22 <= n <= 27 or n ≡ 3 (mod 10)] for n >= 12, n != 13.
  n=31: the run was stopped after the first realisable sequence (5^21 6^9 15^1).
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
- Witnesses at T9 (wit/, all sp-T 0 except n = 33, 43, 53, 63 at T9+1): n = 28..30, 32, 34..42, 44..52, 62.
  Families used: 5^21 6^(n-22) 15^1 (n=28..30), 5^30 6^(n-32) 15^2 (n=32,34..41), 5^39 6^(n-42) 15^3 (n=42,44..51).
- Checked by tools/chk9.py (independent of lib_k: edges in two faces, Euler characteristic 2, each link one cycle).
- Pattern graph for ring length 10: bandpatterns.py 10 finishes in ~4 min, but tubecycles_k.py 9 10 and the
  lib_k pattern graph (KWIN=9) ran out of memory (>10 GB on a 15 GB machine). A leaner pattern graph is needed
  before the insertion argument can be run for k=9.
