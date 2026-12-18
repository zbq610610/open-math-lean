# k=11 (window [a,a+11]), delta=5 — working notes (started 2026-12-18, partial, unreviewed)

- T11(n) = ceil((11n+12)/12); s(n) = 12*T11 - 11n - 12 ≡ n (mod 12), with s(n) = sum c(d) n_d,
  c(d) = d-5 (d <= 16), d-17 (d >= 17). s = 0 iff n ≡ 0 (mod 12): then sp_11 = T11 forces a pure
  {5,17}-triangulation, n = 12+12p, 5^(12+11p) 17^p. p = 1 (n=24): one vertex of degree not divisible by 5,
  impossible (paper-k9, lem:one). Mondello-Panov: theta-1 = 12/5, distance (2p+1)/5, excludes only p = 1.
- Small orders (run_small.sh; data/small_k11_a.txt, n = 12..29, complete): no realisation at T11 for
  n = 24..29 (and n = 13); each realised at T11+1 (5^12 6^(n-12)).
  sequences/realisable: 12:1/1 14:2/1 15:3/1 16:5/2 17:7/2 18:11/4 19:15/7 20:22/9 21:30/15 22:42/19
  23:56/29 24:1/0 25:2/0 26:4/0 27:7/0 28:12/0 29:19/0.
  Exhaustive runs for n >= 30 are not needed where a witness at T11 exists, and were stopped.
- No-genus reruns (vgen_ng64): n = 24..29 data/small_k11_exc_nogenus.txt (45 sequences, none realised);
  the n = 37 and n = 48 sequences data/n37_n48_nogenus.txt (none realised).
- Witnesses (wit/, tools/chk11.py): family 5^(11r+12) 6^(n-12-12r) 17^r, r = floor((n-12)/12), at T11 for every
  n = 30..64 except n = 37 and n = 48.
- n = 48 (pure {5,17}, p = 3): 5^45 17^3 has NO realisation (complete vgen64 run,
  data/wit/vgen_48_5-45_17-3.txt). Like {5,11}, {5,12}, {5,13} with p = 3 (k = 5, 6, 7) and unlike {5,14},
  {5,15}, {5,16} (k = 8, 9, 10). So MP(48,5,11) = T11+1 (realised: 5^34 6^12 17^2, wit/).
  p = 4 (n = 60, 5^56 17^4) exists. p = 5 (n = 72) is beyond vgen64 (MAXN 64): open.
- n = 37 (s = 1): the only sequences at T11 are 5^34 6 17^2 and 5^35 17 18; both have NO realisation
  (data/wit/vgen_37_*.txt, complete runs). So MP(37,5,11) = T11+1 (realised: 5^23 6^13 17, wit/).
  Mondello-Panov allows both sequences, so this is a combinatorial obstruction.
- So far (computer-assisted, unreviewed): MP(n,5,11) = T11 + [24 <= n <= 29 or n in {37, 48}] for
  12 <= n <= 64, n != 13.
- Next: ring length 12 pattern graph (16224792 band patterns, about 75 min per streaming pass), bases, and the
  odd-p question for {5,17} (p = 5, 7, ...), which decides n ≡ 0 (mod 12) for large n.
