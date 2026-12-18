# k=10 (window [a,a+10]), delta=5 — working notes (started 2026-12-18, partial, unreviewed)

- T10(n) = ceil((10n+12)/11); s(n) = 11*T10 - 10n - 12 ≡ n+10 (mod 11), with s(n) = sum c(d) n_d,
  c(d) = d-5 (d <= 15), d-16 (d >= 16). s = 0 iff n ≡ 1 (mod 11): then sp_10 = T10 forces a pure
  {5,16}-triangulation, n = 12+11p, 5^(12+10p) 16^p. p = 1 (n=23) is impossible by the one-vertex lemma
  (paper-k9, Lemma lem:one: exactly one vertex of degree not divisible by 5). Mondello-Panov: theta-1 = 11/5,
  distance (p+3)/5, excludes only p = 1.
- Small orders (run_small.sh; data/small_k10_a.txt n=12..29, small_k10_b.txt n=30..31): exhaustive; no
  realisation at T10 for n = 23..28 (and n = 13); each is realised at T10+1 (5^12 6^(n-12)).
  sequences/realisable: 12:1/1 14:2/1 15:3/1 16:5/2 17:7/2 18:11/4 19:15/7 20:22/9 21:30/15 22:42/19
  23:1/0 24:2/0 25:4/0 26:7/0 27:12/0 28:19/0 29:30/3 30:45/8 31:67/16.
  No-genus rerun (vgen_ng64) for n = 23..28: data/small_k10_exc_nogenus.txt, 45 sequences, none realised.
  Exhaustive runs for n >= 32 are not needed (witnesses at T10 exist) and were stopped.
- Witnesses at T10 (wit/, tools/chk10.py, all sp-T 0): every n = 29..64, from the family
  5^(10r+12) 6^(n-12-11r) 16^r with r = floor((n-12)/11). In particular pure {5,16} exists for p = 2, 3, 4
  (n = 34, 45, 56). The same family has no realisation at n = 28 (data/wit/vgen_28_5-22_6-5_16-1.txt).
- Formula (now proved for all n, see the end): MP(n,5,10) = T10(n) + [23 <= n <= 28] for n >= 12, n != 13. Proved (computer-assisted,
  unreviewed) for n <= 64: lower bounds by the exhaustive runs, upper bounds by wit/.
- Pattern graph for ring length 11: 3879755 band patterns, 3879745 (u,d) classes, 1360282 class arcs
  (data/tubecycles_lean_10_11.txt); 2178 patterns on cycles, 23958 arcs (data/build_pg_lean_10.txt, built by
  extension-k9/tools/build_pg_lean.py 10, installed as extension-k6/pg10.pkl, not committed). 22 patterns carry
  loops (period-11 tubes: +10 fives, +1 sixteen) and 2156 lie on 2-cycles.
- capbuild (KWIN=10): run a (TMAX=1, wit n=29..44), run b (TMAX=1, wit n=45..64), run c (TMAX=2, MODT=22
  TARGET=1,12, sources n=34,35,45,46,56): logs data/capbuild10_run_{a,b,c}.txt, bases/ (19 files, one per n).
  verifybase (J=3): data/verifybase10_out.txt, 76 graphs, 0 bad.
  Pure bases 56 = 5^52 16^4 and 67 = 5^62 16^5, so {5,16}-triangulations exist iff p != 1 (p=2,3 in wit/).
- Run d (TMAX=2, MODT=22 TARGET=2..7 NMAX=120, sources wit n=40..64; stopped after it found 68..73) gives the
  remaining residues; run e (TMAX=1, sources the bases) was stopped before it found anything.
  bases/: 25 files; verifybase (J=3) data/verifybase10_out.txt: 100 graphs, 0 bad.
  Smallest base per residue mod 22: 0:44 1:67 2:68 3:69 4:70 5:71 6:72 7:73 8:52 9:53 10:54 11:55 12:56 13:57
  14:58 15:59 16:60 17:61 18:62 19:63 20:42 21:65 — each at most the first order >= 65 of its class.
- So, computer-assisted and unreviewed: MP(n,5,10) = T10(n) + [23 <= n <= 28] for all n >= 12, n != 13.
  Next: paper-k10 and three review rounds.
