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
- 2026-12-29 later: run d (TMAX=2, TARGET=0..8): 7 bases n=86-92 (bases/), 21 graphs checked. Residues mod 28 now
  covered by bases: 2-11, 14-25. run e (TMAX=3, TARGET=0,1, wit only): no admissible pair. Runs f/g with bases as
  sources too: too many caps (318k / 82k), stopped or unfinished.
- n = 55: 5^52 19^2 20 complete run, no realisation; 5^51 6 19^3 no answer in 45 min. n = 56 (5^51 6^2 19^3)
  and n = 84, 85 (vgen120, 5^77 6^2 19^5, 5^77 6^3 19^5): no answer in 40-45 min. n = 57: no answer (several
  sequences, 10-15 min).
- Observation (to check): the residues 0, 1 mod 28 (n = 28, 29 exceptions; 56, 57, 84, 85 open) are those where
  n - T13 (the number of vertices of degree >= 19) is odd with s = 2, 3. Mondello-Panov for 5^a 6^2 19^3 (n=56):
  distance (q+2)/5 = 1 for q = 3, equality (only coaxial holonomy possible); same for 5^a 7 19^3. Worth checking
  whether a parity obstruction holds for all n = 0, 1 mod 28.
- Mondello-Panov at n = 56 (s=2, three vertices of degree >= 19), all five sequences allowed by the window lemma:
  5^51 6^2 19^3 and 5^52 7 19^3 give distance exactly 1 (only coaxial holonomy possible); 5^52 6 19^2 20,
  5^53 19^2 21 and 5^53 19 20^2 give 0.6, 0.6, 0.2 < 1, so they do not exist. At n = 84 (five such vertices)
  5^77 6^2 19^5 gives 1.4 > 1: no obstruction from this. Next: coaxial case (Eremenko's condition) for n = 56,
  longer vgen runs for 55, 56, 57, 84, 85.
- 2026-12-30: T13+1 bases for residues 0,1,12,13,26,27 (run h, bases_plus1/, W = T+1 checked by tools/window13.py)
  -> MP <= T13+1 for all n. n=68 pure p=4 found (vgen120). runs i, j (TARGET=12,13,26,27 at T, TMAX 1, 2): no pair.
- Mondello-Panov filter (extension-k9/tools/mp_filter.py; include every vertex of degree != 5, also degree 10, 15,
  20 with integer theta): excludes all sequences at n=26..29, 54, 55 -> n=55 is an exception (MP = T+1, upper bound
  from bases_plus1 n55). Remaining sequences: n=56: 5^51 6^2 19^3, 5^52 7 19^3 (distance 1); n=57: 5^51 6^3 19^3,
  5^52 6 7 19^3, 5^53 8 19^3; n=69: 5^65 19^3 20, 5^64 6 19^4; n=82: 5^77 19^5 (distance 1); n=83: 5^77 6 19^5.
  (Found by the round-1 referee of paper-k13.)
- 2027-01-01: vgen64 57 5:53 8:1 19:3 and 57 5:52 6:1 7:1 19:3 (-1 -f), 30 min each: no answer (timeout).
