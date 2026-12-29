# k=13 (window [a,a+13]), delta=5 — working notes (started 2026-12-29, partial, unreviewed)

- T13(n) = ceil((13n+12)/14); large degree 19 (= 5+14); ring length 14 for tubes.
- Small orders (run_small.sh, data/small_k13_a.txt, n = 12..32 complete, n = 33 stopped): no realisation at T13 for
  n = 26..31 (n = 26 is 5^25 19, a {5,19}-triangulation with p = 1, impossible); n = 32 realised at T13.
- Next: finish n = 33.., witnesses for n = 34..64 (family 5^(13e+12) 6^(n-12-14e) 19^e), then the ring-14
  pattern graph (build_pg_par3.py 13; 14*(C(27,13)-14) = 280816004 patterns, about 4x the k=12 run: needs a
  faster or split build) and bases.
- 2026-12-29: pattern graph ring 14 (build_pg_par4.py 13, 3 min): 4704 patterns on cycles, 65856 arcs, 12
  components of 392, all of period 2, no loop (data/build_pg_par4_13.txt, data/scc13.txt) -> families step 28.
- n = 33 complete: 45 sequences, 8 realisable -> T13. Exceptions so far 26..31.
- Witnesses (family 5^(13e+12) 6^(n-12-14e) 19^e, vgen64 -1 -f, 15 min limit): T13 at n = 34..53, 58..64.
  n = 54 (5^51 19^3, pure p=3): complete run, no realisation. n = 55, 56, 57: no answer within the limits
  (also tried other sequences for 56, 57, 10-15 min each); longer runs started.
- Bases: run c 15 bases n = 65-67, 70-81 (bases/), verifybase j<=2 45 graphs OK. Residues mod 28 covered:
  9-11, 14-25. Missing 0-8 (run d: TMAX=2 TARGET=0..8) and the s=0,1 classes 12, 13, 26, 27.
- By hand (for the paper): s(n) = 14 T13 - 13n - 12 = n+2 mod 14; s=0 iff n = 12 mod 14 (pure {5,19}, n = 12+14p),
  s=1 iff n = 13 mod 14 (5^(13r+12) 6 19^r or 5^(13r+13) 19^(r-1) 20, n = 13+14r).
  Mondello-Panov: theta-1 = 14/5; distance to Z_odd is p/5 for odd p and (p+3)/5 for even p >= 2, so p = 1, 3
  are excluded by hand (p = 5 and p = 2 give exactly 1, equality case). Also DDS2011: 19 = 9 mod 10 not in
  {2,4,5,6,8}, so p = 3 excluded by DDS too.
