# Referee report 1: "The 4-spread of maximal planar graphs with minimum degree five, and spherical cone metrics"

File reviewed: `problems/001-mp-spread/paper-k4/main.tex` (379 lines) with `refs.bib`, and the code and data in
`problems/001-mp-spread/extension-k4/`. Line numbers below refer to `main.tex`.

## Verdict

**I believe the main theorem is correct.** I checked every proof line by line, and an independent recomputation
agrees with every computational claim on which the theorem rests:

- **The use of Mondello–Panov is sound.** Theorem A of Mondello–Panov (arXiv:1505.01994, IMRN 2016) says that any
  spherical metric on S^2 with conical points of angles 2πϑ_1,…,2πϑ_n satisfies
  (P) and (H) d_1(ϑ−1, Z^n_o) ≥ 1. There is no hypothesis on holonomy, on n, or on the angles being non-integer.
  Non-coaxial holonomy appears only in the converse (Theorem C), and in the extra clause "equality in (H) ⇒ the
  holonomy is coaxial". So the paper quotes the theorem correctly (line 135). The icosahedral-face metric is a valid
  spherical cone metric. Vertices of degree 5 are smooth points. The paper applies Theorem A only to the m singular
  points and then passes to Z^N by a correct argument (lines 138–141), so it does not matter whether Mondello–Panov
  allow ϑ_i = 1. (Their Definition 1.1 only requires α > 0, so it would be harmless anyway.)
- **The lower bound is correct.** I checked the window identity, Lemma 3 (window), Lemma 4 (dist),
  Corollary 3 (div5), the parity identity (eq:parity) and the case analysis of Proposition 5 (lower) by hand. I also
  checked them by an independent brute force (`lower_check.py`):
  - The Lemma 4 formula agrees with a brute-force ℓ¹ distance on 3000 random vectors.
  - The conclusions of Corollary 3 hold on 4550 vectors.
  - For 12 ≤ n ≤ 160 I enumerated a superset of the degree sequences allowed by Lemma 3 (degrees 5..20, at most 6
    vertices of degree ∉ {5,10}) and filtered by sp₄ ≤ T₄ straight from the definition. I then computed the exact
    distance by a parity DP that does not use Lemma 4. Sequences satisfying Theorem 2 exist only for
    n mod 10 ∈ {2,4,5,6}, exactly as Proposition 5 says.
- **The covers G_d are correct.** I rebuilt them from the face list and voltages printed in the paper (lines 211–226)
  with my own code (`indep_check.py`). The results:
  - The monodromy is trivial around 0 and 1, σ₁ around 2 and 10, and σ₂ around 3 and 5.
  - The readings in the faces {0,2,3} and {1,5,10} are as stated.
  - For d = 1..30, G_d is a simple sphere triangulation with degrees 5^{8d+4}10^{2d−2} and sp₄ = T₄.
- **The families G_d^D are correct.** I rebuilt them from the JSON recipes for d = 1..30, with my own simple-sphere
  test. All are simple triangulations with minimum degree 5, and sp₄ − T₄ is constant and as claimed. No chord of any
  disc D lands on an edge of I outside S.
- **The upper-bound coverage is complete.** Every n ≥ 12 with n ≠ 13 is covered:
  - n ≡ 2 (mod 10) by G_d;
  - every other residue r by its family from the first order listed in Table 1;
  - the gaps 14–41 by Table 2.

  All 31 witness files pass the authors' `checkwit4.py` and my independent test. All rows of Tables 1 and 2 agree
  with the data.

**The paper is not quite ready.**
- The disc-replacement lemma (Lemma 7, `lem:local`) is true, but its proof is too sketchy. Its hypothesis
  ("preserving the cyclic order") does not literally cover two of the nine stored families.
- Corollary 3(1) is a published theorem of Izmestiev (proved by the same method) and is not credited to him.
- There is one false side remark (G_2 is not the antiprism with two apexes).
- One numerical claim in the Verification section counts duplicates.
- A few statements need small corrections.

None of this affects the main theorem. I recommend **minor revision**, with the two "Major" items below made
compulsory.

## Re-run of the authors' programs (outputs in this folder)

| program | result | output file |
|---|---|---|
| `verifyfamily4.py` (DMAX=12) | `bad 0`; G_d ok for d ≤ 12; all 9 families ok for 3 ≤ d ≤ 12 | `out_verifyfamily4.txt` |
| `checkwit4.py data/witness4_n*.json` | 31 files, `bad 0` | `out_checkwit4.txt` |
| `mpclasses.py 400` | `{0:[False],1:[False],2:[True],3:[False],4:[True],5:[True],6:[True],7:[False],8:[False],9:[False]}` | `out_mpclasses400.txt` |
| `mpcheck.py` on k2/k3/k4 data | 0 violations; see the Minor issue on the Verification section for the 260/211 count | `out_mpcheck_unique.txt` |

## Independent checks written for this report

- `indep_check.py` (output `out_indep_check.txt`): this code shares nothing with `icocover.py`, `coverglue.py` or
  `verifyfamily4.py`. It does the following:
  - builds I from the paper's face list and G_d from the paper's voltages;
  - computes the monodromy around every vertex of I;
  - runs a simple-sphere test: no degenerate or repeated faces, every vertex pair in exactly 0 or 2 faces (which
    rules out multi-edges), every link a single cycle through all neighbours, connected, χ = 2;
  - checks G_d for d = 1..30;
  - for each family: checks ∂S = cyc, that S has no interior vertex, and that S avoids {0,1,2,3,5,10}; works out the
    orientation of φ; checks the chords of D against the edges of I outside S; builds G_d^D for d = 1..30.
  - Result: `bad 0`.
- `lower_check.py` (output `out_lower_check.txt`): the brute force of Lemma 4, Corollary 3, Lemma 3 and
  Proposition 5 described above.
- `witness_check.py` (output `out_witness_check.txt`): the independent test on all witness files, plus comparison
  with Table 2.
- `g2_structure.py` (output `out_g2_structure.txt`): the structure of G_2 (see the Minor issue on line 257).
- `mpcheck_unique.py` (output `out_mpcheck_unique.txt`): the recount of the Verification-section statistics.

## Issues

### Major

**M1. Lemma 7 (`lem:local`): the proof is incomplete as written, and the hypothesis on φ is too narrow for the
data.**
- *Where.* Lines 271–289. Also lines 291–296 and the recipes `data/family4_mod3.json` and `family4_mod5.json`.
- *Problem.* There are three gaps.
  1. The proof says that being a triangulation "is decided by the links of the vertices of ∂S̃ and of D and by the
     absence of new double edges between vertices of ∂S̃". It then says "the Euler characteristic does not change
     when a disc is replaced by a disc". Euler characteristic alone does not show that G_d^D is a sphere, and the
     actual criterion is never stated. The argument also never says why only pairs in ∂S̃ can produce a double edge,
     or why the faces of D cannot clash with other sheets.
  2. The facts that make the lemma true are all available but left implicit:
     - ∂S̃ is a simple cycle (sheet-0 copies of distinct unbranched vertices are distinct), so G_d minus the open disc
       int S̃ is a closed disc, and gluing in the closed disc D gives a sphere.
     - S₄, S₅, S₆ have no interior vertices.
     - Every edge of G_d with both ends in ∂S̃ is the sheet-0 copy of an edge of I. These ends are unbranched and
       all their edges carry the identity voltage.
     - So the only possible defect is a chord of D whose ends φ-correspond to an edge of I that is not an interior
       edge of S. That set of edges does not depend on d.
     - A chord of D between consecutive vertices of C is impossible because H is simple.
     - Two distinct faces on the same three vertices cannot occur once there are no double edges and more than two
       faces.
  3. The lemma requires φ to *preserve* the cyclic order. The stored recipes for r = 3 and r = 5 use the reversing
     maps `[0,5,4,3,2,1]` (checked in `indep_check.py`: "phi reversing"). The argument works equally well for
     reversing maps, but as stated the lemma does not cover these two families.
- *Fix.*
  - Rewrite the proof along the lines of point 2. State the criterion explicitly: G_d^D is a triangulation iff no
    chord of D maps under φ to an edge of I outside int S. Note that for all nine families D has no chord at all
    (verified).
  - Replace "preserving the cyclic order" by "mapping consecutive vertices of C to consecutive vertices of ∂S̃" (or
    "preserving or reversing").
  - Delete the Euler-characteristic sentence or replace it with the disc-gluing argument.

**M2. Corollary 3(1) (and the method) is Izmestiev's Theorem 7 and must be credited.**
- *Where.* Lines 83–101 (Theorem 2 and Corollary 3), line 160, line 203.
- *Problem.* Izmestiev, "Color or cover" (arXiv:1503.00605), Theorem 7 states: "There is no triangulation of the
  sphere with the degrees of all vertices except one divisible by 5." He proves it exactly as here: every triangle is
  made a spherical equilateral triangle with angles 2π/5, and the developing map is used. His Theorem 2 (with
  Remark 2.3) also shows, for k = 5, that the two exceptional vertices in Corollary 3(3) are not adjacent and do not
  lie across an edge. The paper cites Izmestiev only for the alternative proof of part (2), so the reader will think
  part (1) and the icosahedral-metric idea are new. Line 203 also says the cases p₉ = 1, 3 of the k = 3 problem
  "were ruled out by computer" in the companion paper. But p₉ = 1 (5^{15}9^1) is also excluded by
  Dutour Sikirić–Deza–Shtogrin Theorem 1 (as paper-k3 itself says, line 79 there) and by Izmestiev Theorem 7.
- *Fix.*
  - State that Corollary 3(1) is Izmestiev's Theorem 7, and that the icosahedral metric already appears there.
  - Mention his non-adjacency result next to part (3).
  - Correct the attribution on line 203.

### Minor

1. **Abstract wording**
   - *Where.* Line 37.
   - *Problem.* "the lower bound fails for infinitely many orders" reads as if the lower bound were false.
   - *Fix.* Write "the lower bound is not attained for infinitely many orders".

2. **Citation of Caro–Škrekovski–Zarb**
   - *Where.* Line 58 (and 31, 197, 345).
   - *Problem.* In arXiv:2610.11395 the displayed consequence MP(n,5,k) ≥ ⌈(kn+12)/(k+1)⌉ (k ≥ 1) follows
     Theorem 12, whose part (i) is stated "for every k > 1". This is harmless for k = 4. Also, the paper does not
     need the citation at all: the proof of Lemma 3 shows sp(G,4) ≥ W ≥ T₄(n) for *every* triangulation with
     minimum degree 5, because the right side of (eq:window) is non-negative.
   - *Fix.* Cite "Theorem 12(i) and the inequality displayed after it". Note on lines 197 and 345 that the bound
     T₄ is also reproved in Lemma 3, so the lower bound is self-contained.

3. **Remark after Proposition 5: wrong modulus**
   - *Where.* Lines 200–201.
   - *Problem.* "For n ≡ 2 (mod 10) … the order n ≡ 7 (mod 10) is impossible for them" contradicts itself. The case
     meant is s(n) = 0, that is, n ≡ 2 (mod **5**). That is also exactly what Lemma 3 gives directly, so "the proof
     shows more" overstates it.
   - *Fix.* Write "For n ≡ 2 (mod 5) Lemma 3 shows that the triangulations attaining T₄(n) are exactly those with
     all degrees in {5,10}; by Corollary 3(2) they exist only for n ≡ 2 (mod 10)."

4. **Remark on k = 3: suggested strengthening (optional, but worth checking)**
   - *Where.* Lines 202–204.
   - *Problem.* The remark says Theorem 2 "does not exclude p₉ = 5". However, Theorem A of Mondello–Panov also says
     that **equality in (H) forces coaxial holonomy**, and for 5^{27}9^5 the distance is exactly 1. Here is my
     sketch (the author should verify it):
     - With coaxial holonomy, ω = df/f is a single-valued meromorphic differential with simple poles. The points of
       non-integer angle must be poles, with residues ±ϑ, and the residues sum to 0.
     - Zeros of ω are cone points of integer angle at least 2, and #zeros = #poles − 2.
     - For five points with ϑ = 9/5, the condition (9/5)Σε ∈ ℤ forces all five signs equal. So there are at least
       5 poles, hence at least 3 zeros, which would be extra cone points of integer angle. There are none.
     - Hence 5^{27}9^5 does not exist, which would give a computer-free proof of the case the k = 3 paper settles by
       computer.

     As a sanity check, the same argument correctly allows 5^{12}6^2 (two poles with opposite residues 6/5, no
     zeros), and that triangulation exists.
   - *Fix.* Mention the equality clause of Mondello–Panov Theorem A, and either include this argument or soften
     "does not exclude".

5. **The proof of Proposition 6 (cover) leaves out one step**
   - *Where.* Lines 243–244.
   - *Problem.* "Euler characteristic is 2, so G_d is a sphere" omits the step that G_d is a closed connected
     surface (each edge lies in two faces, and the link of a vertex over y is a 5ℓ-cycle).
   - *Fix.* Add one clause saying so. With that, χ = 2 gives the sphere (non-orientable surfaces have χ ≤ 1).

6. **G_2 is not the 10-gonal antiprism with two apexes**
   - *Where.* Line 257.
   - *Problem.* G_2 is the double cover branched at vertices 2 and 10 of I, which are at distance 2 with two common
     neighbours. Its two degree-10 vertices are at distance 2 and have **4 common neighbours**. In the antiprism
     with two apexes (the double cover branched at antipodal vertices), the apexes are at distance 3 with no common
     neighbour (`g2_structure.py`). So these are two different 5^{20}10^2 triangulations.
   - *Fix.* Delete the claim, or say "d = 2 is the double cover of I branched at two vertices at distance 2".

7. **The restriction d ≥ 3 is unnecessary (optional simplification)**
   - *Where.* Lines 268, 271–276, 291–296 and both tables.
   - *Problem.* Lemma 7 holds for every d ≥ 1. The counts 8(d−3) and 2(d−3) remain correct for d = 1, 2, because
     G_1 = I and G_2 = 5^{20}10^2. I verified all nine families for d = 1, 2 (`out_indep_check.txt`). Their first
     orders become 23, 14, 25, 16, 27, 18, 29, 30, 31 for r = 3, 4, 5, 6, 7, 8, 9, 0, 1.
   - *Fix (optional).* Allow d ≥ 1. Table 2 then only needs n ∈ {12, 15, 17, 19, 20, 21, 22}, or fewer.

8. **The claim that degrees divisible by 5 give a branched cover has no argument**
   - *Where.* Lines 99–101.
   - *Problem.* "a triangulation all of whose degrees are divisible by 5 is a branched cover of the icosahedron" is
     stated without proof.
   - *Fix.* Add one sentence: all cone angles are multiples of 2π, so the local holonomies are trivial. The
     fundamental group of the punctured sphere is generated by loops around the punctures, so the developing map is
     a global simplicial map onto I.

9. **Proof of Lemma 4: one phrase is ambiguous**
   - *Where.* Lines 153–156.
   - *Problem.* "the other neighbour of x_v" is ambiguous when δ_v = 0.
   - *Fix.* Write the cost as Σ_v δ_v + Σ_v (|x_v − y_v| − δ_v). Note that each term of the second sum is 0 if
     y_v = r_v, at least 1 − 2δ_v if y_v − r_v is odd, and at least 2 otherwise; then minimise under the parity
     constraint.

10. **The statistics in the Verification section count duplicates**
    - *Where.* Lines 366–369.
    - *Problem.*
      - "of the 260 sequences found not to be realisable, 211 are excluded by it" counts sequences with
        multiplicity. To reproduce 260/211 one has to run `mpcheck.py` on `extension-k2/data/small_k2.txt`,
        `extension-k3/data/small_k3.txt`, `extension-k3/data/mod4.txt`, `extension-k4/data/small_k4.txt`,
        `small_k4b.txt` and `holocheck_n22.txt`, and these files overlap: n = 29 is in both k4 files, and the k = 2,
        3, 4 small searches share sequences.
      - On **distinct** degree sequences I get 247 sequences: 57 realisable, 190 not realisable, of which **148**
        are excluded by Theorem 2, with 0 violations (`mpcheck_unique.py`).
      - The paper also does not say that `extension-k3/data/mod4.txt` is included.
    - *Fix.* Report counts on distinct sequences and list the files used.

11. **Reproducibility of the exhaustive search**
    - *Where.* Lines 364–365.
    - *Problem.*
      - The search used `vgen` through `vgen_first.sh`, which hard-codes `/tmp/k1/vg/vgen64`, a path that does not
        reproduce.
      - The n = 31 run in `small_k4b.txt` is unfinished (no closing line). The paper claims only n ≤ 30, which is
        fine.
      - Neither run is needed for the theorem.
    - *Fix.* Name the program (vgen or tri_seq), point to its source in the repository, and drop the `/tmp` path.

12. **Independence of the family check is overstated**
    - *Where.* Lines 356–359.
    - *Problem.* `verifyfamily4.py` builds G_d and G_d^D by `exec`-ing code from `coverglue.py` and `icocover.py`.
      Only the triangulation test is written separately.
    - *Fix.* Say so. The independent rebuild in this folder (`indep_check.py`) could be added to the repository.

13. **Mondello–Panov notation and content**
    - *Where.* Lines 19 and 135.
    - *Problem.* Mondello–Panov write Z^n_o, defined by ‖m‖₁ odd, which is equivalent to an odd coordinate sum. It
      would also help to quote that their Theorem A carries no holonomy hypothesis and includes the equality clause
      (see item 4).
    - *Fix.* Add a footnote or a parenthetical.

14. **Small consequence worth stating (optional)**
    - *Where.* Line 60.
    - *Problem.* None in the text. But the nonexistence of a minimum-degree-5 triangulation of order 13 follows from
      Corollary 3(1): Σ(deg − 5) = 1 forces 5^{12}6^1.
    - *Fix.* A one-line remark would make this point computer-free.

15. **Bibliography**
    - *Where.* `refs.bib`.
    - *Problem.* I checked the following and they agree with the sources:
      - MP2016: IMRN 2016, no. 16, 4937–4995, doi 10.1093/imrn/rnv300, arXiv:1505.01994. Theorem A is quoted
        correctly.
      - CSZ2026planar: title and authors as on arXiv:2610.11395.
      - Izm2015: "Color or cover", I. Izmestiev, arXiv:1503.00605, no journal reference listed.
      - OEIS A081621: name "Number of n-node triangulations of the sphere with minimal degree 5", with terms
        a(12) = 1 and a(13) = 0.
      - BM2005: matches the ANU record.

      I could not reach the "Problem 2" wording of CLZ2019. The project notes (`01-selection.md`) quote it as
      "Determine MP(n,δ,k) for δ = 3,4,5 and k ≥ 0". `refs.bib` also contains uncited entries (DDS2011, KFK2018,
      etc.); bibtex ignores them.
    - *Fix.* If item 4 or M2 is adopted, cite DDS2011. Otherwise no change is needed.

16. **Not ready for submission as it stands**
    - *Where.* Line 23 (author placeholder) and lines 373–374 (the AI statement says the proofs are unverified by
      the human account owner).
    - *Problem.* These two items must be settled before submission.
    - *Fix.* Fill in the author, and have the human owner verify the proofs.

## Things I checked and found correct (no action needed)

- (eq:window) and its derivation (line 111).
- Lemma 3: s(n) ∈ {0,…,4}, s ≡ n − 2 (mod 5), all degrees at most 14.
- r_v and δ_v for degrees 5..14.
- Conditions (a) and (b).
- The parity identity (eq:parity), checked directly: n + Σr ≡ n₅+n₆+n₇+n₁₃+n₁₄ ≡ n₆+n₉+n₁₁+n₁₄.
- The list of partitions excluded by (b).
- The residue bookkeeping s = 0, 2, 3, 4 ↦ n ≡ 2, 4, 5, 6 (mod 10).
- The icosahedron labelling.
- The monodromy words around 0 and 1.
- The branch counts ⌊d/2⌋ + ⌊(d−1)/2⌋ = d − 1.
- The double-edge argument: the only branch–branch edges are 2–3 and 5–10, and σ₁ and σ₂ share no transposition.
- Discs S₄, S₅, S₆: their boundary cycles, no interior vertices, and that they avoid {0,1,2,3,5,10}.
- The windows argument after Lemma 7.
- Table 1: S, the source of D, the degree sequences and sp − T₄, all against the JSON recipes.
- Table 2: against the witness files.
- Coverage of every n ≥ 12 with n ≠ 13.
- T₄(n+10) = T₄(n) + 8.

Sources consulted: [arXiv:1505.01994 (ar5iv)](https://ar5iv.labs.arxiv.org/html/1505.01994),
[arXiv:1704.04823](https://arxiv.org/pdf/1704.04823) (Dey: bibliographic data and restatement of Mondello–Panov
Theorem A), [arXiv:2610.11395](https://arxiv.org/pdf/2610.11395),
[arXiv:1503.00605](https://www.arxiv.org/abs/1503.00605) and its [ar5iv text](https://ar5iv.labs.arxiv.org/html/1503.00605),
[OEIS A081621](https://oeis.org/A081621/internal), [arXiv:1806.08303 (ar5iv)](https://ar5iv.labs.arxiv.org/html/1806.08303)
(problem list not reachable).
