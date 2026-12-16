# Referee report 3 (round 3): "The 4-spread of maximal planar graphs with minimum degree five, and spherical cone metrics"

File reviewed: `problems/001-mp-spread/paper-k4/main.tex` (475 lines) and `refs.bib`. Line numbers below refer to this
version. Scripts and outputs are in this folder. No file outside `referee3/` was modified.

## Verdict

**Ready to release as an AI-generated preprint, after one attribution fix (Major 1) and a two-minute typographic fix
(Minor 1).** I found no mathematical error.

- **Theorem 1 is correct.** It is fully supported by hand-checkable data printed in the paper.
- **The new Proposition `prop:p9` (no triangulation 5^27 9^5) is correct.** Its use of the equality clause of
  Mondello–Panov Theorem A is legitimate. The argument is longer than necessary (Minor 2), and two sentences should be
  tightened (Minor 3).
- **The Appendix is complete and correct.** I parsed it directly from `main.tex`, without using the JSON files.
  - All nine graphs G_1^D, and G_d^D for d ≤ 5, are simple sphere triangulations with minimum degree 5.
  - Every row of Table `tab:families` is reproduced exactly.
- **All round-1 and round-2 items are addressed,** except the front-matter placeholders. Those are a release decision,
  not a mathematical issue.
- **The remaining Major issue is priority.** Corollary 3(2) (all degrees divisible by 5 ⇒ n ≡ 2 mod 10) is a classical
  congruence, attributed in the literature to Grünbaum and to Fisk (1977). The paper does not credit them.

## 1. Proposition `prop:p9` and the equality clause (lines 214–245)

**The source text.** I fetched Mondello–Panov, arXiv:1505.01994 (ar5iv):
- **Theorem A**, verbatim in substance: "Suppose there exists a sphere S with a spherical metric with conical
  singularities of angles 2πϑ_1,…,2πϑ_n." Then (P) holds and (H) d_1(ϑ−1, Z^n_o) ≥ 1. Then: "Moreover, if equality in
  (H) is attained, then the holonomy of the metric is coaxial." There is no hypothesis on n, on the angles, or on the
  holonomy.
- **Definition 1.6:** "A representation ρ in SO(3,ℝ) is coaxial if its image consists of rotations about the same
  axis." Trivial holonomy is therefore (vacuously) coaxial.
- **Remark 1.7** repeats that equality forces coaxial holonomy.
- **Conclusion.** The paper's description (lines 143–147, 232–234) is accurate.

**Step-by-step check of the proof.**

| Step (line) | Check | Status |
|---|---|---|
| distance = 1 (230–232) | The cone points are the five ϑ = 9/5 points, r = (1,…,1) with odd sum, Σδ = 5·1/5 = 1. Lemma `lem:dist` applies to any vector in (1/5)Z^m. | correct |
| coaxial ⇒ holonomy in {z ↦ e^{iθ}z} after conjugation (232–234) | The holonomy lies in SO(3) = PSU(2). Rotations about the axis through 0 and ∞ are exactly z ↦ e^{iθ}z; z ↦ a/z is *not* in this group. | correct |
| ω = df/f single-valued (234–235) | f∘γ = e^{iθ}f gives d(e^{iθ}f)/(e^{iθ}f) = df/f. At this point ω is defined only on the *punctured* sphere; meromorphy at the cone points comes two sentences later (Minor 3b). | correct, order of statements |
| normal form f = M(w^ϑ) (235–236) | This is the standard local model of a spherical cone point of angle 2πϑ: w is a conformal coordinate centred at p, M ∈ PSU(2). It holds for every ϑ > 0. No reference is given (Minor 3c). | correct |
| local holonomy fixes {0,∞} (236–238) | The deck transformation around p acts by M∘R_{2πϑ}∘M^{-1}, the rotation by 2πϑ about M(0), with fixed points {M(0), M(∞)}. It is ≠ id since 9/5 ∉ Z, and it lies in the coaxial group, whose non-trivial elements fix exactly {0,∞}. So M(0) ∈ {0,∞}, M(z) = az or a/z, and ω = ±ϑ dw/w + holomorphic, residue ±ϑ. The sentence compresses "lies in the holonomy group" into "therefore" (Minor 3a). | correct |
| trivial holonomy | It cannot occur, because the local holonomy at a cone point is non-trivial (the same sentence). So the choice of axis is forced and the argument does not depend on it. | handled |
| smooth points (239–240) | f is a local biholomorphism (local orientation-preserving isometry). Where f(p) = 0, ω has a simple pole with residue +1; where f(p) = ∞, residue −1; elsewhere ω is holomorphic and ≠ 0. This includes the degree-5 vertices. | correct |
| residue sum (240–243) | (9/5)Σε_i ∈ Z ⇒ Σε_i ≡ 0 (mod 5). Σε_i is odd and |Σε_i| ≤ 5, so all five signs are equal, and at least 9 smooth poles are needed. | correct |
| degree count (243–244) | deg(ω) = −2 on P¹ gives #poles − #zeros = 2. Here there are ≥ 14 poles and no zeros. | correct |

**Sanity test on known examples** (`coaxial_test.py`, output `out_coaxial_test.txt`).
- **What the script does.**
  - Encodes the general form of the argument. Non-integer cone points are poles with residue ±ϑ. Integer cone points
    with ϑ ≥ 2 are zeros of order ϑ−1 or poles with residue ±ϑ. Smooth points are poles with residue ±1 or regular. It
    then requires #poles = #zeros + 2 and Σ residues = 0.
  - Computes the distance exactly with a parity DP that does not use Lemma `lem:dist`.
- **The named examples.**
  - 5^12 6^2: distance 1. The argument is satisfiable: two poles with residues ±6/5 and opposite signs, no zeros.
  - 5^20 6^2 10^2: distance 1. Satisfiable: the two degree-10 vertices are simple zeros, and there are 4 poles.
  - 5^19 6^2 9 10: distance 6/5. The equality clause does not apply.
  - 5^12 and 5^20 10^2: distance 1, satisfiable.
  - 5^27 9^5: not satisfiable, as the paper says.
- **On all 247 distinct sequences decided by exhaustive search** (the six files named on lines 434–437):
  - 59 have distance exactly 1.
  - All **23 realisable** ones pass the test. **No contradiction.**
  - Of the 36 non-realisable ones, the argument excludes **30**.
- **Conclusion.** The reasoning does not over-exclude, and it is consistent with every exhaustive search in the
  project.
- **Literature.** This is the necessary part of Eremenko's characterisation of co-axial metrics (A. Eremenko,
  "Co-axial monodromy", Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) XX (2020) 619–634, arXiv:1706.04608, Theorem 1,
  conditions (5)–(6)). For 5^27 9^5, Eremenko's condition (5) forces k′ = 9, and then (6) gives k″ = 0 − 5 − 9 + 2 < 0.

## 2. The Appendix, parsed directly from main.tex

`appendix_check.py` (output `out_appendix_check.txt`, ends with **`bad 0`**) reads `main.tex` with regular
expressions. It parses:
- the icosahedron face list (`gather*`);
- S_4, S_5, S_6 and their boundary cycles (`align*`);
- the face lists of H_14, H_23 and H_24;
- the appendix table (r, H, C, faces of H∖D, φ);
- Table `tab:families`.

It uses no JSON file. It builds G_d from the printed permutations σ_1, σ_2, τ = σ_2σ_1, with π_01 applied from {0,1,2}
to {0,1,5}. Its own simple-sphere test checks: no repeated or degenerate face; every vertex pair in 0 or 2 faces; every
link a single cycle; connected; χ = 2. Results:

**The building blocks.**
- I is the icosahedron (5^12).
- S_4, S_5, S_6 are discs with the printed boundary cycles. They have no interior vertex and avoid {0,1,2,3,5,10}.
- H_14 = 5^12 6^2, H_23 = 5^19 6^2 9 10 and H_24 = 5^20 6^2 10^2 are simple sphere triangulations, as printed.
- G_d (d ≤ 8) is a simple sphere with degrees 5^{8d+4} 10^{2d−2} and sp_4 = T_4.

**For each of the nine rows of the appendix table:**
- every listed face of H∖D is a face of H;
- D and H∖D are both discs bounded by C;
- **D is chordless**;
- |C| = |∂S| and S agrees with the Table;
- φ is a bijection onto ∂S taking consecutive vertices to consecutive vertices. It reverses the listed order for r = 3
  and 5, and preserves it otherwise, as line 424 says.

**For G_d^D, d = 1,…,5:**
- it is a simple sphere triangulation with minimum degree 5;
- sp_4 is attained by [5,9];
- sp_4 − T_4 = ε(n);
- the degree multiset grows by 5^{8(d−1)} 10^{2(d−1)}.

**For d = 1, against Table `tab:families`:** the first order, S, H, the degree sequence and sp − T_4 agree **in every
row**:

| r | H | \|C\| | \|H∖D\| | \|D\| | φ | n(G_1^D) | degrees | sp−T_4 |
|---|---|---|---|---|---|---|---|---|
| 3 | H23 | 6 | 16 | 26 | rev | 23 | 5^19 6^2 9 10 | 1 |
| 4 | H14 | 6 | 16 | 8 | pres | 14 | 5^12 6^2 | 0 |
| 5 | H24 | 6 | 14 | 30 | rev | 25 | 5^21 6^2 10 11 | 0 |
| 6 | H14 | 6 | 12 | 12 | pres | 16 | 5^14 7^2 | 0 |
| 7 | H23 | 6 | 8 | 34 | pres | 27 | 5^21 6^4 10 11 | 1 |
| 8 | H23 | 6 | 26 | 16 | pres | 18 | 5^16 8^2 | 1 |
| 9 | H23 | 5 | 5 | 37 | pres | 29 | 5^22 6^4 7 10 11 | 1 |
| 0 | H23 | 5 | 3 | 39 | pres | 30 | 5^24 6^2 7^2 10 12 | 1 |
| 1 | H23 | 4 | 2 | 40 | pres | 31 | 5^24 6^4 8 10 12 | 1 |

**Table `tab:small`.**
- Every row satisfies the handshake identity and has sp_4 − T_4 = ε(n).
- The H_14, H_23 and H_24 rows match the parsed face lists.
- The rows 5^12 6^{n−12} rest on Grünbaum–Motzkin 1963, Theorem 1. I fetched the paper: "Polyhedra P_n and Q_n exist
  for every non-negative integer n satisfying n ≠ 1", where P_n has 12 pentagons and n hexagons. The bib entry agrees
  with Cambridge Core: Canad. J. Math. 15 (1963) 744–751, doi 10.4153/CJM-1963-071-3.

**Coverage.** With the first orders 23, 14, 25, 16, 27, 18, 29, 30, 31 and n ≡ 2 (mod 10) covered by G_d, the
uncovered orders n ≥ 12, n ≠ 13 (checked up to 2000) are exactly **15, 17, 19, 20, 21**, as in the proof of Theorem 1.

**Re-runs.** `verify/rebuild.py 20` gives `bad 0` (output `out_verify_rebuild20.txt`). `verify/indep_check.py` gives
`bad 0`.

## 3. Status of round-1 and round-2 items

| Item | Status | Where / comment |
|---|---|---|
| R1 M1 Lemma `lem:local` | Addressed | 320–348; chordless hypothesis, full proof; re-checked below |
| R1 M2 Izmestiev credit | Addressed | 99–101, 154, 220 |
| R1 m1 abstract wording | Addressed | 37 |
| R1 m2 CSZ citation / self-contained bound | Addressed | 57–58, 211–212, 405 |
| R1 m3 modulus in remark | Addressed | 214–217 |
| R1 m4 equality clause | Addressed | Prop. `prop:p9`, 225–245 (correct; see §1) |
| R1 m5 surface step in Prop. `prop:cover` | Addressed | 287–290 |
| R1 m6 antiprism claim | Addressed | deleted, 303 |
| R1 m7 d ≥ 1 | Addressed | Lemma 7, both tables |
| R1 m8 branched-cover argument | Addressed | 105–111 |
| R1 m9 proof of Lemma `lem:dist` | Addressed | 165–171 |
| R1 m10 duplicate counts | Addressed | 434–439 (247/57/190/148 re-confirmed by referee 2) |
| R1 m11 vgen reproducibility | Addressed | 432; `vgen_first.sh` no longer hard-codes /tmp (header comment slightly off, Minor 6) |
| R1 m12 independence of the family check | Addressed | 418–424 |
| R1 m13 Mondello–Panov notation | Addressed | 145–147 |
| R1 m14 order 13 without a computer | Addressed | 101–103 |
| R1 m15 bibliography | Addressed | |
| R1 m16 / R2 m15 front matter | **Open** | 23–24, 470: "[Author name]", "Draft, \today". The AI statement is appropriate for an AI-generated preprint; the author field must be filled before release. |
| R2 Major 1 data in the paper | Addressed | Appendix 444–467; verified from the tex alone (§2) |
| R2 Major 2 Izmestiev §2.3 attribution | Addressed | 105–111; the abstract no longer advertises the mod-10 statement. **But see the new Major 1 (Grünbaum/Fisk).** |
| R2 m1 windows sentence | Mostly addressed | 350–354; "fewer" should be "at most as many" (Minor 4) |
| R2 m2 reflection step | Addressed | 108–111 |
| R2 m3 settle p_9 = 5 | Addressed | Prop. `prop:p9` |
| R2 m4 Table 2 rows / sources | Addressed | row 14 added, "source H" column |
| R2 m5 vgen path | Addressed | 432 |
| R2 m6 referee files | Addressed | moved to `verify/`, described neutrally; but see Minor 5 (d ≤ 20 vs stored output d ≤ 15) |
| R2 m7 degree-sequence notation | Addressed | thin spaces throughout |
| R2 m8 icosahedron labelling | Addressed | explicit face list, 251–256 |
| R2 m9, m10, m11, m12, m13, m14, m16 | Addressed | |
| R2 optional: cite IKRSS (arXiv:1207.3605) | Not done | optional |

**Other parts re-read for this round (no change needed).**
- **Lemma `lem:local`.** Three points hold:
  - The vertices of S are unbranched, and all their edges carry the identity, because every permuted edge (02, 03, 15,
    1–10, 01) has both ends in {0,1,2,3,5,10}.
  - The Schoenflies gluing then applies.
  - A double edge can only join two vertices of ∂S̃, and chordlessness excludes it. Once there are no double edges and
    more than two faces, no two faces share the same three vertices.

  The degree bookkeeping is correct.
- **Corollary `cor:div5` and Proposition `prop:lower`.** I re-did the proofs by hand. The partitions surviving (b) are
  ∅, (1,1), (1,1,1), (2,2), (2,1,1) and (1,1,1,1). The residues come out as 2, 4, 5, 6 (mod 10).
- **The monodromy words.** I recomputed them in my G_d builder.
- **Citations.**
  - Izmestiev, arXiv:1503.00605:
    - Theorem 7 is the statement with one exceptional vertex, for k = 5.
    - Theorem 2 is non-adjacency, for every k.
    - Remark 2.3 says the two vertices do not lie across an edge, for k > 2.
    - §2.3 is "Colorings by the vertices of platonic solids", and uses the icosahedron for k = 5.
  - Mondello–Panov: the bib entry agrees with the journal record.

## Issues

### Major

**Major 1. Corollary 3(2) is a classical congruence and must be credited.**
- *Where.* Lines 93–94 (Corollary 3(2)), 103–111 (the paragraph on the branched cover), 215–217 (Remark).
- *Problem.*
  - Pakovich, "Complex analysis and existence problems for plane graphs" (arXiv:2607.24061, July 2026), states the
    following. If all vertex degrees of a sphere triangulation are divisible by k ∈ {3,4,5}, then v is even, v ≡ 2
    (mod 4) or v ≡ 2 (mod 10) respectively. He writes that this "was proved by Grünbaum [Convex Polytopes] and, using
    another method, by Fisk [Geometric coloring theory, Adv. Math. 24 (1977) 298–340]". He derives the k = 5 case
    "v = 2 + 10i" again from his own Theorem 1.1.
  - Izmestiev himself (Definition 2.2 of "Color or cover") attributes the platonic-monodromy construction of his §2.3
    to Fisk [§I.5].
  - So the statement "B = ∅ ⇒ n ≡ 2 (mod 10)" is not new. The paper presents it with no attribution: line 105 credits
    only the *method* to Izmestiev §2.3.
  - I could not open Grünbaum's book or Fisk's paper to locate the exact statement. The authors should do so.
- *Fix.*
  - At Corollary 3(2), or in the paragraph at 103–111, add a sentence such as: "Part (2) is a classical congruence of
    Grünbaum [Convex Polytopes] and Fisk [Fis1977]; see also Pakovich [Pak2026]. It also follows from the icosahedral
    colourings of Izmestiev [§2.3], which go back to Fisk."
  - Add the three bib entries.
  - Nothing else changes. Theorem 2 still gives an independent proof.

### Minor

**1. The Appendix runs as a single paragraph (typography).**
- *Where.* Lines 445–455.
- *Problem.* There is no blank line or `\par` before any `\medskip\noindent`. In horizontal mode `\noindent` is
  ignored, and `\vspace` is deferred to the end of the current line. So "H_14 (degrees …):", the three face lists and
  "For each residue r …" all run on in one paragraph after "means {a,b,c}.", with stray vertical gaps inside it. The
  CI compile will not flag this.
- *Fix.* Put a blank line before each `\medskip`, or start each block with `\par\medskip\noindent`.

**2. The proof of Proposition `prop:p9` is longer than necessary (optional simplification).**
- *Where.* Lines 240–244.
- *Problem.*
  - Once it is known that every cone point is a pole and that ω has no zeros, the degree count alone gives exactly 2
    poles. That already contradicts the 5 cone-point poles. The residue-sum step and "at least 9 smooth points" are
    correct but not needed.
  - The short form also gives a clean general statement. If dist(x, Z_odd) = 1, then
    #{v : 5 ∤ deg v} ≤ 2 + Σ_{5 | deg v, deg v ≥ 10} (deg v/5 − 1).
    - This simple rule contradicts no realisable sequence in the project data.
    - It excludes 13 of the 36 non-realisable equality cases.
    - With the residue condition, the argument excludes 30 of them (`out_coaxial_test.txt`).
- *Fix (optional).*
  - Either shorten the proof to the pole count, or keep the residues and add "(the residue count is not needed)".
  - Cite Eremenko, "Co-axial monodromy" (Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) XX (2020) 619–634; arXiv:1706.04608,
    Theorem 1). It is exactly the description of co-axial metrics by f′/f used here.
  - A sentence in the Verification section could note that the equality clause raises the 148 of 190 to 178 of 190.
    This is optional.

**3. Three sentences in the proof of `prop:p9` should be tightened.**
- *Where.* Lines 234–238.
- *Problem and fix.*
  - **(a)** "which is non-trivial because ϑ ∉ Z and therefore has fixed points {0,∞}". The fixed points are {0,∞}
    because the local holonomy is a non-trivial element of the holonomy group {z ↦ e^{iθ}z}, not because ϑ ∉ Z.
    Rewrite: "this local holonomy belongs to the holonomy group and is non-trivial because ϑ ∉ Z, so its fixed points
    are 0 and ∞; as it fixes M(0), M(0) ∈ {0,∞}. (In particular the holonomy is not trivial.)"
  - **(b)** "Hence ω = df/f is a single-valued meromorphic 1-form on the sphere". At this point ω is known only on the
    punctured sphere. Write "on the sphere minus the cone points; the local form below shows that it extends
    meromorphically to the cone points."
  - **(c)** The normal form f = M(w^ϑ) deserves a reference (for example Eremenko 2020 §2, or the standard local model
    of a spherical cone point). It also needs a remark that the conformal structure is oriented so that f is
    holomorphic.

**4. The windows paragraph.**
- *Where.* Lines 352–353.
- *Problem.* "the windows [a,a+4] with a < 5 count fewer vertices than [5,9]" can fail (equality when n_9 = …
  = n_{a+5} = 0). The comparison for windows containing 10 is left to the reader.
- *Fix.* Write "count at most as many vertices as [5,9]". Then add: "a window containing 10 gains only 2(d−1) < 8(d−1),
  and every other window gains nothing".

**5. The d-range for `verify/rebuild.py`.**
- *Where.* Line 424.
- *Problem.* The paper says rebuild.py checks 1 ≤ d ≤ 20. The script's default is DMAX = 15, and the stored
  `verify/out_rebuild.txt` shows "d=1..15". I re-ran `rebuild.py 20`: `bad 0`.
- *Fix.* Store the output of the run with d = 20, or change the text to say d ≤ 15.

**6. The header of `vgen_first.sh`.**
- *Where.* `extension-k4/vgen_first.sh` (referred to on line 432).
- *Problem.* The header says "MAXN 64", but the referenced `vgen.c` has `#define MAXN 40`.
- *Fix.* Make the comment consistent. This does not affect the paper.

**7. Bibliography style.**
- *Where.* `refs.bib`, entry GM1963.
- *Problem.* The journal is written out in full ("Canadian Journal of Mathematics"), while the other entries use
  abbreviations. The DOI is missing.
- *Fix.* Write "Canad. J. Math." and add doi 10.4153/CJM-1963-071-3. Optional.

**8. Front matter.**
- *Where.* Lines 23–24.
- *Problem.* "[Author name]" and "Draft, \today" remain.
- *Fix.* Fill them in before release. The AI statement on line 470 is appropriate.

**9. Optional citation.**
- *Where.* Introduction, after line 111.
- *Problem.* Izmestiev–Kusner–Rote–Springborn–Sullivan (arXiv:1207.3605) is the closest precedent for proving
  combinatorial non-existence through the holonomy of a cone metric. It was suggested in round 2 and is still not
  cited.
- *Fix.* Cite it. Optional.

## Typography

- `which pdflatex` finds nothing, so I could not compile.
- **Static review.**
  - The only real defect is Minor 1.
  - I estimated the widest row of the appendix table (6 faces of 6 digits at `\small`, plus the C and φ columns) at
    about 445 pt, against a text width of 469.8 pt, so it should fit.
  - The inline display on line 153 (`\min\{\dist(y,…),1\}`) may produce a slightly overfull line. Check the CI log.

## Files in this folder

| file | content |
|---|---|
| `appendix_check.py`, `out_appendix_check.txt` | Parses `main.tex` alone. Builds I, S_k, H, G_d (own code from the printed permutations) and G_d^D for d ≤ 5. Checks discs, chordlessness, φ, simple sphere, minimum degree, Table `tab:families`, Table `tab:small` and coverage. Result: `bad 0`. |
| `coaxial_test.py`, `out_coaxial_test.txt` | Sanity test of the coaxial (df/f) argument on all 247 exhaustively decided sequences: 0 contradictions on the 23 realisable equality cases. |
| `out_verify_rebuild20.txt` | `verify/rebuild.py 20`: `bad 0`. |

Sources consulted: [Mondello–Panov, arXiv:1505.01994](https://ar5iv.labs.arxiv.org/html/1505.01994);
[Izmestiev, arXiv:1503.00605](https://ar5iv.labs.arxiv.org/html/1503.00605);
[Eremenko, Co-axial monodromy, arXiv:1706.04608](https://ar5iv.labs.arxiv.org/html/1706.04608) and
[SNS abstract](https://journals.sns.it/index.php/annaliscienze/abstract/downloadAbstractFile/688);
[Pakovich, arXiv:2607.24061](https://arxiv.org/abs/2607.24061);
[Grünbaum–Motzkin 1963, Cambridge Core](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/number-of-hexagons-and-the-simplicity-of-geodesics-on-certain-polyhedra/F000206761E310E4813F76CF9011DB63).
