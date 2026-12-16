# Referee report 2 (round 2): "The 4-spread of maximal planar graphs with minimum degree five, and spherical cone metrics"

File reviewed: `problems/001-mp-spread/paper-k4/main.tex` (412 lines, revised version) with `refs.bib`, and the code and
data in `problems/001-mp-spread/extension-k4/`. Line numbers refer to the revised `main.tex`.

## Verdict

**Main theorem: correct. Recommendation: minor revision.**

I re-checked every proof line by line, and I rebuilt every construction with new code that shares nothing with the
authors' programs or referee 1's.

**What I checked**
- **Lower bound.** Lemma 3 (window), Theorem 2, Lemma 4 (dist), Corollary 3 and Proposition 5 (lower) are all
  correct as written.
- **The chordless-disc lemma (Lemma 7, `lem:local`).** The proof now holds:
  - G_d minus the open disc int S̃ is a closed disc (Schoenflies).
  - Gluing in the closed disc D gives a 2-sphere.
  - The only possible defect is a double edge between two vertices of ∂S̃, and chordlessness rules that out.
  - The links of the boundary vertices are cycles: each is an arc in G_d minus int S̃ joined to an arc in D, and with
    no double edge it has no repeated vertex.
- **The new branched-cover argument (lines 103–107).** It is correct, but one step needs a sentence (Minor 2).

**My own rebuild**
- I built `G_d` from the face list and edge permutations printed in Section 3, and `G_d^D` from the stored recipes,
  for 1 ≤ d ≤ 20 (`rebuild.py`, output `out_rebuild.txt`). Result: `bad 0`.
- For all nine families:
  - D is a closed disc in H, bounded by the stored cycle, and **chordless**.
  - φ maps consecutive vertices to consecutive vertices. It reverses the cyclic order for r = 3 and r = 5, as the
    paper says.
  - G_d^D is a simple 2-sphere with minimum degree 5.
  - The degree multiset is that of G_1^D plus 5^{8(d−1)}10^{2(d−1)}.
  - sp₄ − T₄ = ε(n), and the maximum is attained by the window [5,9].
- **Table 1.** Every column (first order, S, order of the source of D, degree sequence of G_1^D, sp − T₄) agrees with
  my computation.
- **Table 2.** All rows agree with the witness files (`witnesses.py`, `out_witnesses.txt`). All 31 witness files pass
  my simple-sphere test with minimum degree 5 and sp₄ − T₄ = ε(n).
- **Coverage.** With first orders 23, 14, 25, 16, 27, 18, 29, 30, 31 for r = 3, 4, 5, 6, 7, 8, 9, 0, 1, and
  n ≡ 2 (mod 10) covered by G_d, the uncovered orders n ≥ 12, n ≠ 13, are exactly 15, 17, 19, 20, 21. This is what the
  proof of Theorem 1 says.
- **Re-runs.**
  - `verifyfamily4.py` gives `bad 0`, for 1 ≤ d ≤ 12.
  - `mpclasses.py 400` gives the same output as in round 1.
  - The recount in the Verification section is confirmed on the six named files: 247 / 57 / 190 / 148 / 0 violations
    (`out_mpcheck_unique.txt`).

**What remains**
- Two presentation-level Major items:
  - the upper bound for nine residues can be checked only from files that the paper does not print;
  - the branched-cover statement (Corollary 3(2) and the abstract) needs a precise attribution to Izmestiev §2.3.
- One false sentence about windows (lines 316–318). It does not affect the conclusion drawn from it.
- Several small items.

## Round-1 status

| Round-1 item | Status | Comment |
|---|---|---|
| M1 Lemma 7 proof / hypothesis on φ | **Addressed** | The new "chordless" hypothesis (lines 283–285) is simpler and stronger than round 1's suggestion. The proof (296–314) is complete: disc gluing, the double-edge argument, no duplicate faces. Reversing maps are now allowed (289). Remaining problems: the windows sentence (Minor 1), and D and φ are still not printed (Major 1). |
| M2 Credit to Izmestiev | **Mostly addressed** | Theorem 7 is credited (98), the non-adjacency result is mentioned (99), and the attribution in the k = 3 remark is corrected (213–214). Not done: Remark 2.3 of Izmestiev (the two vertices do not even lie across an edge for k > 2). New: the branched-cover argument, and hence Corollary 3(2), is essentially in Izmestiev §2.3, and the paper only says "compare" (Major 2). |
| m1 Abstract wording | Addressed | Line 37. |
| m2 Citation of CSZ / self-contained bound | Addressed | Lines 58–59, 206–207, 369. |
| m3 Wrong modulus in remark | Addressed | Lines 210–212. |
| m4 Equality clause of Mondello–Panov | Partly addressed | The clause is quoted (143) and the question left open (216). It can be settled in five lines (Minor 3). |
| m5 Surface step in cover proof | Addressed | Lines 256–257. |
| m6 False antiprism claim | Addressed | Deleted; line 270. |
| m7 Allow d ≥ 1 | Adopted | Lemma 7, Table 1 and Table 2 are all updated consistently. |
| m8 Branched-cover argument | Addressed, with a gap | Lines 103–107. A reflection step is missing (Minor 2). |
| m9 Lemma 4 proof | Addressed | Lines 160–166. Correct. |
| m10 Duplicate counts | Addressed | Lines 397–402. I re-confirmed 247 / 57 / 190 / 148. |
| m11 Reproducibility of the exhaustive search | Partly addressed | vgen is named, but the paper says its "source [is] in `extension-k3`". It is actually in `extension-k2/referee1/vgen.c`. `vgen_first.sh` still calls `/tmp/k1/vg/vgen64` (Minor 5). |
| m12 Independence of the family check | Addressed | Lines 382–385. The paper now cites referee files, though (Minor 6). |
| m13 Mondello–Panov notation | Addressed | Lines 141–143. |
| m14 Order 13 without a computer | Addressed | Lines 99–101. |
| m15 Bibliography | Addressed | DDS2011 is cited. Uncited bib entries remain (BM2007, DGMS2009, KFK2018, KFK2018corr, KM2019); this is harmless. |
| m16 Author placeholder / AI statement | **Not addressed** | Lines 23 and 406–407. Must be settled before submission. |

## Issues

### Major

**Major 1. The upper bound for nine residue classes cannot be checked from the paper.**
- *Where.* Lines 316–344 (Table 1), 346–373 (Table 2 and the proof of Theorem 1).
- *Problem.*
  - Lemma 7 reduces everything to the nine graphs G_1^D. But the discs D, the maps φ and the source triangulations H
    of orders 14, 23 and 24 are only "stored with the data" (322).
  - The minimum degree of G_1^D, its degree sequence and the fact that sp₄ is attained by [5,9] are therefore
    computer facts about files that are not in the paper. The paper does say "a computer search … found" (320–322),
    so this is honest, but a reader cannot check the theorem without the repository.
  - The data are small:
    - D is H minus a small complementary disc S′ = H ∖ D of **2, 3, 5, 8, 12, 14, 16, 16, 26 faces** for
      r = 1, 0, 9, 7, 6, 5, 3, 4, 8 (`out_witnesses.txt`).
    - So G_1^D is just "I minus S, glued to H minus S′ along a 4-, 5- or 6-cycle". For r = 1 that means I minus two
      faces glued to H₂₃ minus two faces.
    - r = 3 and r = 8 use the two complementary sides of the same 6-cycle (0,1,11,21,15,5) of H₂₃.
  - Table 2 also rests on unprinted witnesses. But its rows 15, 17, 19, 20, 21 are duals of fullerenes C₂₆, C₃₀, C₃₄,
    C₃₆, C₃₈, which exist by Grünbaum–Motzkin (1963): fullerenes C_{20+2k} exist for every k ≥ 0, k ≠ 1. So these
    rows need no data at all.
- *Fix.*
  - Print H₁₄, H₂₃ and H₂₄, for example as face lists, or neighbour lists in an appendix (about 40 faces each), or as
    figures.
  - For each r, give the cycle C, the small complementary disc S′ = H ∖ D and φ. One line per family suffices.
    Describing the operation as "cut a disc from G_d and a disc from H and glue" would also make Table 1 easier to read.
  - Cite Grünbaum–Motzkin for the rows 5^{12}6^k of Table 2.
  - With this, every claim in the proof of Theorem 1 can be checked by hand, and the computer becomes only a cross-check.

**Major 2. Attribution of the branched-cover statement (Corollary 3(2) and the abstract).**
- *Where.* Lines 40–41 (abstract), 92–93, 103–107.
- *Problem.*
  - The abstract presents "a triangulation whose degrees are all divisible by 5 has order ≡ 2 (mod 10)" as a
    highlight. Lines 103–107 prove it via "G is a branched cover of the icosahedron (compare [Izm2015])".
  - But Izmestiev, *Color or cover* (arXiv:1503.00605), §2.3, sets up exactly this:
    - The boundary of the icosahedron is used as a set of "colours".
    - A proper colouring of a simply connected surface whose interior vertices have degrees divisible by 5 extends
      uniquely along paths. Obstructions come only from "platonic monodromy" around vertices.
    - For the sphere with all degrees divisible by 5 this gives a proper colouring, that is, a simplicial map to the
      icosahedron, which is a branched cover. The face count 2n − 4 ≡ 0 (mod 20) is then one line.
  - I found no published statement of the conclusion n ≡ 2 (mod 10) itself. Caro–Škrekovski–Zarb (arXiv:2610.11395,
    after Theorem 12) note only that equality needs degrees {5,10} and n ≡ 2 (mod 5). So the explicit corollary may be
    new, but its content is a one-line consequence of Izmestiev's set-up. "Compare" undersells the debt.
- *Fix.*
  - Say explicitly that the branched-cover statement follows from Izmestiev's icosahedral colourings (§2.3).
  - Present Corollary 3(2) as an immediate consequence of it (and, independently, of Theorem 2).
  - Tone down "In particular" in the abstract, or attribute it there too.
  - Also mention Izmestiev's Remark 2.3, next to his Theorem 2 on line 99: for k > 2 the two exceptional vertices do
    not even lie across an edge.

### Minor

**1. The sentence on windows after Lemma 7 is false as stated.**
- *Where.* Lines 316–318.
- *Problem.*
  - "the window [5,9] … contains 8(d−1) more vertices …, every window containing 10 but not 5 gains 2(d−1), and every
    other window gains none."
  - Every window [a, a+4] with a ≤ 5 contains 5 and gains 8(d−1). These are not "none".
  - The conclusion still holds:
    - windows [a, a+4] with a < 5 count a subset of the vertices counted by [5,9], both in G_1^D and in G_d^D;
    - a window containing 10 has at most sp(G_1^D) + 2(d−1) ≤ W₁ + 8(d−1) vertices.
- *Fix.* Write "every window containing 5 gains 8(d−1), every window containing 10 gains 2(d−1) (no window contains
  both), and every other window gains none". Then add the one-line comparison above.

**2. The branched-cover argument skips the step that keeps the development inside the icosahedral tiling.**
- *Where.* Lines 103–107.
- *Problem.* Trivial holonomy gives a developing map from the punctured sphere to S². To conclude that it is a
  *simplicial map onto I*, one also needs two facts:
  - Developing across an edge maps the adjacent triangle to the reflection of the current face in that edge's great
    circle. That reflection is again a face of I, because the great circle through any edge of I is one of its 15
    mirror planes. So the image of every face is a face of the same icosahedron.
  - The map extends over the punctures. It is then a branched covering of degree (2n−4)/20, and surjective because
    its image is open and closed.
- *Fix.* Add one sentence with these facts.

**3. The question left open in the k = 3 remark can be settled (optional).**
- *Where.* Line 216.
- *Problem.* For 5^{27}9^5, equality holds in (H), so by Mondello–Panov Theorem A the holonomy is coaxial. (I
  re-checked that Theorem A, arXiv:1505.01994, has no hypothesis on angles or holonomy and contains this clause.)
  Then:
  - ω = df/f is a meromorphic differential on the sphere.
  - Points developed to 0 or ∞ are simple poles, with residue ±ϑ. Smooth points can also be poles, with residue ±1.
    This refines referee 1's sketch, which forgot smooth poles; that does not affect the conclusion.
  - Other cone points must have integer ϑ and are zeros of order ϑ − 1. Smooth points not developed to 0 or ∞ are
    neither zeros nor poles.
  - The five points with ϑ = 9/5 must be poles. The residue sum vanishes, so (9/5)Σε ∈ ℤ, which forces all five
    signs to be equal. Hence at least 5 + 9 poles, so at least 12 zeros counted with multiplicity.
  - But 5^{27}9^5 has no cone point of integer angle ≥ 2, which is a contradiction.
  - This is consistent with the exhaustive search in `extension-k3/data/exhaust_n32.txt` (no solution).
- *Fix.* Include the argument, which gives a computer-free proof of the n = 32 exception of the k = 3 paper. Or keep
  "we leave open", but then the sentence understates what is easy.

**4. Table 2 and its caption.**
- *Where.* Lines 320, 348–366.
- *Problem.*
  - Line 320 says the discs come from "some of the triangulations of Table 2", but the order-14 source graph 5^{12}6^2
    is not a row of Table 2; it is mentioned only in the caption.
  - Rows 12 and 22 are G_1 and G_2 and are already covered by Proposition 6 (cover).
  - Rows 23 and 24 are not needed for coverage; they are there only as sources.
  - Table 2 is minimal for coverage (15, 17, 19, 20, 21), so its size is fine.
- *Fix.*
  - Either add a row 14 (the triangulation is unique: OEIS A081621 gives a(14) = 1), or split the table into
    "orders not covered by the families" and "source triangulations".
  - Change "some of the triangulations of Table 2" accordingly.

**5. Location of vgen.**
- *Where.* Lines 394–396; `extension-k4/vgen_first.sh`.
- *Problem.*
  - "source in `extension-k3`" is wrong. The source is `extension-k2/referee1/vgen.c`, as paper-k3 (line 310) says.
  - `vgen_first.sh` still hard-codes `/tmp/k1/vg/vgen64`.
- *Fix.* Correct the path, and make the script compile or point to the repository copy.

**6. Citing referee files.**
- *Where.* Lines 386–387, 392.
- *Problem.* A published paper should not point to `referee1/…` scripts as part of its verification. Anonymous
  referee material is not normally part of the record.
- *Fix.* Move the scripts into the authors' own verification folder, with an acknowledgement if desired, and describe
  them neutrally.

**7. Degree-sequence notation is ambiguous.**
- *Where.* Lines 101, 331–339, 358.
- *Problem.*
  - `$5^{19}6^29\,10$` typesets as 5¹⁹6²9 10. The "6²9" can be misread as 6^{29}, and exponent 1 is suppressed
    inconsistently: "5^{12}6" on line 101.
- *Fix.* Put a thin space between all factors, as in `5^{19}\,6^{2}\,9\,10`, or write exponent 1 always.

**8. Labelling of the icosahedron.**
- *Where.* Lines 221–226.
- *Problem.* In {i+1, i+5, i+6} with i = 5, the index i+6 = 11 means vertex 6, while 11 is also the name of the bottom
  vertex. The convention on line 226 resolves this, but it is a trap.
- *Fix.* Name the pentagons u_1, …, u_5 and ℓ_1, …, ℓ_5 with indices mod 5, or list the 20 faces explicitly. There is
  room.

**9. Wording in the proof of Lemma 7.**
- *Where.* Line 310.
- *Problem.* "its edges inside S̃ / inside D" is ambiguous.
- *Fix.* Write "interior edges of S̃ (resp. D) at it".

**10. Wording in the proof of Proposition 6 (cover).**
- *Where.* Lines 253 vs 256, 259.
- *Problem.* Line 253 says the link "is a cycle" before simplicity is proved; later it is called a "closed walk".
- *Fix.* Say "closed walk" at 253.

**11. Lemma 7 should state minimum degree 5 explicitly.**
- *Where.* Lines 292–293 and 321.
- *Problem.* The minimum-degree conclusion for G_d^D (from G_1^D) is used but never stated.
- *Fix.* Add "in particular, if G_1^D has minimum degree 5 then so does every G_d^D" to the lemma.

**12. Small cases of Mondello–Panov.**
- *Where.* Lines 139–149.
- *Problem.* The proof of Theorem 2 applies Theorem A with m = 1 or 2 singular points. Mondello–Panov's standing
  set-up has several points. Theorem A as stated has no restriction, but a reader may wonder.
- *Fix (optional).* Add one sentence: for m = 1 the holonomy is trivial and the statement is Izmestiev's Theorem 7;
  m = 2 is covered by Theorem A.

**13. Context from Caro–Škrekovski–Zarb.**
- *Where.* Lines 56–61.
- *Problem.* Caro–Škrekovski–Zarb (arXiv:2610.11395, §4, Prop. 36) already determine MP(n,5,k) = k n/(k+1) + O(√n)
  for every k. The introduction should say so, so that the contribution is clearly the exact value. The exposition
  lists the exact values for δ = 5 as open.
- *Fix.* One sentence.

**14. `\sloppy` in mid-document.**
- *Where.* Line 377.
- *Problem.* `\sloppy` placed there affects the rest of the document.
- *Fix.* Use a `sloppypar` environment around the URL paragraph, or `\linebreak` hints.

**15. Front matter.**
- *Where.* Lines 23–24, 406–407.
- *Problem.* The author placeholder, the "Draft, \today" date, and the statement that the human owner has not
  verified the proofs all remain.
- *Fix.* These must be resolved before submission.

**16. Minor style.**
- *Where.* Lines 37 and 270; Table 1, line 327.
- *Problem.*
  - "Unlike the cases k = 1,2,3" should be "Unlike the cases k = 1, 2, 3".
  - Line 270, "The case d = 1 is the icosahedron", could be merged into Proposition 6.
  - In Table 1, the column "D cut from" would read better as "source H".
- *Fix.* Make these small edits.

## Literature check (novelty and priority)

- **The exact value of MP(n,5,4).** I found no prior determination.
  - [Caro–Škrekovski–Zarb, arXiv:2610.11395](https://arxiv.org/pdf/2610.11395) gives:
    - the lower bound ⌈(kn+12)/(k+1)⌉ (Theorem 12 and the corollary after it);
    - the equality structure 5^{(4n+12)/5}10^{(n−12)/5} with n ≡ 2 (mod 5);
    - the asymptotic k n/(k+1) + O(√n) for every k (§4).

    Exact values for δ = 5 are listed as open. It does not notice the mod 10 obstruction.
  - [Caro–Škrekovski–Zarb, arXiv:2609.19762](https://arxiv.org/pdf/2609.19762) (general graphs, maximal outerplanar)
    does not treat MP(n,5,k).
  - [Caro–Lauri–Zarb, arXiv:1806.08303](https://arxiv.org/pdf/1806.08303) is the source of the problem.
- **Corollary 3(1).** This is [Izmestiev, arXiv:1503.00605](https://ar5iv.labs.arxiv.org/html/1503.00605), Theorem 7,
  proved with the 2π/5 equilateral metric. The paper now credits it.
- **Corollary 3(3).** Izmestiev's Theorem 2 and Remark 2.3 add non-adjacency, and that the two vertices are not
  across an edge.
- **Corollary 3(2) and the branched-cover statement.** The icosahedral-colouring and monodromy set-up of Izmestiev §2.3
  gives it at once (Major 2). I found no explicit published statement "all degrees divisible by 5 ⇒ n ≡ 2 (mod 10)".
- **Mondello–Panov used to constrain the degree sequences of triangulations.** I found no prior instance.
  - [Mondello–Panov, arXiv:1505.01994](https://arxiv.org/pdf/1505.01994): Theorem A is verified as quoted, including
    the equality clause, with no holonomy hypothesis.
  - [Dey, arXiv:1704.04823](https://arxiv.org/pdf/1704.04823) and
    [Izmestiev–Kusner–Rote–Springborn–Sullivan, arXiv:1207.3605](https://pdf.arxiv.org/pdf/1207.3605) (geometric
    holonomy proofs of combinatorial non-existence; Euclidean equilateral metric on the torus) are the closest
    precedents. IKRSS would be a natural additional citation.
- **Not relevant.** These searches turned up nothing relevant:
  [arXiv:2612.06466](https://arxiv.org/pdf/2612.06466) (equal-degree triangulations, hyperelliptic loci) and
  [arXiv:2403.04049](https://arxiv.org/pdf/2403.04049) (metric geometry of the icosahedron).

## Files in this folder

| file | content |
|---|---|
| `rebuild.py`, `out_rebuild.txt` | Independent rebuild of G_d (d ≤ 20) from the paper's printed data, and of all nine families G_d^D (1 ≤ d ≤ 20) from the recipes. It checks: disc and chordlessness, φ direction, simple-sphere test, minimum degree, degree multisets against Table 1, sp₄ − T₄, attainment by [5,9], and the d = 3 sequence against the stored one. Result: `bad 0`. |
| `witnesses.py`, `out_witnesses.txt` | All witness files against Table 2, and the sizes of the complementary discs H ∖ D. |
| `out_verifyfamily4.txt` | Re-run of the authors' `verifyfamily4.py` (d = 1..12): `bad 0`. |
| `out_mpclasses400.txt` | Re-run of `mpclasses.py 400`. |
| `out_mpcheck_unique.txt` | Recount on the six files named on lines 398–400: 247 / 57 / 190 / 148 / 0. |
