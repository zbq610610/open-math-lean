# Referee report 1: "The 5-spread of maximal planar graphs with minimum degree five"

What I reviewed:
- `problems/001-mp-spread/paper-k5/main.tex` (406 lines) and `refs.bib`;
- the code and data in `problems/001-mp-spread/extension-k5/`.

Line numbers below refer to `main.tex`. All scripts and outputs of this report are in this folder
(`extension-k5/referee1/`). I did not edit any file outside this folder. I did not run `vgen` or any long search.
Every computation below ran in under a minute on one core under `nice`.

## Verdict

**The mathematics that is proved is correct, but the paper is not ready for release.**

What I checked and found correct:
- **Lemma `lem:window`, Corollary `cor:res0`, Proposition `prop:135`, Lemma `lem:insert`, the vertex split, and the
  proofs of Theorems `thm:main` and `thm:511`.** I checked them line by line. They are correct, apart from the
  defects listed below, none of which changes a stated result.
- **The use of Mondello–Panov.** Theorem A has no hypothesis on n, on integrality, or on the holonomy, and it
  contains the clause "if equality in (H) is attained, then the holonomy of the metric is coaxial". The paper
  quotes it correctly.
- **The coaxial argument for p = 5.** It is sound. Independently, Eremenko's Theorem 1 (arXiv:1706.04608) also
  excludes five coaxial cone points of angle 2π·11/5: with five signs, condition (5) forces k' = 11, and then
  condition (6) fails.
- **The symmetry claim in Remark `rem:57`(2).** It is correct.

What I recomputed with my own code:
- **The band patterns and the pattern graph Γ.** I get 2736 patterns, 6480 arcs and 288 patterns on cycles, all on
  2-cycles, and Γ restricted to them has no odd cycle. All of this is identical, arc for arc, to `pg6.pkl`.
- **All 49 base files** (43 in `bases/` and 6 in `bases_plus1/`). I rebuilt each with j = 0..3 inserted periods,
  using every K' with K₁→K'→K₁ for j = 1: 196 graphs, 0 failures. For each graph I checked:
  - my own simple-sphere test (including connectivity);
  - minimum degree 5;
  - sp₅ = T₅ (resp. T₅+1);
  - that the window [5,10] attains sp₅;
  - that the degree multiset grows by exactly 5^{10j}11^{2j}.
- **Table `tab:families`.** Every entry agrees with the base files.
- **The four witnesses cited in the proof of Theorem `thm:main`** (orders 45, 46, 55, 57), and all other non-empty
  files in `wit/`. All are valid.
- **Coverage.** With these objects, every n ≥ 12, n ≠ 13, has a construction with sp₅ ≤ T₅+1. Every n listed in
  Theorem `thm:main`(2) has one with sp₅ = T₅.
- **The degree sequences of Table `tab:small`.** I enumerated them from the definition of sp₅, and they agree with
  `data/small_k5_*.txt`.

The defects:
- **A definition is wrong.** The definition of "band pattern" (l. 233–237) admits 2772 triangle sets. The count
  2736, and the claim that every band "triangulates an annulus", need an extra condition that the code imposes but
  the paper does not state. The simpliciality argument in Lemma `lem:insert` cites the wrong reason.
- **Two numbers in Table `tab:small` are wrong** (the T₅ range for n = 18–23, and the count 20 for n = 33).
- **The proof of Proposition `prop:plus1` omits n = 45, 46, 57.**
- **The draft is unfinished.** Orders 43, 44 and the case p = 7 are open, and the paper says these searches are
  running. There are three draft notes and placeholders, and an empty file in `wit/` looks like a witness for
  n = 44 but is the output of a search still in progress.
- **The lower bounds for n = 31, 32, 33 rest on a single run of one program**, and the logs for n = 42–44 are not in
  the repository.

**Recommendation: major revision**, mainly because the draft is not finished (M2). The issues M1 and M3 are quick
to fix.

## Issues

### Major

**M1. [major] The definition of band pattern is wrong, and the simpliciality argument of Lemma `lem:insert` rests
on it.**
- *Where.* Lines 233–240, 249–250 and 265–266.
- *What the paper says.* A band pattern is any cyclic A/B word with offset "for which the twelve triangles are
  distinct". The band K(R,R') "triangulates an annulus". In the proof of Lemma `lem:insert`: "within a band each
  cross edge occurs once (the twelve triangles are distinct, and a cross edge r_i r'_j lies in exactly the two
  triangles of the band that contain it)".
- *Problem.* Distinctness is not enough.
  - With only that condition there are **2772** triangle sets, not 2736 (`out_pg_check.txt`).
  - Example: the word AAAAAABBBBBB with offset 0 gives twelve distinct triangles. Its cross edge a₀b₀ lies in
    **four** of them (a₀a₁b₀, a₅a₀b₀, a₀b₀b₁, a₀b₅b₀). This is not an annulus.
  - The authors' `bandpatterns.py` silently adds a link test: the link of each vertex must be a path between its
    two ring neighbours. That test cuts 2772 down to 2736.
  - The parenthesis in the proof is circular ("lies in exactly the two triangles … that contain it").
  - The results are unaffected. Under the literal definition, none of the 36 extra sets lies on a cycle of Γ
    (`out_pg_loose.txt`), and all bases use genuine annuli.
- *Fix.* Define a band pattern as a word whose twelve triangles form an annulus with boundary cycles
  (a₀…a₅) and (b₀…b₅). Equivalently:
  - each ring edge is in exactly one triangle;
  - each cross edge is in exactly two;
  - the link of every a_i, b_j is a path between its two ring neighbours.

  Then in Lemma `lem:insert` say: "each new band is an annulus by definition. Consecutive bands share exactly one
  ring and meet only along it. Every new edge has an endpoint in a new ring, except the ring edges of R⁰ and R¹,
  which keep one triangle on each side."

**M2. [major] Unfinished draft: open orders, running searches, a misleading empty witness file.**
- *Where.*
  - Lines 78–80 (draft note).
  - Table `tab:small` rows 43 and 44 (l. 210–211, "[running]").
  - Line 353 (draft note for p = 7).
  - Lines 22–23 (author placeholder and "Draft, \today").
  - Line 401 (the human owner "has not yet verified the proofs").
- *Problem.*
  - The theorem as stated is consistent: it leaves 43 and 44 out of parts (1) and (2). But the paper cannot be
    released with "[running]" entries.
  - The draft note at line 78 is also inaccurate. "All but a few degree sequences have been excluded" is not
    true: only 1 of 2 sequences for n = 43, and 1 of 5 for n = 44, has been excluded.
  - At the time of review `ps` showed `vgen64 44 5:38 6:1 11:4 12:1` and `vgen64 54 5:47 11:7` running. The file
    `wit/q_n44_5-38_6-1_11-4_12-1.json` exists but is **empty (0 bytes)**. It is the output target of the running
    search, not a witness. Anyone listing `wit/` will read it as a witness for MP(44) = T₅(44).
- *Fix.*
  - Either wait for the searches and state the outcome for 43, 44 (and p = 7), or remove the running entries.
    In the second case, state Theorem `thm:main` with 43 and 44 listed explicitly as undecided, and turn the draft
    notes into a sentence in Section `sec:open`.
  - Do not keep zero-byte files in `wit/`. Write search outputs elsewhere and move a file into `wit/` only once it
    holds a verified graph.
  - Resolve the author, date and AI-statement items before release.

**M3. [major] The computational lower bounds need the same documentation standard as the companion papers.**
- *Where.* Lines 192–197, 220–228 and 397–398, and Table `tab:small`.
- *Problem.*
  - Part (1) for n ∈ {19,…,23} ∪ {31,32,33} rests on single runs of `vgen` in first-solution mode. For n = 42 the
    paper relies on Proposition `prop:135` (good), but the rows for 42, 43 and 44 also cite exhaustive runs whose
    logs are **not** in `data/`. The logs are only in `/tmp/k1/` (`c43.txt`, `c44.txt`, `q43.txt`, …).
  - The k = 3 paper (§ on the second program) reports node counts, a second program, and validation against
    A081621.
  - For n ≤ 23, the evidence already exists in the repository. The k = 2 checker's complete per-sequence counts
    (`extension-k2/referee1/count_*.txt`, vgen run on **every** degree sequence) sum to A081621 for every
    n ≤ 23 (12…23: 1,0,1,1,3,4,12,23,73,192,651,2070), and every sp₅ ≤ T₅ sequence for n = 18…23 has 0
    isomorphism classes there (`out_k2count_crosscheck.txt`).
  - For n = 31–33 there is no second confirmation.
- *Fix.*
  - Add a paragraph like the k = 3 paper's. Cite the completeness check above for n ≤ 23.
  - For n = 31–33 either rerun with a second program, or rerun `vgen` without the planarity pruning, and report
    node counts.
  - Put the logs for 42–44 into `data/`.
  - State the exact change to `vgen.c`. The repository copy still has `#define MAXN 40` (l. 40 of `vgen.c`), and
    the paper says MAXN was raised to 64.

### Minor

**m1. [minor] Table `tab:small`: two wrong numbers.**
- *Where.* Lines 205 and 207.
- *Problem.*
  - For n = 18–23 the column T₅(n) should read **17–22**, not 17–21 (T₅(23) = ⌈127/6⌉ = 22).
  - For n = 30–33 the counts should read **1, 2, 5, 10**, not 1, 2, 5, 20. Both `data/small_k5_b.txt` and
    `data/small_k5_n33.txt` list 10 sequences for n = 33, and my enumeration from the definition gives 10
    (`out_seq_check.txt`).
- *Fix.* Correct both entries. All other counts in the table agree with the data and with my enumeration:
  - n = 18–23: 1, 2, 4, 7, 12, 19;
  - n = 24–29: 1, 2, 5, 9, 17, 28, with 1, 1, 2, 3, 7, 14 realisable;
  - n = 34: 19, with 8 realisable;
  - n = 42, 43, 44: 1, 2, 5.

**m2. [minor] The proof of Proposition `prop:plus1` misses three orders.**
- *Where.* Lines 326–333.
- *Problem.* "With Table `tab:families` and Lemma `lem:insert` every order is covered" is false for n = 45, 46, 57.
  - No family of Table `tab:families` reaches them: the first orders are 69, 58 and 69.
  - No split family reaches them either: the split bases are 42, 43, 44, 54, so 45, 46 and 57 are not of the form
    split base + 12j.
  - They are covered only by the `wit/` witnesses cited later, in the proof of Theorem `thm:main`
    (`out_coverage.txt`, last line).
  - Similarly, in the proof of Theorem `thm:main` (l. 340), "every n ≥ 47 with n ≢ 6 is covered by Table
    `tab:families`" is false for 55 and 57, which the same sentence assigns to witnesses.
- *Fix.*
  - In Proposition `prop:plus1`, add "and the witnesses of orders 45, 46, 57 (proof of Theorem `thm:main`)", or
    move the witness list before the proposition.
  - At line 340 write "every other n ≥ 47 …".

**m3. [minor] Lemma `lem:insert`: a false sentence in the window count.**
- *Where.* Lines 270–272.
- *Problem.* "The window [5,10] gains 10j, a window containing 11 but not 5 gains 2j, and the others gain none" is
  not literally true: the windows [a,a+5] with a < 5 also gain 10j. The final clause repairs the conclusion, which
  is correct.
- *Fix.* Write: "a window [a,a+5] gains 10j if a ≤ 5, gains 2j if 6 ≤ a ≤ 11, and gains nothing otherwise; for
  a < 5 it counts at most as many vertices as [5,10]". Also write T₅(n+12j) = T₅(n)+10j.

**m4. [minor] The dual formulation needs 3-connectedness.**
- *Where.* Lines 33–35, 63–65, 96–97 and 100–102.
- *Problem.*
  - In Deza–Dutour Sikirić–Shtogrin an ({a,b},k)-sphere is any k-regular map on the sphere. Their Theorem 2
    explicitly speaks of "3-connected trivial" spheres, so non-3-connected ones are allowed.
  - The dual of a simple triangulation is a 3-connected cubic plane graph. The converse needs 3-connectedness.
  - So "MP(n,5,5) = T₅(n) iff a ({5,11},3)-sphere with (n−12)/6 hendecagons exists" (Corollary, l. 96–97) and the
    abstract's "dually, a trivalent sphere …" are correct only for 3-connected (polyhedral) spheres.
  - The k = 1 paper (l. 391 there) does say "3-connected (\{5,7\},3)-sphere".
- *Fix.* Insert "3-connected" (or "polyhedral") in the abstract, at line 64, in the Corollary and in
  Question `q:odd`.

**m5. [minor] Citations of DDS2011.**
- *Where.* Lines 64–65 and 89–90.
- *What the paper says.* DDS "classified" the ({5,b},3)-spheres with p_b ≤ 3, and none exists for b = 11 with
  p_b ∈ {1,3}.
- *Problem.*
  - The citation is correct, but give theorem numbers:
    - Theorem 1 of arXiv:1112.3320 says there is **no ({a,b},k)-sphere with p_b = 1**, for all a, b, k;
    - Theorem 3 says that for (a,k) = (5,3) spheres with p_b = 3 exist iff b ≡ 2, 5, 8 (mod 10) or b ≡ 4, 6
      (mod 10) (my reading of the somewhat garbled statement). This excludes b = 11 and allows b = 15, which
      matches line 106.
  - Theorem 2 (p_b = 2, non-trivial spheres need a | b) shows that for b = 11 the only sphere with p = 2 is the
    "trivial" one. This is a literature source for the case p = 2 of Theorem `thm:511`, which the paper takes from
    Table `tab:small`.
  - The arXiv author order is Dutour Sikirić, Deza, Shtogrin. The text (l. 64) says "Deza, Dutour Sikirić and
    Shtogrin", while `refs.bib` has the arXiv order.
- *Fix.* Cite [DDS, Theorems 1 and 3] at line 89, optionally [DDS, Theorem 2] in the proof of Theorem `thm:511`,
  and follow the arXiv author order in the text.

**m6. [minor] Remark `rem:57`(3) and the discussion after Question `q:odd` omit the closest analogue, from the
companion papers.**
- *Where.* Lines 104–107 and 368–371.
- *Problem.*
  - The {5,7} facts are cited to a data file. They are a theorem of the k = 1 companion paper ("a
    {5,7}-triangulation exists iff p₇ ∉ {1,3,5,7}").
  - More important for Question `q:odd`: the k = 3 paper shows that **{5,9}-triangulations exist with p₉ = 7**
    (unique, order 40), while p₉ = 1, 3, 5 are excluded.
  - This is exactly parallel to the present situation. For ϑ = 9/5, Mondello–Panov excludes p = 1, 3, and the
    equality case with the coaxial argument excludes p = 5 (the k = 4 paper's Proposition 8 is that case). The
    first value the tools cannot reach, p = 7, turns out to be realisable.
  - This is the strongest evidence available that the tools say nothing beyond p = 5, and readers should see it.
  - Also, `data/coprime6_seqs.txt` only says "yes" for 5^{21}7^9. No graph is stored.
- *Fix.*
  - Cite [K1paper] for the {5,7} statement and [K3paper] for the {5,9}, p = 7 example, at line 104 and in
    item (3).
  - Store the 5^{21}7^9 witness, or drop the file reference.

**m7. [minor] Remark `rem:57`(1): an extra observation, and missing outputs.**
- *Where.* Lines 357–360.
- *Problem.*
  - My 2I computation (`out_mp_holo_check.txt`) confirms the claim for p = 7: there are 63084 7-tuples in the class
    of trace 2cos(6π/5) with product 1.
  - It also shows that the 2I condition **by itself** excludes p = 1 and p = 3 (0 solutions).
  - For p = 5 all 12 solutions are (g,g,g,g,g), so they are coaxial, consistent with Mondello–Panov.
  - No output of `holo2i.py`, `mpcheck.py` or `obstruct5.py` is in `data/`, although line 393 says they were
    applied to "all sequences decided by exhaustive search". `NOTES.md` says this was done for n ≤ 32 only.
- *Fix.*
  - Optionally mention the 2I cross-check for p = 1, 3.
  - Store the outputs, and state the range of n actually tested.

**m8. [minor] Remark `rem:57`(2): justification of "acts as a rotation".**
- *Where.* Lines 361–367.
- *Problem.* The arithmetic is right (`out_mp_holo_check.txt`, part (c)): no prime q survives for p = 7. The step
  "an orientation-preserving automorphism of prime order acts as a rotation with two fixed points" needs two
  references:
  - Whitney: a 3-connected planar graph has a unique embedding, so an automorphism induces a homeomorphism of the
    sphere;
  - Brouwer–Kerékjártó–Eilenberg: a periodic orientation-preserving homeomorphism of S² is conjugate to a
    rotation.

  Also note that a fixed face or edge whose vertices are all fixed forces the identity. That is why a fixed edge
  needs q = 2 and a fixed face needs q = 3.
- *Fix.* Add one sentence with these references. Item (4) cites "366 {5,11}-triangulations" and annealing runs
  that are not in the repository (only in `/tmp/k1/`). Store them or soften the claim.

**m9. [minor] Lemma `lem:window` and the lower bound.**
- *Where.* Lines 54, 119–132 and 336.
- *Problem.* The proof of Theorem `thm:main` says "the lower bound T₅(n) is Lemma `lem:window`". The lemma is
  stated only under the hypothesis sp₅ ≤ T₅. The unconditional bound follows, but only by an indirect step.
- *Fix.* State first, as a separate sentence: "for every triangulation with minimum degree 5, sp₅(G) ≥ W ≥ T₅(n),
  since the right side of (eq:window) is non-negative". Line 54's "reproved in Lemma `lem:window`" then reads
  correctly.

**m10. [minor] Pointer for the local model at a cone point.**
- *Where.* Line 179.
- *Problem.* The local form f = M(w^{11/5}) is cited to [Ere2020, Section 2]. In arXiv:1706.04608 the local
  description (f = f(a) + (c+o(1))z^α) appears in the introduction, and Section 2 is about the foliation of
  log|h|.
- *Fix.*
  - Check the pointer (the k = 4 paper has the same one), or cite the standard local model directly, e.g.
    Troyanov or Mondello–Panov §2.
  - Optionally add that Eremenko's Theorem 1, conditions (5)–(6), excludes the coaxial case directly. With all
    five angles 11/5, condition (5) forces k' = 11, and condition (6) then gives a negative quantity.

**m11. [minor] The sphere test in `verifybase5.py` does not check connectivity.**
- *Where.* Lines 387–390.
- *Problem.* "Every edge in two faces, every link one cycle, χ = 2" also accepts a disjoint union of a sphere and a
  torus. This is harmless here: my test includes connectivity and accepts every graph.
- *Fix.* Add connectivity to `capbuild_lib.charcheck` and to the description.

**m12. [minor] Proposition `prop:plus1` wording.**
- *Where.* Lines 327–328.
- *Problem.* "For n ≤ 34 the search of Table `tab:small` found such graphs". The sp₅ = T₅+1 graphs for n = 18–23
  and 30–33 are in the data files but not in the table.
- *Fix.* Say "the searches of Section `sec:small` (data files)". Also, `bases_plus1/splitbase5_n44.json` records
  `split_from: /tmp/k1/split_43.json`. I checked that it is `splitbase5_n43.json` with one vertex split, using the
  same labels (`out_wit_check.txt`). Record the repository path instead.

**m13. [minor] Context from Caro–Škrekovski–Zarb.**
- *Where.* Lines 51–57.
- *Problem.* As in the k = 4 reports: CSZ (arXiv:2610.11395) already give MP(n,5,k) = kn/(k+1) + O(√n). One
  sentence would make clear that the contribution is the exact value up to +1. Also, "for δ = 5 and k ≥ 1" at
  line 52 is slightly stronger than CSZ's Theorem 12(i), which is stated for k > 1. This is irrelevant for k = 5.
- *Fix.* Add the sentence, and write "k ≥ 2" or "k = 5".

### Typos / small points

- **t1. [typo]** Line 197: `vgen` is the generator "of \cite{K3paper}". It was written by the checker of the
  k = 2 paper and described in the k = 3 paper. Say "described in \cite[§…]{K3paper}".
- **t2. [typo]** Line 236: write "(starting from i = 0, j = j₀; indices mod 6)".
- **t3. [typo]** Line 306: the caption reads "at every order ≥ the first order with n ≡ r". Write "at every
  order n ≡ r (mod 12) at least the first order".
- **t4. [typo]** Line 155: the restriction "none of angle 2π" is not in Mondello–Panov's Theorem A. It is harmless,
  but write "(points of angle 2π may be omitted)" or drop it.

## Things checked and found correct (no action needed)

- **Window identity (eq:window) and Lemma `lem:window`.** The identity, W ≥ T₅, the bound on degrees (≤ 16),
  the count n−T₅ of vertices of degree ≥ 11, s(n) ∈ {0,…,5} and s(n) ≡ n (mod 6) are all correct.
  I also checked them by brute force on all sp₅ ≤ T₅ sequences for 12 ≤ n ≤ 44 (`out_seq_check.txt`, the asserts
  pass).
- **Corollary `cor:res0`.** Both directions are correct, including T₅(12+6p) = 12+5p.
- **Proposition `prop:135`.** For p ≤ 9, the distance d₁(ϑ−1, Z^p_odd) = p/5 for odd p, by brute force
  (`out_mp_holo_check.txt`). For p = 5, every step of the coaxial argument is valid:
  - ω = df/f is single-valued;
  - M(0) ∈ {0,∞} because a non-trivial rotation in the coaxial group has fixed points {0,∞};
  - there is a simple pole with residue ±11/5 at each cone point;
  - ω is holomorphic and non-zero at regular points away from f⁻¹{0,∞};
  - #poles − #zeros = 2 gives a contradiction with ≥ 5 poles.
- **Mondello–Panov, Theorem A** (arXiv:1505.01994). The text is "(H) d₁(ϑ−1, Z^n_o) ≥ 1 … Moreover, if equality in
  (H) is attained, then the holonomy of the metric is coaxial". There is no hypothesis on n. Z^n_o is defined by
  odd ℓ¹-norm, which is equivalent to odd coordinate sum. The citation at lines 154–160 is correct.
- **Lemma `lem:insert`.** Apart from M1 and m3 the proof is correct:
  - ring degrees are preserved, because the outer bands are again K₁;
  - the new rings get degrees 5^5 11, by the arcs;
  - the order and degree multiset are as stated;
  - sp₅ − T₅ is constant.
- **The vertex split** (l. 315–319). deg v + deg v' = d+4, and u_i, u_j gain one. If v, u_i, u_j avoid the rings,
  the band faces and all ring degrees are unchanged.
- **Grünbaum–Motzkin.** Fullerenes with h hexagons exist for all h ≠ 1. This is used correctly for
  5^{12}6^{n−12}, 12 ≤ n ≤ 23, n ≠ 13. These have sp₅ = n ≤ T₅(n)+1 exactly when n ≤ 23.
- **Cross-references to the companion papers.** \cite[Theorem 2]{K4paper} and \cite[Proposition 8]{K4paper}
  (5^{27}9^5) match the numbering in `paper-k4/main.tex`. The k = 1–4 summaries at lines 55–57 match the companion
  abstracts.
- **Theorem `thm:511`.** For p = 2, n = 24 (5^{22}11^2) is realisable in the data. For p ≥ 4 even, the
  residue-0 family from base 36 gives 36+12j. The bases at 36, 48, 60 and 72 are indeed {5,11}-triangulations with
  p = 4, 6, 8, 10.
- **Remark `rem:57`(2).** Correct: for p = 7 no prime q is possible.

## Independent checks (scripts and outputs in this folder)

None of my code imports the authors' modules. Patterns, the pattern graph, the sphere test, sp₅ and T₅ are
reimplemented in `r1lib.py`. The authors' files are read only as data.

| script | what it does | result | output |
|---|---|---|---|
| `pg_check.py` | Enumerates all A/B words with offsets. Counts triangle sets with 12 distinct triangles, and those forming an annulus. Builds Γ, finds the vertices on cycles, 2-cycles and odd cycles. Compares with `pg6.pkl`. | 2772 distinct-triangle sets, 2736 annuli. Example of a non-annulus: AAAAAABBBBBB, offset 0. 6480 arcs. 288 on cycles, 288 on 2-cycles, 0 self-loops, no odd cycle (gcd 2). Patterns, arcs and on-cycle set are identical to `pg6.pkl`. | `out_pg_check.txt` |
| `pg_loose.py` | Builds Γ under the paper's literal definition. | 2772 patterns. 288 on cycles. 0 non-annulus patterns on cycles. | `out_pg_loose.txt` |
| `seq_check.py` | Enumerates degree sequences with min degree 5 and sp₅ ≤ T₅ straight from the definition (degrees up to 40), for 12 ≤ n ≤ 44. Asserts the conclusions of Lemma `lem:window`. Compares with `data/small_k5_*.txt`. | Sequence sets equal to the data for every n in the data. Counts per n: 18–23: 1,2,4,7,12,19; 24–29: 1,2,5,9,17,28; 30–33: 1,2,5,**10**; 34: 19; 42–44: 1,2,5. Realisable: 24–29: 1,1,2,3,7,14; 34: 8. The first number on each data line equals sp₅. T₅+1 witnesses: 5^{12}6^{n−12} for n = 18–23, 5^{22}6^{n−24}11^2 for n = 30–33. | `out_seq_check.txt` |
| `k2count_crosscheck.py` | Reads the k = 2 checker's complete per-sequence counts (vgen on every degree sequence, isomorphism classes). Sums them against A081621 (fetched from oeis.org; up to n = 23). Extracts the sp₅ ≤ T₅ sequences. | Totals equal A081621 for n = 12…23; n = 24 equals 7290 (that value is from memory, not from the fetched page). For n = 18…23 every sp₅ ≤ T₅ sequence has 0 isomorphism classes, independently of the k = 5 runs. For n = 24, 5^{22}11^2 has 1 class. | `out_k2count_crosscheck.txt` |
| `base_check.py` | For each of the 43 + 6 base files: locates K₁ = walk[0] among my patterns, checks that the band faces are faces of G and the rings are disjoint, finds all K' with K₁→K'→K₁, and builds G_j for j = 0..3 (all K' for j = 1). Each G_j is checked as described below the table. | 196 graphs, 0 failures. Each base has exactly one K'. Base sequences, T₅ and sp₅ are listed per file. | `out_base_check.txt` |
| `wit_check.py` | Checks every file in `wit/`: sphere test, degree sequence against the file name or `seq` field, min degree, sp₅ − T₅. Also checks the provenance of the split chain 42→43→44 by contracting one edge. | All 21 non-empty files are valid with sp₅ = T₅. This includes the four cited witnesses 5^{37}6^3 11^5 (45), 5^{41}11 12^4 (46), 5^{47}6 11^7 (55) and 5^{50}11^6 14 (57). `q_n44_5-38_6-1_11-4_12-1.json` is **empty**. `splitbase5_n43`/`n44` are one-vertex splits of `n42`/`n43`. | `out_wit_check.txt` |
| `coverage.py` | Combines the verified objects. Prints Table `tab:families` recomputed from the files. Lists the n < 600 without a construction at ≤ T₅+1 and at T₅. Tests Theorem `thm:main`(2) and Proposition `prop:plus1` exactly as written. | Table `tab:families` agrees in every row. ≤ T₅+1 is missing only for n = 13. T₅ is missing only for 18–23, 30–33, 43, 44 and n ≡ 6 (mod 12). Theorem `thm:main`(2) as claimed is fully covered. The proof of Proposition `prop:plus1` as written misses 45, 46 and 57 (m2). | `out_coverage.txt` |
| `mp_holo_check.py` | (a) The ℓ¹-distance to Z^p_odd for p = 1..9, by brute force. (b) The binary icosahedral group 2I built as 120 quaternions: number of p-tuples from the class of trace 2cos(6π/5) with product 1. (c) The arithmetic of Remark `rem:57`(2). | (a) For odd p the distance is p/5. (b) Counts for p = 1..9: 0, 12, 0, 636, 12, 58620, **63084**, 6447420, 18957132. For p = 5 all solutions are (g,…,g). (c) For p = 7 no prime q survives. | `out_mp_holo_check.txt` |

Each G_j in `base_check.py` is checked for:
- a simple triangulated sphere: no degenerate or repeated face, every edge in exactly two faces, connected, χ = 2,
  every link a single cycle on the full neighbourhood;
- minimum degree 5;
- sp₅ = T₅ + slack;
- the window [5,10] attains sp₅;
- the degree multiset equal to that of the base plus 5^{10j}11^{2j}.

**Literature checks** (via arXiv/OEIS pages):
- Mondello–Panov, Theorem A (statement and equality clause).
- Dutour Sikirić–Deza–Shtogrin, Theorems 1–3 (author order; p_b = 1 impossible in general; p_b = 3 conditions
  for a = 5).
- Eremenko, "Co-axial monodromy", Theorem 1 (independently excludes the p = 5 configuration).
- OEIS A081621 terms up to n = 23.
- arXiv:2610.11395 exists with the stated title and authors. I did not re-read its Theorem 12; see the k = 4
  reports.

Not run:
- `vgen` (as instructed);
- the authors' `verifybase5.py`. My `base_check.py` replaces it with independent code. Their logged output
  `data/verifybase5_out.txt` reports 258/0 and `data/verifybase5_plus1_out.txt` 36/0, consistent with my results.
