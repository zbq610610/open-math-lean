# k=14 (window [a,a+14]), delta=5 — working notes (started 2026-12-30, partial, unreviewed)

- T14(n) = ceil((14n+12)/15); large degree 20 (= 5+15), ring length 15; c(d) = d-5 (d <= 19), d-20 (d >= 20).
  s(n) = 15 T14 - 14n - 12 = n+3 (mod 15); nb = n - T14 = (n-12-s)/15 vertices of degree >= 20.
- KEY (by hand, Mondello-Panov): degree 20 has theta = 4, theta-1 = 3 an integer. For a triangulation with
  sp_14 <= T14(n), take the integer vector with 0 at the small cone points and 3 at the big ones: distance s/5,
  coordinate sum = 3 nb = nb (mod 2).
  * nb odd and s <= 4: distance < 1 with odd sum -> impossible. These are exactly n = 27..31 (mod 30).
  * nb even and s = 1: move the vertex with c = 1 to the other neighbouring integer: distance 4/5 -> impossible.
    These are n = 13 (mod 30), n >= 43.
  So MP(n,5,14) >= T14+1 for n = 27,...,31 (mod 30) and n = 13 (mod 30), n >= 43 (infinitely many, by hand).
  Confirmed by extension-k9/tools/mp_filter.py for n = 27..160 (all sequences excluded exactly at these n).
  Pure {5,20} (s=0): odd p impossible; even p: distance exactly 1 (equality, coaxial holonomy only).
  (Compare k=9, big degree 15, theta = 3: the n = 3 (mod 10) exceptions of paper-k9 are of the same kind.)
- 2026-12-30: pattern graph ring 15 (build_pg_par4.py 14, 9 s): 5850 on cycles, 87750 arcs, 14 components
  (12 x 450 period 2, 2 x 225 with the 30 loops). Witnesses at T14 (family 5^(14e+12) 6^(n-12-15e) 20^e):
  n = 33-42, 44-56, 63-72, 74, 75 (42 = pure p=2, 72 = pure p=4). n = 32: all 19 sequences at T have no
  realisation (data/small_k14_n32.txt) -> exception. n = 62 (s=5, b=3, all 33 sequences at Mondello-Panov
  distance exactly 1, like n=32): run_small started. n = 2 (mod 30) in general: all sequences at distance 1.
- Bases: run b (all comps, TMAX 1): 82-86; run c (LOOPCOMP, TMAX 2): 82-84, 97-99, first band on a LOOP
  (verifybase_odd: even 2, odd 1, 36 graphs OK) -> residues 7, 8, 9 mod 15 from 82, 83, 84 on, every order.
  bases/ (run b, 85, 86 period 2; 15 graphs OK). runs e, f (TMAX 2): nothing new. Base search finds only residues
  7-11 mod 15 (s = 10..14): caps from the witnesses have large excess. Next: caps with small excess (from the
  s <= 4 witnesses 42, 44-46, 72, 74, 75), or T+1 bases.
- 2026-12-31: n = 62 realised at T14 (5^58 10 20^3; several sequences realisable, data/small_k14_n62.txt), so the
  equality class n = 2 (mod 30) is not always an exception (n = 32 is). run j (SLACK=1, LOOPCOMP, TMAX 1):
  35 bases at T14+1 (bases_plus1/), all with a LOOP through the first band (verifybase_odd 140 graphs OK), orders
  55, 56, 64-71, 73-86, 91-101: every residue mod 15 except 12. T14+1 witnesses for n = 43, 57-61 (wit_plus1/).
  tools/cover14.py (data/cover14_out.txt): sp <= T+1 known for all n except n = 12 (mod 15), n >= 87. At T: only
  stored graphs n <= 75 and the families of residues 7-11 mod 15; many orders open at T. Next: T bases for the
  other residues (cap gluing gives only s = 10..14 so far), T+1 base for residue 12 (run k started).
- run k (SLACK=1, TARGET=12): bases 72, 87, 102, 117 at T14+1; 87 and 102 have a loop through the first band
  (stored in bases_plus1/). All 37 bases of bases_plus1/ have W = sp = T14+1 (tools/window14.py,
  data/window14_plus1.txt). cover14.py: every n >= 12, n != 13, has sp <= T14+1 -> T14 <= MP <= T14+1 for all n.
  Open at T: everything not covered by the stored graphs (n <= 75) and the T-families of residues 7-11 mod 15,
  except the exception classes of Theorem mp (paper-k14) and n = 32.

## 2026-12-31 (second window)
- Witnesses at T for n = 76-86, 93-102 (default sequences), 92 (5^86 10 20^5), 104 (5^97 6 20^5 21); checked in data/chk14_out.txt.
- Bases at T: run l (one band, all components) 67, 68, 70, 71, 72, 85, 86, 100, 101, 112 (72 = 5^68 20^4, so every even p >= 4);
  run m (one band, targets 2-6, 14-21 mod 30) nothing; run n (up to three bands, same targets) 92, 94, 95, 96, 107, all with a
  cap of the n=62 graph (degree-10 vertex); run o (up to three bands, targets 3, 14-16, 18-21, sources incl. 92, 104): see log.
- Status (supersedes the lines above): T for all n <= 104 outside E; T for n >= 67 in residues 2, 4-12, 17, 22-26 mod 30;
  open n >= 105 in residues 3, 14, 15, 16, 18-21 mod 30. paper-k14 complete, three reviews.
- Later the same window: witnesses n = 105, 106, 108, 109, 110 (5^97 6^(n-103) 20^5 21); run o (TARGET 3,14-16,18-21, TMAX 3)
  bases 111, 141 (residue 21); run p (TARGET 3,14-16,18-20, TMAX 3, sources up to 110): no admissible pair.
  vgen at 105 (5^98 6 20^4 21^2) and 106 (5^99 7 20^5 22, 5^98 6 7 20^5 21) ran out of time (20-25 min).
  Status: T for all n <= 122 outside E; open n >= 123 in residues 3, 14, 15, 16, 18, 19, 20 mod 30.
- run q (sources incl. the bases, TMAX 2): 1.68M caps, stopped before pairing (too large for the window).
