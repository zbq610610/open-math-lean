# Referee 2 report: paper-k2/main.tex ("The 2-spread of maximal planar graphs with minimum degree five")

Date: 2026-12-16. I read `paper-k2/main.tex` (the source; nothing was compiled), `paper-k2/refs.bib`, `REVISIONS.md`,
`extension-k2/` (NOTES.md, all scripts, all of `data/`), `extension-k2/referee1/` (report and outputs) and
`paper-k1/main.tex`. Everything I ran is in `extension-k2/referee2/`. I used only Python 3 (stdlib) and gcc. I
compiled `../tri_init.c` and `../referee1/vgen.c` there, and deleted the binaries afterwards. I edited nothing
outside `referee2/`.

## What I checked and found correct

- **Lemma lower.** The proof is correct, including the equality case and the n ≡ 0 (mod 3) statement.
- **Lemma char, Lemma ring, the insertion lemma and its proof.** These are correct for every m ≥ 3 and every band
  pattern. I re-read every step: injectivity of φ_t and ψ_t, caps avoiding R_1, distinctness, all four vertex
  classes, connectivity, and the Euler count. Nothing in them depends on k = 1.
- **Corollary family.** The proof is correct. It is a genuinely new argument here, since the k = 1 version needs
  λ to be half 5 and half 7.
- **The theorem's residue bookkeeping.** It is correct: n ≥ 24 outside {25, 28, 31} is covered by bases 24, 26,
  27, 29, 34 and 37 according to n mod 6.
- **Proof of Corollary 58.** It is correct.
- **P_6** (`p6check.py`).
  - It is a valid band pattern: correct triple forms, every ring pair in exactly one triple, and every link a path
    with the right ends.
  - λ = 8,5,5,8,5,5.
  - u = (3,1,2,3,1,2) and d = (3,2,1,3,2,1).
  - P_6 is invariant under the shift i ↦ i+3.
  - The data files use the same 12 triples as the paper.
- **Table of excluded sequences.** I re-derived it independently (`seqs2.py`). For n ∈ X the sequences with
  sp_2 ≤ T(n) are exactly the 1, 2, 4, 2 and 2 sequences listed. All the T(n) values are correct.
- **Table of witnesses.** All 20 face lists are connected sphere triangulations, checked with my own checker
  `mycheck.py`, which tests links, connectivity and Euler. Their degree sequences and sp_2 values match the table
  and their `seq` fields. Every T(n) in the table is correct.
- **Base files.** In each, the rings are 18 distinct vertices and the P_6 bands are faces. No cap face meets both
  R_0 and R_2, and no cap face meets R_1. My own construction of G_t for t ≤ 12 gives the predicted degree
  multiset and sp_2 = T(n+6t).
- **Reproductions.**
  - `small_k2.txt` is reproduced byte for byte by `allseq_k.py` with a freshly compiled `tri_init`
    (`small_k2_rerun.txt`).
  - `findtube.py 6 5,5,5,5,8,8 30` on the six base files reports "family t<=30 ok" (`findtube_rerun.txt`).
  - Piping `tri_init` solutions into `findtube.py` reproduces tubed solutions for 24, 26, 27 and 29
    (`findtube_from_search.txt`). The n = 24 and n = 26 hits have the same rings as the base files.
  - Starting `tri_init` from P_6(R_0,R_1) ∪ P_6(R_1,R_2) finds completions for 34 and 37 at once
    (`tubesearch_P6_rerun.txt`).
  - The base files for 34 and 37 do contain P_6 in exactly the preset layout R_k = (6k, …, 6k+5) (`preset.py`).
  - referee1's `vgen.c`, recompiled, gives 0 solutions for all 11 excluded sequences (`vgen_X_rerun.txt`).
- **Claims about the second program.** They match `referee1/report.md` and its output files:
  - the census 1,0,1,1,3,4,12,23,73;
  - all start degrees, with genus pruning off;
  - witnesses at T(n)+1 for all n ∈ X;
  - witnesses at T(n) for 12, 14, 18, 20, 21 and 23–26;
  - families for t ≤ 20;
  - coverage.

No error affects the theorem or the corollary. The issues are below.

## Issues

1. **[error] §3, line 150: the example for d_{P_6}(0) names the wrong vertices.** It says
   "d_{P_6}(0)=3 (a_5,a_0,a_1)". The triples containing b_0 are a_0a_1b_0, a_1a_2b_0, a_2b_0b_1 and a_0b_0b_5, so the
   a-neighbours of b_0 are a_0, a_1 and a_2; a_5 lies in no triple with b_0. The count 3 and λ(0) = 8 are right.
   *Fix:* write "(a_0,a_1,a_2)". It would also help to print the whole vectors u = (3,1,2,3,1,2) and
   d = (3,2,1,3,2,1), so the reader can check every λ.

2. **[error] Discussion, lines 359–360: the claim about k = 1 is false.** The text says "for k=1 and k=2 the
   shortest such rings did not occur in our base graphs, and rings of twice that length were used."
   - For k = 1 the "shortest such ring" would have length k+1 = 2. The definition of a ring requires m ≥ 3, so it
     cannot occur at all; "did not occur" is not the reason.
   - The companion paper uses rings of length 4 **and 8** (P_4, P_8, P_8'), not only twice the length.

   For k = 2 the statement is true: none of the six bases contains a tube of ring length 3 with λ-multiset
   {5,5,8} (`m3_tubes_in_bases.txt`). However, it is nearly vacuous, because the bases were chosen as P_6-tubed
   graphs, and no file records an m = 3 search.
   *Fix:* "For k = 2 rings of length 3 would suffice in principle, but none of the six length-3 band patterns with
   λ-multiset {5,5,8} occurs in our base graphs; we used length 6. (For k = 1, length k+1 = 2 is impossible, and
   lengths 4 and 8 were used.)"

3. **[error] §4, lines 278–281 and §6, lines 348–350: the description of `checkwit.py` is false.** The paper says
   `checkwit.py` "verifies conditions (i)–(iii) of Lemma char". It does not check (ii), connectivity.
   `charcheck` in `findtube.py`, which `checkwit.py` executes, tests only four things:
   - repeated faces;
   - each edge in two faces;
   - V − E + F = 2;
   - each link a single cycle.

   This is not sufficient: a sphere plus a torus has χ = 2 + 0. My test file `fake_sphere_plus_torus.json`
   (icosahedron ⊔ 7-vertex torus) is accepted as a triangulation and rejected only because of its sp_2 value. The
   same applies to the claim that `findtube.py` "checks [G_t] in the same way" and to the claim that each G_t, t ≤ 30,
   was "confirmed to be a maximal planar graph". The actual data are fine: `mycheck.py` and referee1's `check.py`
   both test connectivity, and the insertion lemma proves it anyway.
   *Fix:* add a connectivity test to `charcheck` and re-run it. Alternatively, change the text to "verifies that
   every link is a single cycle and V−E+F=2; connectivity was checked by `check.py`".

4. **[error] Abstract, lines 34–35: the description of the upper-bound construction is overclaimed.** It says
   "The upper bounds for n ≥ 24 come from periodic tubes …; smaller orders use explicit graphs." This is false for
   n = 25, 28 and 31: they are ≥ 24 but use explicit witnesses (NOTES: the solutions for 25 and 28 contain no tube).
   *Fix:* "The upper bounds for n ≥ 24, except n = 25, 28, 31, come from periodic tubes …; the remaining orders use
   explicit graphs."

5. **[gap] §4, "First program", lines 314–316: the validation range does not cover n = 22.** The first program is
   said to be validated against the known counts only for n ≤ 20. The exclusion at n = 22 lies outside that range,
   and the paper offers nothing more for it except agreement with the second program.
   referee1 ran the full census (every degree sequence) for n = 12–24. The totals were 192, 651, 2070 and 7290 for
   n = 21–24, matching A081621 as referee1 remembered it; these values were recalled, not looked up. The census's
   minimum sp_2 per order reproduces the theorem for n ≤ 24 (`referee1/count_d0max*.txt`).
   *Fix:* report this census in the paper, with the caveat that the values for n = 21–24 were not checked against
   the OEIS entry. Better, check them against A081621 or plantri before submission.

6. **[gap] Introduction (lines 69–71) and Corollary 58: the relation to Dutour Sikirić–Deza–Shtogrin is not
   stated.** The paper says DDS "studied ({5,b},3)-spheres with at most three faces of size b", but never says what
   they proved for b = 8. If DDS cover p_b ∈ {1,2,3}, then the nonexistence for p_8 = 1 (n = 15) and the existence
   for p_8 = 2, 3 are already in the literature, and only p_8 ≥ 4 is new. That is how the companion paper treats
   p_7 = 1, 3. NOTES.md says the p_8 ≥ 4 literature has not been checked. As written, the corollary reads as wholly
   new.
   *Fix:* cite the specific DDS theorems (if they apply to b = 8), state which cases are new, and say that the
   literature for p_8 ≥ 4 has not been searched. A DDS citation would also give an independent, non-computer proof
   of the n = 15 exclusion.

7. **[gap] Discussion, lines 358–359: the claim that the inner ring must have average degree 6 is not proved.**
   It is true and short: each triple contains exactly two a–b pairs, and each a–b pair that occurs lies in exactly
   two triples, since b_j is an interior vertex of the path link of a_i. Hence Σ_i u_P(i) = Σ_i d_P(i) = 2m and
   Σλ_P = 6m.
   *Fix:* add this one line, or a sentence after the definition.

8. **[unsupported claim] §4, line 237: the paper says program output is in the repository, but it is not.** The
   claim is "face lists, programs and their output are in the public repository". The only search output in
   `data/` is `small_k2.txt`. There is no log of:
   - the `findtube.py` runs (base discovery, or t ≤ 30 families);
   - the `tubesearch.py` runs (which of the 66 patterns were tried, timeouts);
   - the `checkwit.py` runs.

   The base files have no `found_by` field, unlike the witness files. I reproduced all of these (see above), but
   the statement as written is not supported by the files.
   *Fix:* add the logs, for example `data/findtube_log.txt`, `data/tubesearch_log.txt` and `data/checkwit_out.txt`,
   and a provenance field in the base files. Alternatively, reword the claim to "face lists and programs".

9. **[unsupported claim] §4, lines 271–274: the search was not specific to P_6.**
   - `findtube.py` searches for any of the 66 length-6 patterns with λ-multiset {5^4,8^2}, not specifically for
     P_6; P_6 happened to be the pattern found.
   - `tubesearch.py` tries the 66 patterns in turn. P_6 is number 15 in its order, and the preset layout in the
     34 and 37 files is P_6 (`preset.py`), but the paper suggests that only P_6 was tried.
   - For n = 34 the rings recorded in the file are a different P_6-tube from the preset one. This is harmless but
     unexplained.

   *Fix:* say "searched for a tube of any of the 66 patterns with λ-multiset {5^4,8^2}; in every case the tube found
   is a P_6-tube".

10. **[unsupported claim/minor] §4, lines 314–315: the program name does not match the files.** The paper says "It
    is the program `tri_seq.c` of the companion paper". The companion paper's text never names `tri_seq.c`. The
    program actually in `extension-k2` is `tri_init.c`, which is `tri_seq.c` plus `INIT`/`STOP1` and is otherwise
    identical (I checked with diff). All witness files say `found_by: tri_init`, and `small_k2.txt` does not record
    which binary produced it.
    *Fix:* "the program `extension-k1/independent/tri_seq.c` of the companion paper; here we use its copy
    `tri_init.c`, which only adds a prescribed start (`INIT`) and early stop (`STOP1`)".

11. **[minor] Naming of the AI checker is inconsistent and overclaims.** §4 says "a second reviewer" (line 279),
    "A reviewer" (line 318) and "the reviewer" (lines 281, 348, 350). The AI statement says "A further AI
    instance". There is only one checker. Calling an AI instance a "reviewer" suggests peer review.
    *Fix:* use one name throughout, for example "an independent AI checker (`extension-k2/referee1`)".

12. **[minor] AI statement, lines 366–369: it implies the manuscript was checked.** It says the further AI instance
    "found no mathematical error, and a wording problem it found has been corrected." referee1 checked NOTES.md, the
    data and the k = 1 tube section, not this manuscript; the paper was written afterwards. The corrected wording
    problem ("planar" vs "maximal planar") was in NOTES.md. referee1 also pointed out that the k = 1 Corollary
    cor:family does not carry over, and that point led to the new Corollary family.
    *Fix:* say "it checked the notes and data, not this manuscript", and "the wording problem was in our notes". The
    second sentence would then be consistent with "The paper has not yet been reviewed".

13. **[minor] Introduction, line 55: the companion paper is mentioned but not cited.** "A companion paper treats
    k=1" has no citation.
    *Fix:* add a bib entry or a repository path (`paper-k1`).

14. **[minor] Lemma lower is a reproof of a cited result.** It reproves CSZ Theorem 12(i) for k = 2 without saying
    so.
    *Fix:* add "we include the short proof, which also gives the equality case".

15. **[minor] Lemma char: the order-4 hypothesis is missing from the statement.** The forward direction and the
    definition of F(G) assume order ≥ 4. For example, K_3's single face set fails (i).
    *Fix:* "the set of faces of a maximal planar graph of order at least 4".

16. **[minor] Proof of the theorem, lines 334–335: the hypotheses of Corollary family are not cited.** The proof
    uses only "sp(G,2) = T(n_0)". Corollary family also needs the P_6-tube and minimum degree 5, which come from
    Proposition witness.
    *Fix:* cite Proposition witness there. Also say that the witnesses for n ∈ X give the upper bound T(n)+1.

17. **[minor] Discussion, line 356: "holds without rounding" is the wrong phrase.**
    *Fix:* "is attained without rounding (i.e. MP(n,5,k) = (kn+12)/(k+1))". As in the companion paper, also note
    that this forces n ≡ 12 (mod k+1).

18. **[minor] Several terms are used without definition.**
    - "band" (as in "the two bands"; P(R_k,R_{k+1}) is never named a band) and "inner ring" (Step 2) are used
      without a formal definition.
    - Corollary 58 uses p_8, while the rest of the paper uses n_8.
    - The Iverson bracket appears in the abstract before it is defined. That is acceptable, but the abstract could
      instead write "+1 if n ∈ {…}".

    *Fix:* define band and inner ring after the definition of P(R,S). Write "p_8 (= n_8)" once.

19. **[minor] Remark after Corollary 58 (lines 342–343) covers only p_8 ≥ 4.**
    *Fix:* add "for p_8 = 0, 2, 3 the witnesses of orders 12, 18, 21 in Table 1 are {5,8}-triangulations", so that
    all cases are explicit.

20. **[minor] Description of the first program, lines 307–313: the pruning rules are stated imprecisely, and this
    text was copied from the companion paper.**
    - The code (`legal()` in `tri_init.c`) does not prune "when the number of vertices of some degree exceeds" the
      target. It prunes when the number of vertices of current degree ≥ k exceeds the target number of degree ≥ k,
      and when a degree exceeds the maximum.
    - At closure, it prunes when the closing cycle is not the whole link, or when the number of closed vertices of
      that degree is too large.
    - The companion paper's phrase "labelled in order of creation" was dropped here.

    *Fix:* state the rules as implemented.

21. **[minor] Bibliography: details are unverified, and unused entries remain.**
    - CSZ2026planar (arXiv:2610.11395v1, "Theorem 12(i)"), CLZ2019 "Problem 2" and the DDS description were not
      checked; the paper says as much, and I had no network access.
    - `refs.bib` contains unused entries (KFK2018, KFK2018corr, KM2019, DGMS2009). This is harmless with BibTeX,
      but the file should be cleaned.

## Verdict

The main theorem and Corollary 58 are, in my judgement, **correct as computer-assisted results**:

- the mathematics in Sections 2, 3 and 5 is sound;
- every witness and base file checks out with my own checker;
- the table of excluded sequences is right;
- the first program's search output is reproducible;
- two independent generators agree.

The draft is **not ready to submit as it stands**. It has four factual errors:

- the wrong d_{P_6}(0) example (issue 1);
- the false k = 1 remark in the Discussion (issue 2);
- the false description of `checkwit.py` (issue 3);
- the overclaimed abstract (issue 4).

The n = 22 exclusion should be backed by the census up to n = 24, with those counts checked against A081621
(issue 5). The relation of Corollary 58 to DDS must be stated (issue 6). Several claims about provenance and logs
are not supported by the repository files (issues 8–10). The account of the AI check (issues 11–12) needs
correcting. All of these are straightforward to fix; none requires a new idea. I recommend a minor revision.
