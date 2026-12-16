# Referee report, round 3, on `paper-k3/main.tex` ("The 3-spread of maximal planar graphs with minimum degree five")

Date: 2026-12-16 (about 16:00 to 16:20). I reviewed:
- `paper-k3/main.tex` (dated 15:56) and `paper-k3/refs.bib`;
- `extension-k3/data/*`, `glue8.py`, `checkwit3.py`, `verifybase3.py`, `NOTES.md`;
- the reports and outputs of rounds 1 and 2;
- for the cited results, `paper-k2/main.tex` (Lemma 4, Lemma 7, Sections 3 and 4).

All my scripts and outputs are in this folder. I wrote the checking code from scratch and did not import `checkwit3.py`,
`verifybase3.py`, `findtube.py`, `glue8.py` or the referee-1/2 modules. I ran `checkwit3.py` only as a black box.
My builds of `vgen.c` are in `/tmp/ref3k3`.

Line numbers refer to `main.tex` as of 15:56.

Numbering in the compiled paper (one shared counter):

| Number | Label |
|---|---|
| Theorem 1 | |
| Corollary 2 | `cor:59` |
| Lemma 3 | `lem:lower` |
| Corollary 4 | `cor:eq` |
| Definition 5 | |
| Lemma 6 | `lem:insert` |
| Corollary 7 | `cor:family` |
| Proposition 8 | `prop:witness` |
| Proposition 9 | `prop:exhaust` |

The task description calls the last two Corollary 5 and Proposition 10. I use the numbers above.

## Verdict

**Minor revision.** The theorem and Corollary 2 are correct as stated, apart from the one computer-assisted case
for n = 33 that rests on a single program (the paper says so). Everything the proof uses reproduces with my own code:
- the new base graphs of orders 57 and 64: sphere, degrees, sp3, the P8 bands, and the families G_t built by my own
  implementation of the construction, for t ≤ 30;
- the new witnesses 48, 56 and 57, which a rebuilt `vgen` finds again with identical node counts and identical face
  lists;
- the coverage of every n ≥ 12 with n ≠ 13;
- Table 1 and Table 2;
- the gluing description.

Some sentences in the text are false or inaccurate:
- a congruence in the Discussion is wrong for k ≥ 4 (issue 1);
- one sentence in Section 4 is false for residue 1 mod 8 (issue 2);
- the gluing paragraph has a notational slip (issue 3);
- there are a few attribution, wording and stale-text points.

None of these touches a proof.

## Issues

### Major

None.

### Minor: factual errors (please fix)

1. **The Discussion's congruence for k ≥ 4 is wrong** (l. 364–365, "attained, for n≡0 (mod k+1), only by
   triangulations with degrees 5 and 6+k").
   - *The identity.* With W = n_5 + … + n_{5+k}, Euler's formula Σ(6−d)n_d = 12 gives
     (k+1)W − kn − 12 = Σ_{5≤d≤5+k} (d−5) n_d + Σ_{d≥6+k} (d−6−k) n_d.
     This is the generalization of Lemma 3. The right-hand side is ≥ 0, and it vanishes iff all degrees are 5 or 6+k.
   - *The consequence.* Such a triangulation has n_5 = 12 + k·n_{6+k} and n = 12 + (k+1)n_{6+k}. So the unrounded
     bound (kn+12)/(k+1) is attained exactly by {5,6+k}-triangulations, and only when **n ≡ 12 (mod k+1)**.
   - *Where the paper's congruence fails.* "n ≡ 0 (mod k+1)" coincides with this only when (k+1) | 12. That holds for
     k = 1, 2, 3, 5, 11, but not for k = 4, the first case the sentence is about.
   - *Example.* For k = 4, {5,10}-triangulations have n = 12 + 5n_10 ≡ 2 (mod 5). For n ≡ 0 (mod 5), the ceiling
     ⌈(4n+12)/5⌉ is not attained with equality in the identity at all.
   - *Fix:* "…where the bound (kn+12)/(k+1) is attained exactly when n ≡ 12 (mod k+1), and then only by
     triangulations with all degrees 5 or 6+k".

2. **"where the base graph has to contain an odd number of vertices of degree 9"** (l. 243–244) **is false for
   n_0 ≡ 1 (mod 8).**
   - By Corollary 4, a graph with sp3 = T3 and n ≡ 1 (mod 4) has one vertex of degree 6 or 10.
   - With a vertex of degree 6, p9 = (n−13)/4, which is odd for n ≡ 1 (mod 8).
   - With a vertex of degree 10, p9 = (n−17)/4, which is **even** for n ≡ 1 (mod 8). The Discussion (l. 359–360) says
     this correctly.
   - The sentence is right for residue 0.
   - *Fix:* "…for n_0 ≡ 0, 1 (mod 8), where a base graph with sp3 = T3 needs an odd number of vertices of degree 9
     (for n_0 ≡ 1 unless its extra vertex has degree 10, in which case the number is even)". Alternatively, drop the
     clause.

3. **Notation clash in the gluing paragraph** (l. 252–253).
   - "keeps those results that are triangulations with minimum degree 5 and spr(G,3) = T3(n)": here G is the second
     triangulation (the witness), not the glued graph.
   - *Fix:* "…and keeps those results H′ that are triangulations with minimum degree 5 and spr(H′,3) = T3(|V(H′)|)".

### Minor: accuracy of descriptions and attribution

4. **The gluing description against `glue8.py`** (l. 246–256). It is accurate in substance. I checked this
   independently (`gluecheck3.py`):
   - In both `base3_n57.json` and `base3_n64.json`, the side of R2 that contains R1 (66 faces) is isomorphic to the
     corresponding side of `base3_n52.json`, by a map fixing all 24 ring labels.
   - In both, the other side (44 and 58 faces) is isomorphic to one side of the 8-cycle of `witness3_n56.json`
     recorded in `found_by`, under the recorded rotation and reflection.
   - Cutting along R0 does not give either decomposition.

   So the base graphs were made exactly as the paper describes: the R2-cut of the 52-disc, plus a disc of witness 56.
   Small inaccuracies remain:
   - (a) The program also tries cutting H along **R0**, keeping the side of R1. The text speaks only of R2. Add
     "(the program also tries R0 in place of R2)", or leave it, since the description of what produced the two graphs
     is correct.
   - (b) "the program tries all choices of H, G, …": the program takes one H per call, and the given list of G.
     Write "for a given H and given witnesses G, the program tries all 8-cycles C, both discs D′ and the 16
     bijections".
   - (c) The program tests all simple 8-cycles of G, not only induced ones. A chord of C is harmless, since the
     triangulation test rejects a result with a repeated edge. Saying "every 8-cycle C of G" would be precise.

5. **The vgen witness of order 57 is not the graph in Table 1** (l. 236–237).
   - The text says the witness of order 57 was found by the second program.
   - Table 1's entry 57* is the glued base graph `base3_n57.json`, which came from witness **56**.
   - `data/witness3_n57.json` (valid, sp3 = T3, no P8-tube needed) is used nowhere in the proof.
   - *Fix:* say that the table's entry for 57 is the base graph, and that the vgen witness of order 57 is kept only for
     reference. Or drop 57 from that sentence.

6. **Uniqueness of the order-40 graph is stated as "by our search"** (l. 32–33 abstract, l. 87 intro).
   - The labelled count of 21 is the authors' run.
   - The canonical-form comparison is referee 2's, and so is the run with the planarity test (`referee2/`).
   - Section 4 (l. 323–325) cites `referee2/`, which is fine.
   - In the abstract and introduction, "according to our search" is acceptable only if the reader can see that the
     isomorphism check came from the second round. Suggest "according to the second program (Section 4)".
   - My independent confirmation: I computed |Aut| = 6 for `witness3_n40.json` by flag extension (sanity check: 120
     for the icosahedron). `vgen` counts labelled solutions as orbits of flags (start vertex of degree 9, first
     neighbour, orientation): 2·7·9 = 126 flags. So this graph alone accounts for 126/6 = 21 labelled solutions, which
     is the whole count. Uniqueness therefore follows from the count of 21 together with |Aut| = 6, independently of
     the canonical codes.

7. **Abstract: "all but one of them repeated with a second, separately written program"** (l. 35–36). This is still
   inverted (round-2 issue 10). The one exceptional sequence, 5^27 6^1 9^5, was searched *only* by the second
   program; it is not a search that the second program failed to repeat. Use: "all but one of them done with two
   separately written programs".

8. **Abstract: "the exceptional orders come from the fact that such triangulations exist for every p9 except
   1, 3, 5"** (l. 31–32). This is a causal overstatement.
   - Many excluded sequences in Table 2 are not {5,9}-type with odd p9. Examples: 5^17 11^1, 5^18 12^1, 5^16 10^1,
     5^22 9^2 10^1, 5^28 9^4 10^1.
   - The Discussion itself says only that "each block starts at" such an order.
   - Suggest: "the three blocks of exceptional orders start at the orders 16, 24, 32, for which no such triangulation
     exists (p9 = 1, 3, 5)".

9. **Section 6, "the coverage of all orders"** (l. 347–351). Rounds 1 and 2 checked coverage for the *earlier*
   statement of the theorem: the one with the exceptional set U and the e = 1 bases 48 and 49 (`referee2/cover2.py`).
   The sentence lists the new files as added afterwards, but it does not say that the theorem itself changed. Suggest
   "the coverage of all orders for the previous version of the theorem". This round (`referee3/table3.py`) checks the
   new statement; you may cite it.

10. **Discussion, l. 357–358: "no explanation, beyond the computation, of why … p9 = 1, 3, 5 fail to exist".** For
    p9 = 1 there is a computer-free proof (DDS Theorem 1), as the introduction says. Add "for p9 = 3, 5".

11. **Discussion, l. 363: "discs cut from witnesses found by exhaustive search".** Witness 56 was found by the
    exhaustive program stopped at its first solution. Suggest "found by the second search program".

### Minor: unchanged from earlier rounds or housekeeping

12. **The n = 33 caveat (5^27 6^1 9^5).**
    - *Status:* the first program's run (`tri_seq 33 5:27 6:1 9:5`, PID 8499, started 12:55, timeout 40000 s) **had
      not finished** when I finished (16:10, about 3 h CPU). `/tmp/k1/ex33a.out` and `.err` are empty, so the caveat
      as written is accurate.
    - *Extra runs I made with my rebuild* (`vgen3_out.txt`), all giving 0 solutions:

      | Build | Start degree | Nodes |
      |---|---|---|
      | with the planarity test | 6 | 3,589,474 |
      | with the planarity test | 5 | 43,343,574 |
      | with the planarity test | 9 | 41,665,465 (identical to `data/vgen_k3.txt`) |
      | without it | 6 | 6,297,023 |
      | without it | 9 | 65,579,811 (identical to `data/vgen_k3.txt`) |

    - These are not a second independent program, but the paper could mention that different start degrees agree, as
      `referee1/rerun_heavy.txt` already showed.
    - If the tri_seq run finishes, update the abstract, Section 4 and Section 6.

13. **`mod4enum.py`** is named in `data/mod4.txt` but is still not in the repository (round-2 issue 7). The
    referee-1 line still sits above the header. Not a paper issue.

14. **`NOTES.md`.** The first status line still says that residues 0 and 1 have no base graph and that nothing has
    been reviewed. Only the last section is current. Housekeeping only.

15. **Small points.**
    - `[Author name]` remains (l. 20; `refs.bib`: K1paper, K2paper).
    - `\newtheorem{conjecture}` is now unused (harmless).
    - `Izm2015`, `KFK2018*`, `KM2019`, `DGMS2009` and `BM2007` are in `refs.bib` but not cited. This is harmless with
      BibTeX.
    - The abstract writes `[\,n\in X\,]`, the theorem `[n\in X]`.

    I found no LaTeX errors by reading the source:
    - every `\ref` and `\eqref` has its label;
    - every cite key exists;
    - Table 1 has 9 cells in all 16 rows, including the short last row 64*;
    - `\path` comes from `url`;
    - `6^19^{p_9}` parses as 6^1 9^{p_9}.

## What I verified and how

1. **The new base graphs 57 and 64, plus all other base files** (`check3.py`, `check3_out.txt`).
   - *Sphere test, fresh implementation:* faces are distinct 3-sets, every edge lies in exactly two faces, every
     link is a single cycle (walked), the graph is connected, and V − E + F = 2.
   - *Degrees, sp3 and T3:*
     - base 57: 5^45 6^1 9^11, sp3 = 46 = T3(57);
     - base 64: 5^51 9^13, sp3 = 51 = T3(64).
   - *P8:*
     - I typed P8 from the printed display. Separately, I parsed it from the TeX source, and the two agree.
     - I checked the band-pattern axioms of Definition 5 (each triple has a valid form, each ring pair lies in
       exactly one triple, and each link is a path with the right ends).
     - I recomputed u = (1,1,1,2,2,6,2,1), d = (6,2,2,1,1,1,1,2) and λ = (9,5,5,5,5,9,5,5), as printed. The examples
       u(5) = 6 and d(0) = 6 are correct.
   - *Each base file:*
     - the file's pattern equals the printed P8;
     - the `lambda` field is correct;
     - the 32 band triangles on the recorded rings are faces;
     - the 24 ring vertices are distinct;
     - no cap face meets R1, and no cap face meets both R0 and R2. This confirms the remark after Lemma 6 for all 13
       base files, including 57 and 64.
   - *Families:* G_t is built by my own code directly from F_t = φ_t(C) ∪ ⋃_{k=0}^{1+t} P(R_k, R_{k+1}).
     - For bases 57, 64 and 52, for every t ≤ 30, G_t is a sphere triangulation of order n_0 + 8t, with degree
       multiset base ⊎ t·λ, minimum degree 5 and sp3 = T3.
     - For all the other base files, the same holds for t ≤ 12.

2. **Witnesses 48, 56, 57.**
   - *My checker:* 5^39 9^9, 5^45 9^11 and 5^45 6^1 9^11, all with e = 0.
   - *Rerun of `vgen`:* I rebuilt `vgen.c` with MAXN = MAXD = 64 (the only change) and `-DNOGENUS`, and ran it with
     `-1 -f` on all three sequences. It finds a solution each time (2 s, 13 s and 3 s), with node counts identical to
     `data/vgen_k3.txt`: 5,387,474; 23,706,106; 5,941,347.
   - *Face lists:* the printed face lists pass my sphere test and are identical, as face sets, to the data files
     (`vgenfaces3_out.txt`).
   - *Black-box run:* `checkwit3.py` also passes these files and the two new bases.

3. **Theorem 1 and Corollary 2** (`table3.py`, `table3_out.txt`).
   - *Table 1:*
     - I parsed all 46 entries from the TeX source and compared each with the face file my checker recomputed
       (witness file, or base file for the starred entries).
     - Order, degree multiset, e and minimum degree all agree, and e = [n ∈ X] in every row.
   - *Coverage:* the union of Table 1 and the families of the starred bases {47, 51, 52, 53, 54, 57, 58, 64} covers
     every 12 ≤ n ≤ 3000 with n ≠ 13.
   - *Residues:* the bases have residues 7, 3, 4, 5, 6, 1, 2, 0 mod 8, as stated. For n ≥ 55 with n ≠ 56, n ≥ n_0 in
     its class; I checked each residue by hand, and the binding cases are residue 0 (n ≥ 64, which is why 56 is in
     the table) and residue 1 (n ≥ 57).
   - *Corollary 7:* the window argument is correct (a window holds at most one of 5 and 9).
   - *Lemma 3 and Corollary 4:* I re-derived both by hand.
   - *Corollary 2:*
     - Corollary 4 gives the equivalence, for n ≡ 0 (mod 4), between {5,9}-triangulations and sp3 = T3.
     - X ∩ 4ℤ = {16, 24, 32}, which corresponds to p9 ∈ {1, 3, 5}.
     - p9 = 0 is the icosahedron, and p9 ≥ 0 corresponds to n = 12 + 4p9 ≥ 12.
   - *Table 2:* my own enumeration of the degree multisets with minimum degree 5, sum 6n − 12 and sp3 ≤ T3 gives exactly
     the printed lists for all nine n ∈ X: 1, 2, 4, 7, 1, 2, 5, 1, 2 sequences.

4. **Factual claims in the text.**
   - *Who found what.* The `found_by` fields agree with the provenance paragraph:
     - tri_init for n ≤ 28;
     - vgen for 40, 48, 56 and 57;
     - anneal.py for the other witnesses;
     - anneal_tube for 52;
     - anneal_capB for 47, 51, 53, 54 and 58;
     - glue8 with witness 56 for the bases 57 and 64.

     The exception is issue 5.
   - *Node counts.* 5.3·10^9 and 1.4·10^10 match `data/exhaust_n32.txt` and `data/exhaust_n33.txt`.
   - *Second-program paragraph.*
     - Every sequence that `data/small_k3.txt` reports unrealizable (42 of them) has a line in `data/vgen_k3.txt`,
       which also covers the three sequences for n = 32 and 33.
     - The build with the test ran all of them, and the build without it ran n = 32 and 33. This matches the text.
     - `referee1/rerun_small.txt` covers n ≤ 28 without the test.
     - The count of 39 for 5^24 9^4 is correct.
   - *Mod-4 paragraph.*
     - My enumeration of sequences with all degrees ≡ 1 (mod 4) gives 1, 1, 2, 3, 5, 7 sequences for
       n = 12, 16, …, 32, matching `data/mod4.txt` plus 5^12.
     - The realizable ones (5^18 9^2, 5^24 9^4, 5^26 13^2) and "none for 16, 24, 32" agree with the data.
     - "First program: 5^15 9^1, 5^21 9^3 and five of seven for n = 32, the sixth (5^31 25^1) by the separate check"
       agrees with `data/small_k3.txt`, `data/mod4.txt` and `referee1/rerun_mod4.txt`.
     - The one sequence not run by the first program is 5^28 9^3 13^1. The paper does not claim it.
     - Referee 1 also ran the first program on the other unrealizable sequences for n = 20, 24, 28. The paper could
       mention this, but it is not needed.
   - *Introduction.*
     - "Orders 12, 20, 28, never 16, 24, 32" is correct.
     - "Pattern breaks at 40" is correct; 36 = 5^30 9^6 fits the pattern.
     - "From 41 on there are graphs 5^{n−p9−1} 6^1 9^{p9}, p9 = (n−13)/4 odd" is correct: 41 and 49 from Table 1,
       57 from base 57, and 65, 73, … from its family, which adds 5^6 9^2.
   - *Order 40.*
     - I find |Aut| = 6 independently.
     - The count of 21 is consistent with uniqueness (issue 6).
     - `referee2/canon2_out.txt` and `referee2/vgen40_out.txt` support "both with and without the planarity test" and
       "same canonical form".
   - *Generalized window identity.* I derived it myself; see issue 1.
   - *Section 6.* See issue 9.
   - *Citations of K2.* Lemma 4 is the characterization (i)–(iii), and Lemma 7 is the insertion lemma, stated for any
     m ≥ 3 and any pattern P. K2 Section 4 describes the first program and the counts that vgen reproduced for
     n ≤ 24. The citations are correct.
   - *What I could not verify (no network).* The literature claims (CSZ Theorem 12(i), CLZ Problem 2, DDS Theorem 1)
     need a human check.

5. **The gluing description** (`gluecheck3.py`, `gluecheck3_out.txt`): see issue 4. The decomposition was checked by
   explicit face-set isomorphisms. One negative control: the other side of the 8-cycle does not match.

## Files in this folder

| File | Contents |
|---|---|
| `check3.py`, `check3_out.txt` | Sphere test, P8 (typed and parsed from the TeX), base-file checks, families G_t; run with t ≤ 12 on all files; `check3_t30_out.txt`: t ≤ 30 on 52, 57, 64 |
| `table3.py`, `table3_out.txt` | Table 1 against the data, coverage, Table 2 enumeration, mod-4 enumeration |
| `gluecheck3.py`, `gluecheck3_out.txt` | Decomposition of bases 57 and 64 into the 52-disc and a witness-56 disc |
| `vgenfaces3.py`, `vgenfaces3_out.txt` | Faces from the vgen rerun, and \|Aut\| of the order-40 graph |
| `vgen3_out.txt` | vgen rebuild (MAXN 64) results for 48, 56, 57 and for 33 5:27 6:1 9:5 from several start degrees |
