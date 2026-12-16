# Referee 3 report: paper-k2/main.tex, revision 1

Paper: "The 2-spread of maximal planar graphs with minimum degree five".
Claims: MP(n,5,2) = T(n) + [n in {15,16,17,19,22}] for n >= 12, n != 13; a {5,8}-triangulation with p8 vertices of degree 8 exists iff p8 != 1.

Date: 2026-12-16. I read `paper-k2/main.tex` (source only; nothing was compiled), `refs.bib` and `REVISIONS.md`. I also read every script and data file in `extension-k2/` and the relevant parts of `paper-k1/main.tex`. I read the reports in `referee1/` and `referee2/` only after forming my own view.

All my files are in `extension-k2/referee3/`:

| File | Purpose |
|---|---|
| `verify3.py` | Checks all 20 data files with my own code. For the base files it also checks the rings and the P_6 bands, using the triple list exactly as printed in the paper, then builds G_t for t <= 15 from the recorded rings and checks it. |
| `patterns3.py` | Enumerates band patterns directly from the paper's Definition. It does not use the cyclic-word construction of `bandpatterns.py`. |
| `cmp6.py` | Compares my enumeration with `bandpatterns.py`. |
| `m3tubes.py` | Searches every data graph for length-3 tubes with λ-multiset {5,5,8}. |
| `seqs3.py` | Lists every degree sequence with sp_2 <= T(n) for 12 <= n <= 26. |
| `rerun_tri_init_X.txt` | Results of re-running a freshly compiled `tri_init.c` on the 11 excluded sequences. The binary was deleted afterwards. |

Each script's output is in a `*_out.txt` file. I edited nothing outside `referee3/`.

## What I verified and found correct

**Lemma lower.** I checked it line by line.
- n_5 = 12 + n_7 + Σ_{d>=8}(d−6)n_d >= 12 + n_7 + 2N_8.
- n >= n_5 + N_8 >= 12 + 3N_8.
- The equality case holds exactly when n_6 = n_7 = 0 and every degree >= 8 equals 8.
- In a {5,8}-triangulation, sp = n_5 because n_5 > n_8 and no window contains both 5 and 8.
- The "n ≡ 0 (mod 3)" consequence follows.

All correct.

**Lemma char.** Both directions are correct:
- each edge lies in exactly two members;
- vertex stars are cones over cycles, so the complex is a closed surface;
- it is connected and has χ = 2, so it is a sphere;
- |V| >= 4 holds automatically;
- the 1-skeleton is simple with triangular faces.

**Band pattern remarks.** The remarks after the Definition are correct: there are m triples of each form, the link interiors are as stated, and u, d >= 1.

**P_6.** I recomputed everything by hand and by script.
- Every a-pair and every b-pair lies in exactly one triple.
- The links are:

| vertex | link |
|---|---|
| a_0 | a_5 b_4 b_5 b_0 a_1 |
| a_1 | a_0 b_0 a_2 |
| a_2 | a_1 b_0 b_1 a_3 |
| a_3 | a_2 b_1 b_2 b_3 a_4 |
| a_4 | a_3 b_3 a_5 |
| a_5 | a_4 b_3 b_4 a_0 |
| b_0 | b_5 a_0 a_1 a_2 b_1 |
| b_1 | b_0 a_2 a_3 b_2 |
| b_2 | b_1 a_3 b_3 |
| b_3 | b_2 a_3 a_4 a_5 b_4 |
| b_4 | b_3 a_5 a_0 b_5 |
| b_5 | b_4 a_0 b_0 |

- Hence u = (3,1,2,3,1,2), d = (3,2,1,3,2,1) and λ = (8,5,5,8,5,5).
- Both printed examples are now correct: u(0) = 3 via b_4, b_5, b_0; d(0) = 3 via a_0, a_1, a_2; u(1) = 1; d(1) = 2 via a_2, a_3.

**Lemma ring and the Insertion lemma.** I checked every step and found them correct for any m >= 3 and any pattern:
- injectivity of φ_t and of ψ_t, including the case t = 1, where ψ_1 maps R_1 to R_2 and R_2 to R_3;
- Step 1 (caps avoid R_1);
- distinctness of members and the count |F_t| = |F(G)| + 2mt;
- the links in all four vertex classes;
- the connectivity argument, including why the last vertex of the path is not in R_1;
- the Euler count, which uses |V(G_t)| = |V(G)| + mt;
- the degree multiset.

**Corollary family.** Correct. No window {d, d+1, d+2} contains both 5 and 8, so every window count grows by at most 4t. Also T(n_0 + 6t) = T(n_0) + 4t.

**Theorem proof.**
- Residues: 24, 26, 27, 29, 34, 37 are ≡ 0, 2, 3, 5, 4, 1 (mod 6). Starting each family at its base leaves uncovered among n >= 24 exactly 25, 28 and 31, and these have witnesses.
- Small orders: every n in [12,23] except 13 has a witness.
- For n in X the lower bound comes from Proposition exhaust and the upper bound from the witnesses.

Correct.

**Corollary 58.** Correct.
- A {5,8}-triangulation with p_8 vertices of degree 8 has n = 12 + 3p_8 >= 12, n ≠ 13.
- 15 is the only multiple of 3 in X.
- The explicit list covers every case: p_8 = 0, 2, 3 come from orders 12, 18, 21; p_8 = 4 + 2t comes from the family of 24; p_8 = 5 + 2t comes from the family of 27.

**Discussion.** The average-degree argument is correct: each occurring a–b pair lies in exactly two triples and each triple contains two such pairs, so Σu = Σd = 2m and Σλ = 6m. The "only {5, k+6}" claim is correct. The ring-length remark about the companion paper (lengths 4 and 8, degrees 5 and 7) matches `paper-k1`.

**Data, checked with my own code** (`verify3_out.txt`).
- All 20 face lists are sphere triangulations. My checker tests links, edge multiplicity, connectivity and Euler characteristic. As a further independent test it checks coherent orientability, and it rejects referee2's sphere-plus-torus file.
- Every degree sequence, sp_2 value and T(n) in Table 1 is correct.
- In each base file the recorded rings consist of 18 distinct vertices, and both P_6 bands, with the triples exactly as printed in the paper, are faces.
- R_1 has degrees (8,5,5,8,5,5).
- No cap face meets R_1, and no cap face meets both R_0 and R_2.
- G_t for t = 0..15, built from the recorded rings, is a sphere triangulation of order n_0 + 6t with the predicted degree multiset, minimum degree 5 and sp_2 = T(n_0 + 6t).

**Table 2** (`seqs3_out.txt`). My own enumeration gives exactly the listed 1, 2, 4, 2 and 2 sequences for n in X. It also agrees with every n block of `data/small_k2.txt`.

**Reproduction.** A recompiled `tri_init.c` gives 0 labelled solutions for all 11 excluded sequences (`rerun_tri_init_X.txt`). This reproduces the run; it is not an independent check.

**First program.** The description now matches `tri_init.c`/`tri_seq.c` (the selection rule, the open-edge choice and all pruning rules). `diff` confirms that `tri_init.c` is `tri_seq.c` plus `INIT` and `STOP1`. The program is sound and complete for a prescribed degree sequence: every rejection rule is valid for a sub-complex of a target triangulation, and the labelling is forced once the starting wheel is fixed. Its validation for n <= 20 is recorded in `extension-k1/independent/allseq_classes.txt`.

**Second program.** The claims match `referee1/`:
- the census 1,0,1,1,3,4,12,23,73,192,651,2070,7290 (`count_d0max*.txt`);
- the runs with all start degrees and with genus pruning off;
- witnesses at T(n)+1 and at T(n).

The census values also agree with A081621 as I know it, though I could not look the entry up.

**Revisions.** I checked each item of `REVISIONS.md` round 1, and every one was made, with three partial exceptions:
- item 6 (DDS) is only partly done; see issue 5;
- the logs requested by C2's item 8 are only partly present; see issue 4;
- the remark "n ≡ 12 (mod k+1)" from C2's item 17 was not added.

Specific checks:
- `checkwit.py` now rejects the disconnected test file.
- `RUNS.md` exists.
- `found_by` fields are present in all files.
- The citation keys CLZ2019, CSZ2026planar, K1paper, BM2005, OEIS_A081621 and DDS2011 all exist in `refs.bib`.

The revision did introduce new errors: issues 1 and 2.

**No mathematical error affects Theorem 1 or Corollary 58.**

## Issues

1. **[error] §4, line 283: "(there are 66)" is false for the paper's own Definition.** The Definition does not require the two rings to run in the same direction, so it admits "reflected" patterns, in which the b-indices run opposite to the a-indices.
   - Enumerating straight from the Definition (`patterns3.py`) gives 5472 band patterns of length 6. `bandpatterns.py` gives 2736.
   - The extra 2736 are exactly the images of the coherent patterns under b_j ↦ b_{−j} (`cmp6_out.txt`).
   - Of the 5472, **96** have λ-multiset {5^4, 8^2}, not 66.
   - An explicit valid pattern missing from the author's list, with λ = (8,5,5,8,5,5): {a0a1b0, a1a2b0, a2a3b0, a3b0b5, a3b4b5, a3b3b4, a3b2b3, a3a4b2, a4b1b2, a4a5b1, a5b0b1, a0a5b0}. I checked all twelve links by hand; for example, the link of a_3 is a_2 b_0 b_5 b_4 b_3 b_2 a_4.

   Lemma ring and the Insertion lemma hold for reflected patterns as well. So the sentence "trying every band pattern of length 6 whose values λ_P are four 5's and two 8's" is false: only the 66 coherently oriented ones were tried (by `findtube.py`/`tubesearch.py` via `bandpatterns.py`). The results are unaffected, because tubes were found anyway.

   The length-3 remark in the Discussion survives. For m = 3 the Definition gives 42 patterns. The six with λ-multiset {5,5,8} are all coherent; the reflected ones have multisets (4,6,8), (5,6,7) and (6,6,6). None of the six occurs in any of the 20 data graphs (`m3tubes_out.txt`).

   *Fix:* write "the 66 such patterns in which both rings are traversed in the same direction (96 in all under the Definition)", or add the coherence condition to the Definition. Then say whether the reflected ("glide") tubes were searched.

2. **[error] §4, line 285: "the 12 triangles of P(R_0,R_1) ∪ P(R_1,R_2)" should be 24.** Each band has 2m = 12 triples. `tubesearch.py` presets all 24, and the proof of the Insertion lemma itself uses |P(R,S)| = 2m. *Fix:* "24 triangles".

3. **[unsupported claim] §4, lines 290–294, §6 and the AI statement: the independent checks and `RUNS.md` do not refer to the current base files.**
   - All six `base_n*.json` were rewritten at 08:44:04 (all within a few milliseconds). That is after C1's checks (`referee1/check_data.txt`, 08:17) and after C2's (08:32).
   - The `rings` fields now differ from the tubes that C2's rerun reported.
   - The tubes printed in `data/RUNS.md` differ from the recorded `rings` for all six files. They also differ from what `findtube.py` prints when I rerun it now on the current files, for n = 24 and 37 (for n = 34 the rerun agrees with the recorded `rings`).
   - All of these are valid P_6-tubes: I checked the `RUNS.md` tubes, the recorded rings and the rerun tubes against the current faces.
   - I reran C1's `check.py` on the current files and it reports ALL OK. My own check of the recorded rings for t <= 15 also passes.

   So nothing is wrong mathematically. But the statements "checked ... independently by `check.py` of C1", "C1 did so ... for t <= 20" and "C1 ... checked all data files and families" describe earlier versions of the files. The `findtube.py` family runs never used the recorded rings at all: `findtube.py` re-searches for a tube. And "The output of these runs is in `data/RUNS.md`" is not reproducible from the files as they stand; C1's output is in `referee1/check_data.txt`, not in `RUNS.md`.

   *Fix:*
   - Make the family check use the `rings` stored in each file.
   - Rerun C1's `check.py` on the final files and store its output.
   - Record the exact command lines in `RUNS.md`.
   - Freeze the data before the next review.

4. **[minor] §4, lines 281–287: the search descriptions are inexact.**
   - (a) "we searched all solutions of that sequence for a tube, trying every band pattern". In fact `findtube.py` stops at the first solution that contains a tube, and within it at the first pattern that hits; `tubes()` uses `maxhits = 1`, and there is a `break` after the first tubed line.
   - (b) For orders 34 and 37, `tubesearch.py` runs each pattern with a timeout (60 s and 120 s per `found_by`) and stopped at the first hit, pattern no. 15. Which of the first 15 patterns failed and which merely timed out is not logged (C2's item 8, still open).
   - (c) `findtube.py` only prints "not at bound" when sp_2(G_t) ≠ T. It does not set its `ok` flag, and it checks minimum degree only through the degree multiset, so "checks it in the same way" as `checkwit.py` is loose. The recorded output contains no such line, so the claim is supported in substance.

   *Fix:* reword (a) and (b), add a `tubesearch` log, and make (c) a hard failure.

5. **[gap] Introduction, lines 72–75: the DDS relation is still not stated (C2's issue 6 is only half addressed).**
   - The text says that the cases p_8 <= 3 "fall under their work" but never says what DDS proved for b = 8.
   - `refs.bib` in the parent directory records that DDS Theorems 1 and 3 (p_b = 1 and p_b = 3) were read, and the companion paper cites them precisely for b = 7.
   - If DDS Theorem 1 excludes ({5,8},3)-spheres with p_8 = 1, that is a non-computer proof of the n = 15 exclusion (non-existence transfers even though their spheres need not be 3-connected), and the paper should say so.
   - If DDS show existence for p_8 = 2 or 3, the paper should note that this does not by itself give 3-connected spheres, so the witnesses are still needed.

   *Fix:* state the DDS results for b = 8 with theorem numbers, and say which cases of Corollary 58 are new.

6. **[minor] §6: "C1 also checked that the witnesses and the families together cover every order n >= 12, n ≠ 13".** `referee1/coverage.py` checks n <= 5000. Every order follows from the residue argument in the proof, not from that check. *Fix:* "for n <= 5000; the general case is the residue argument in the proof".

7. **[minor] §3, after P_6.** Print the full vectors u = (3,1,2,3,1,2) and d = (3,2,1,3,2,1) instead of two examples, so that a reader can check every λ value at a glance.

8. **[minor] Discussion.**
   - Add that "attained without rounding" forces n ≡ 12 (mod k+1). C2 requested this and it was not added.
   - The m = 3 remark could say that no length-3 tube occurs in any of the 20 data graphs, and that both orientations were considered (see issue 1).

9. **[minor] Introduction, line 72: "Its dual" has an unclear antecedent.** The preceding sentence is about the notation p_8. *Fix:* "The dual of a {5,8}-triangulation is ...".

10. **[minor] Abstract: "both validated against the known numbers".** The first program was validated only for n <= 20, while the n = 22 exclusion relies on it. The second program was validated for n <= 24. *Fix:* give the ranges.

11. **[unsupported claim] Citations.** I could not check these without network access:
    - CSZ2026planar (arXiv:2610.11395v1, Theorem 12(i));
    - CLZ2019, Problem 2, as the origin of the question for δ in {3,4,5};
    - the DDS description;
    - the A081621 values for n = 21–24. `REVISIONS.md` says they were read with WebFetch, but no record of that is in the repository.

    The attributions are plausible and consistent with the parent `refs.bib` notes and with `paper-k1`. They still need human checking, as the AI statement already says.

12. **[minor] Supporting material (not the paper): `NOTES.md` is out of date and overclaims.**
    - It says that every n <= 26 row was fully exhausted. No output for n = 24 or n = 26 exists; `small_k2.txt` covers 12–23 and 25.
    - It says that the n = 12–20 results are in `small_k2.txt`.
    - It says that the DDS literature has not been checked.

    The paper does not rely on any of these, but the notes should be brought in line before release.

## Not done by me

I did not write a third exhaustive generator. Proposition exhaust therefore rests on the two existing programs (`tri_seq`/`tri_init` and `vgen.c`). Both are validated against the published census, and the excluded sequences are tiny searches: at most about 1.1 million nodes, taking seconds. An independent `plantri` recount for n <= 22, which the authors already list as to-do, would close this.

## Verdict

The mathematics is correct. Lemmas lower, char, ring and insert, Corollary family, the residue bookkeeping, Corollary 58 and the Discussion's argument all check out, and every number in Tables 1 and 2 is right. All base files contain the P_6 bands exactly as printed, and their families verify independently. As a computer-assisted result, the theorem is, in my judgement, correct.

Revision 1 fixed what C2 asked for, but it introduced two new false statements about the computation:
- the count 66, which under the paper's own Definition is 96 (issue 1);
- "12 triangles", which should be 24 (issue 2).

Also, the provenance of the independent checks is stale because the base files were rewritten after both AI checks (issue 3).

**Recommendation:** minor revision. Fix issues 1–3 and 5. Freeze the data files and re-record all checks on the final files. The rest is cosmetic.
