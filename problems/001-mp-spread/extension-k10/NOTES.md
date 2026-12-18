# k=10 (window [a,a+10]), delta=5 — working notes (started 2026-12-18, partial, unreviewed)

- T10(n) = ceil((10n+12)/11); s(n) = 11*T10 - 10n - 12 ≡ n+10 (mod 11), with s(n) = sum c(d) n_d,
  c(d) = d-5 (d <= 15), d-16 (d >= 16). s = 0 iff n ≡ 1 (mod 11): then sp_10 = T10 forces a pure
  {5,16}-triangulation, n = 12+11p, 5^(12+10p) 16^p. p = 1 (n=23) is impossible by the one-vertex lemma
  (paper-k9, Lemma lem:one: exactly one vertex of degree not divisible by 5). Mondello-Panov: theta-1 = 11/5,
  distance (p+3)/5, excludes only p = 1.
- Small orders (run_small.sh; data/small_k10_*.txt): n = 12..28 exhaustive: no realisation at T10 for
  n = 23..28 (and n = 13). n = 29..35 were running at the end of the session (see the files for what finished).
- Witnesses at T10 (wit/, tools/chk10.py, all sp-T 0): every n = 29..64, from the family
  5^(10r+12) 6^(n-12-11r) 16^r with r = floor((n-12)/11). In particular pure {5,16} exists for p = 2, 3, 4
  (n = 34, 45, 56). The same family has no realisation at n = 28 (data/wit/vgen_28_5-22_6-5_16-1.txt).
- Conjecture: MP(n,5,10) = T10(n) + [23 <= n <= 28] for n >= 12, n != 13. Holds for n <= 64 once the
  exhaustive runs for n = 29..34 are complete (the upper bounds for n <= 64 are already in wit/).
- Pattern graph for ring length 11 (3879755 band patterns): extension-k9/tools/build_pg_lean.py 10 was running
  at the end of the session; then capbuild/verifybase with KWIN=10 as for k=9.
