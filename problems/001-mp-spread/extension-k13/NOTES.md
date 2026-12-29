# k=13 (window [a,a+13]), delta=5 — working notes (started 2026-12-29, partial, unreviewed)

- T13(n) = ceil((13n+12)/14); large degree 19 (= 5+14); ring length 14 for tubes.
- Small orders (run_small.sh, data/small_k13_a.txt, n = 12..32 complete, n = 33 stopped): no realisation at T13 for
  n = 26..31 (n = 26 is 5^25 19, a {5,19}-triangulation with p = 1, impossible); n = 32 realised at T13.
- Next: finish n = 33.., witnesses for n = 34..64 (family 5^(13e+12) 6^(n-12-14e) 19^e), then the ring-14
  pattern graph (build_pg_par3.py 13; 14*(C(27,13)-14) = 280816004 patterns, about 4x the k=12 run: needs a
  faster or split build) and bases.
