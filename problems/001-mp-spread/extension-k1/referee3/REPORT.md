# Referee report 3: MP(n,5,1) candidate theorem (extension-k1)

Scope: everything was done locally in /tmp/referee3 (repo copied to /tmp/referee3/ext). The repo was not modified, nothing was installed and the network was not used. My own code is in /tmp/referee3/mine/:
- sphere.py: verifier. It checks faces are non-degenerate and distinct, labels are 0..n-1, every edge lies in exactly 2 faces, every vertex link is one cycle, the graph is connected, and V-E+F=2. It also reports degrees and sp_1.
- myinsert.py: insertion with a different algorithm from insert_band.py. The two sides are found as the components of G - R1, the bands are extracted from the face set, and the code checks B12 = shift(B01) and that R1 has no chords.
- gen5.c / gen57.c: an independent exhaustive generator.
- mycanon.py: my own canonical form and automorphism count.
- coverage.py: builds a witness for every n and checks it.

## Overall verdict
I found no mathematical error and no counterexample. Every claim I tested held up. I have a few small wording points about how the lemma is stated in NOTES.md (listed at the end).

## 1. Ring-8 insertion (Lemma B for ring length m): no problem found
- **R1 separating and induced.** In both examples (n=38 type t8_115, n=42 type t8_0), with R0=0..7, R1=8..15 and R2=16..23:
  - the three rings are disjoint and each is a cycle in G;
  - R1 has no chords;
  - G - R1 has exactly 2 components, with R0 in one and R2 in the other;
  - every face has a vertex off R1;
  - face split: lower/upper = 30/42 for n=38 and 34/46 for n=42.
- **Same band type.** In both examples B01 and B12 each have exactly 16 faces, and B12 equals B01 shifted by +8 (as vertex sets).
  - B01 is a genuine annulus: 32 edges, of which 16 are ring edges, all between consecutive vertices and each in 1 face; the 16 cross edges are each in 2 faces.
  - The same holds for the ring-4 bases 31, 32 and 33.
- **Proof for general m and all t.** G_t is the lower disk, then t copies of the annulus B01, then the upper disk, glued along m-cycles. The gluing maps match the original R1 gluing exactly, because B12 = phi(B01).
  - The result is a sphere: disks plus annuli.
  - A repeated edge or face would need both endpoints (or all three vertices) on one shared ring. Ring edges inside each piece are consecutive only: R1 is induced in G, and B01 has only consecutive ring edges. No face lies on a single ring because m ≥ 4. So no multi-edges and no duplicate faces arise for any t.
  - Degrees are local. Each ring vertex has degree 2 + c_lo(i) + c_up(i), and this is the same for R1, every N_k and N_t.
  - Each band adds m vertices, 3m edges and 2m faces, so the Euler characteristic is unchanged.
  - So the claim holds for all t, not only t ≤ 10. Nothing in the argument depends on m except m ≥ 4.
- **Wording point.** NOTES says the proof "only uses that the band is period 1 and R0∩R2=∅". What it actually uses is (a) B(R1,R2) = shift of B(R0,R1) with aligned labels and (b) R1 induced. Both hold in the examples. The lemma's hypothesis for m=8 should be stated that way.
- **Computation.** `python3 myinsert.py <file> 8 20` for t=1..20 on both examples: every G_t passed my verifier.
  - Each band adds exactly {5^4, 7^4}.
  - sp_1 = (n+12)/2 for n = 46, 54, …, 198 (from 38) and n = 50, 58, …, 202 (from 42).
- **Cross-check of the repo's own pipeline.** insert_band.py + orient_check.py + compiled verify.c at t = 1, 5, 10, 20 agree.
- **Ring-4 bases.** The same check with t=1..20 on bases 31, 32 and 33 passes: +{5^2, 7^2} per band, sp_1 = T(n). base_n30_x and base_n34_x give T(n)+1 as expected; they are superseded and not needed.

## 2. Base examples: no problem found
My verifier on the data files:

| example | n | degrees | n5 | sp_1 = (n+12)/2 |
|---|---|---|---|---|
| n30_57_example.json and all 336 lines of n30_57_labelled.txt | 30 | 5^21 7^9 | 21 | 21 |
| n34 (json and the labelled txt, same face set) | 34 | 5^23 7^11 | 23 | 23 |
| n38 (json and txt, same face set) | 38 | 5^25 7^13 | 25 | 25 |
| n42 | 42 | 5^27 7^15 | 27 | 27 |

- All are simple simplicial spheres.
- I also brute-force checked 3-connectivity for every witness with n ≤ 60: all pass.
- All small_n*.json and base_n3*.json files also pass, with the sp_1 values claimed in NOTES.

## 3. Coverage: no gap found
coverage.py builds a witness for every n in {12} ∪ [14, 260] and checks it with my verifier:
- n=12: icosahedron.
- n=14..29: small_n*.json (with the _k1 files for n=15 and 17).
- n=30 and 34: the {5,7} examples.
- n ≢ 2 (mod 4), n ≥ 31: base 31/32/33 + 4t, using base n % 4 = 3/0/1 respectively.
- n ≡ 6 (mod 8), n ≥ 38: 38 + 8t. n ≡ 2 (mod 8), n ≥ 42: 42 + 8t.

Result: 0 mismatches against T(n) + [n ∈ {14, 15, 17, 18, 22, 26}]. Beyond 260, the all-t argument in item 1 applies. The residue classes cover every n ≥ 12 except 13.

## 4. n = 15 and 17 nonexistence (exhaustiveness): no problem found
- **Code review of tri_seq.c.**
  - Starting from the full wheel around a vertex of maximum degree is without loss of generality: a vertex link in a simplicial sphere is a cycle of distinct vertices.
  - Branching over the other face on the chosen open edge is complete. Every existing label and one fresh label are tried; fresh labels are interchangeable.
  - A non-closed vertex always has an open edge. cnt ≤ 2 keeps links as disjoint paths, and a cycle can only appear through the closure check, which requires L = deg.
  - The pruning rules are all valid for any partial subcomplex of an N-vertex sphere with the target degree sequence: GE[k] ≤ TG[k], since degrees only grow; CL[d] ≤ TC[d]; deg ≤ HI; faces ≤ 2N-4; edges ≤ 3N-6. Per-vertex GE checks within one face are only weaker, not wrong.
  - Accepting at "all closed, nv=N, F=2N-4" gives a connected closed surface with χ=2.
  - MAXN=64 with a uint64 bitset is safe for N ≤ 64.
- **Rerun.** allseq.py + tri_seq with FACES, then canon.py: isomorphism-class totals for n=12, 14..21 are 1, 1, 1, 3, 4, 12, 23, 73, 192 (n=13: none). Minimum sp_1 per n:

  | n | 12 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
  |---|---|---|---|---|---|---|---|---|
  | min sp_1 | 12 | 14 | 15 | 14 | 16 | 16 | 16 | 16 |

- **Independent generator (gen5.c).** It differs from tri_seq in four ways: it starts from a single labelled triangle, picks the lowest-labelled open vertex, has no degree-sequence pruning (only min degree 5, deg ≤ N-7, F/E bounds and an excess bound), and uses my own canonical form.
  - n=13: 0 triangulations.
  - n=12, 14..20: 1, 1, 1, 3, 4, 12, 23, 73 isomorphism classes.
  - For every n, the labelled count equals Σ 6F/|Aut| exactly (for example 189 at n=17, 9267 at n=20). This is the identity a complete search over rooted triangulations must satisfy.
  - For n = 14..20 the canonical class sets are identical to tri_seq's (cmp.py: True for every n).
  - n=15: the only triangulation is 5^12 6^3, so MP = 15.
  - n=17: 3 × 5^12 6^5 and 1 × 5^13 6^3 7, so the minimum sp_1 is 16 and MP = 16.
  - The 5^12 6^k counts match the fullerene isomer counts (1, 1, 1, 2, 3, 6, 6, 15 for n = 12, 14, …, 20). The 15 classes of 5^12 6^8 at n=20 are the 15 C36 isomers.
- **{5,7} nonexistence (relevant for n = 14, 18, 22, 26).**
  - gen57 (gen5 restricted to degrees {5,7}) finds 0 for n = 14, 18, 22, 26 (n=26: 1.1×10^8 nodes, 2.6 min).
  - It finds classes for n = 16 (1), 20 (2) and 24 (13), with labelled counts matching Σ 6F/|Aut|.
  - tri_seq agrees: 0 for 5^17 7^5 and 5^19 7^7.

## 5. Final formula and boundary cases: no problem found
- I rederived Lemma A: 2(n5+n6) = n + 12 + n6 + Σ_{d≥8}(d-7).
  - For even n, equality holds exactly when all degrees are in {5,7}; then n5 - n7 = 12, so sp_1 = n5.
  - For odd n the bound rounds up to (n+13)/2.
- The bound T(n) is attained for n = 12, 16, 19, 20, 21, 23, 24, 25, 27, 28, 29 and for all n ≥ 30.
- T(n)+1 is forced and attained for n = 14, 18, 22, 26 (no {5,7} triangulation exists; examples reach (n+14)/2).
- T(n)+1 is also forced and attained for n = 15 and 17 (exhaustive search above).
- n=13 has no triangulation, so excluding it is correct.

## Minor wording points (not errors)
- NOTES' ring-8 sentence should state the hypothesis as "B(R1,R2) = label shift of B(R0,R1), and R1 induced", not "period 1".
- The no-multi-edge step in the Lemma B sketch should say that each band's ring edges are consecutive only (B01 is an annulus with no ring chords). I checked that this holds.
- The header of NOTES.md ("checked only to t ≤ 30") and the earlier candidate theorem (b) are stale.
- k1family.py still uses the old target with +1 for every n ≡ 2 (mod 4). That is harmless, because it is only applied to the superseded bases 30_x and 34_x.
