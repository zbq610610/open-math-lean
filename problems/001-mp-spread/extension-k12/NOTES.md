# k=12 (window [a,a+12]), delta=5 — working notes (started 2026-12-18, partial, unreviewed)

- T12(n) = ceil((12n+12)/13); s(n) = 13*T12 - 12n - 12 ≡ n+1 (mod 13), c(d) = d-5 (d <= 17), d-18 (d >= 18).
  s = 0 iff n ≡ 12 (mod 13): pure {5,18}-triangulation, n = 12+13p, 5^(12+12p) 18^p. p = 1 (n=25):
  one vertex of degree not divisible by 5, impossible (paper-k9, lem:one).
- Small orders (run_small.sh, data/small_k12_a.txt, n = 12..31, complete): no realisation at T12 for
  n = 25..30 (and 13); realised at T12+1 (5^12 6^(n-12)).
  sequences/realisable: 12:1/1 14:2/1 15:3/1 16:5/2 17:7/2 18:11/4 19:15/7 20:22/9 21:30/15 22:42/19
  23:56/29 24:77/44 25:1/0 26:2/0 27:4/0 28:7/0 29:12/0 30:19/0 31:30/3.
- Witnesses (wit/, tools/chk12.py): family 5^(12r+12) 6^(n-12-13r) 18^r, r = floor((n-12)/13), at T12 for
  every n = 32..64 except n = 39, 51, 52 (these at T12+1).
- n = 39 (s=1): 5^36 6 18^2 and 5^37 18 19 have NO realisation (complete vgen64 runs, data/wit/vgen_39_*.txt);
  realised at T12+1 by 5^24 6^14 18. Same phenomenon as n = 37 for k = 11.
- n = 51 (pure {5,18}, p = 3): 5^48 18^3 has NO realisation (complete run). Realised at T12+1 by 5^36 6^13 18^2.
- n = 52 (s=1): 5^49 18^2 19 has NO realisation (complete run, data/wit/vgen_52_5-49_18-2_19-1.txt);
  5^48 6 18^3 has NO realisation either (complete run of about 2 hours, data/wit/vgen_52_5-48_6-1_18-3.txt).
  So n = 52 is an exception; realised at T12+1 by 5^36 6^14 18^2 (wit/).
- Pure {5,18} p = 4 (n = 64, 5^60 18^4) EXISTS (wit/, found after about 10 min).
- So far: MP(n,5,12) = T12 + [25 <= n <= 30 or n in {39, 51, 52}] for 12 <= n <= 64, n != 13.
- Pure {5,18} p = 5 (n = 77, 5^72 18^5) EXISTS (vgen64.c with MAXN 120, wit/w12_n77_*.json), unlike p = 3.
- Pattern graph, ring length 13 (2026-12-27, extension-k9/tools/build_pg_par3.py 12, 4 workers, 88 min, peak
  about 0.5 GB per process): 67603731 patterns, 16945462 candidate classes, after trimming 3718 classes = 3718
  patterns on cycles, 48334 arcs, 26 with a loop. Log data/build_pg_par_12.txt; pkl installed as
  extension-k6/pg12.pkl (not stored). build_pg_par3 reproduces pg9 and pg10 exactly
  (extension-k9/data/build_pg_par3_check.txt).
- find_band.py on the stored graphs wit/w12_n32..50: no band (run going on for the rest).
- find_band.py (KWIN=12, pg12.pkl) on all stored graphs wit/w12_n32..64: no band and n = 77: no band either.
- 2026-12-28 (first try): capbuild_np did not finish cutting caps in 45 min. Cause: lib_k.caps_of enumerated all
  simple 13-cycles and dropped those with chords afterwards. Fixed the same day (chords pruned in the DFS; same
  output on ring lengths 6..11, extension-k9/data/caps_of_check.txt); now under 1 s per graph.
- 2026-12-28 base search (capbuild_np, TMAX=1, MODT=13; logs data/capbuild12_run_*.txt):
  run a (all components): 17 bases n=59-64, 66-76 (bases/), first bands in period-2 components; verifybase_k j<=3:
  68 graphs OK. Base 64 is pure {5,18} p=4 -> every even p >= 4.
  SCC of the pattern graph (data/scc12.txt): 10 components of 338 (period 2), 2 of 169 with the 26 loops.
  run d (LOOPCOMP=1): 38 bases (bases_loop/), closed walks of length 2 and 3 through each first band;
  verifybase_odd J=2: 228 graphs OK. Covers residues 1..11 mod 13 at n0 and n0+13t, t>=2.
  run e (LOOPCOMP, TMAX=2, TARGET=0,12): no admissible pair. run c (MODT=26) stopped, no base.
  run f (SLACK=1, LOOPCOMP, TARGET=0,12): 13 bases at T12+1 (bases_plus1/), 78 graphs OK.
- Direct vgen120 runs: n=65 both s=1 sequences realised; n=78 5^73 18^4 19 realised (5^72 6 18^5 not decided,
  stopped after about 15 min); n=79,80,81 5^72 6^(n-77) 18^5 realised.
- Result (paper-k12 draft): T12 <= MP <= T12+1 for all n; MP = T12+1 at 25-30, 39, 51, 52; MP = T12 for every
  other n not 0, 12 mod 13 (tools/cover12.py); n = 12 mod 13: pure {5,18} exists for p in {0,2,5} and even p>=4,
  not p=1,3, odd p>=7 open; n = 0 mod 13: realised r=4,5, not r=1,2,3, r>=6 open (first open n=91, 103).
- 2026-12-28/29 later: n=91 both s=1 sequences realised (vgen120); pure p=7 (n=103, 5^96 18^7) realised;
  no band in the n=91, 103 graphs. run g (LOOPCOMP, TARGET=0,12 at T, sources incl. 65/78/91): no pair. run h (all
  components, TARGET=0,12 at T): only n=64, 90 (pure, even p). n=104 (5^96 6 18^7): vgen120 run of 50 min did not
  finish. n=78 5^72 6 18^5 not decided. First open orders now 104 (r=7) and 129 (p=9).
