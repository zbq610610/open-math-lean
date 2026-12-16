# Referee 4 report on `paper-k2/main.tex` (revision 2)

Date: 2026-12-16. I read the paper (`main.tex`, `refs.bib`, `REVISIONS.md`) and all support files before I read the
reports of C1–C3. I wrote files only in this directory. I used Python 3 (standard library) and gcc. I deleted the
binary I compiled and the `__pycache__` that my first run of `verifybase.py` created in `extension-k2/`.

## Summary

The mathematics is correct. I checked every proof line by line: Lemma `lower`, Lemma `char`, the band-pattern
facts, Lemma `ring`, the Insertion lemma, Corollary `family`, the residue argument and Corollary `58`. I found no
mathematical error. All computational claims I could test reproduce, and my own third exhaustive method agrees
with both programs of the paper.

The paper is not ready to submit. Four kinds of problem remain:

- one false sentence in the AI statement;
- a literature position that rests on a search the notes say was never done;
- the DDS comparison is only half stated;
- items that only a human can do: authorship, checking the literature, the plantri recount, archiving the data, and
  deciding whether to merge with `paper-k1`.

**Verdict: minor revision** of the manuscript itself. It is **not submittable** until the human items in Section E
are done.

## A. What I ran (all output in this directory)

| file | what it shows |
|---|---|
| `checkwit_out.txt` | `python3 checkwit.py data/*.json`: 20 files, bad 0. Identical to `data/RUNS.md`. |
| `verifybase_out.txt` | `python3 verifybase.py 30 data/base_n*.json`: all six bases have the P6 bands on the stored rings, and G_t is OK for t ≤ 30. bad 0, 0.6 s. Identical to `RUNS.md`. |
| `holefill.py`, `census_12_20.txt`, `excluded_out.txt`, `positive_out.txt` | **New, independent third exhaustive method**, described below. |
| `bandcount.py`, `bandcount_out.txt` | **New:** counts band patterns directly from the paper's Definition, without the generator in `bandpatterns.py`. |
| `repro_found_by.py`, `repro_found_by_out.txt` | **New:** reruns the command in the `found_by` field of each witness file. All 14 witness files (n = 12…31) are reproduced face for face; n = 31 takes 5 min 40 s. |
| `misc_checks.py`, `misc_checks_out.txt` | My own enumeration of the sequences with sp_2 ≤ T(n) for n = 12…26. It equals `small_k2.txt` and Table 2. It also shows that no face meets both R0 and R2 in any base file, and that every n ≤ 20000 is covered (n ≠ 13). |
| `c1_check_rerun_current_files.txt` | C1's `check.py` rerun on the **current** data files. The output is byte-identical to C1's original `referee1/check_data.txt`. This closes C3's issue 3 in substance; the authors never stored this rerun. |
| `sha256_reviewed_files.txt` | Checksums of the files I reviewed, so the data can be frozen at this state. |

**Third method (`holefill.py`).** This is a planar "hole-filling" search, written from scratch.

- **Start.** It begins with the closed wheel of a vertex of a chosen degree. The degrees of its neighbours are
  branched over.
- **State.** The unfilled part of the sphere is kept as a list of holes. Each hole is a disc bounded by a simple
  cycle. Each occurrence of a vertex on a hole carries the number of edges it still needs *inside that hole*.
- **Step.** At an occurrence with the fewest missing edges, it branches over the third vertex of the triangle on
  the next hole edge. That vertex is either a new vertex or any other vertex of the same hole. In the second case
  the hole splits in two, and the remaining degree of the pinched vertex is split between the two holes in every
  possible way.
- **Checks.** Simplicity and degree bounds are the only pruning. Every solution is re-checked from its face list.
  Isomorphism classes come from a BFS canonical code over darts, with both orientations.

So it differs from `tri_seq` (gluing at an open edge with link tests, inside an arbitrary complex) and from `vgen`
(closing whole vertex rotations). Results:

- **Validation.** Iso-class totals for n = 12…21 are 1, 0, 1, 1, 3, 4, 12, 23, 73, 192, which matches A081621 as
  quoted. For 5^12 6^3, 5^16 8^2, 5^18 9^2, 5^18 8^3, 5^16 6^4 8^2, 5^18 6^2 8^3 and 5^19 6 8^2 9 the labelled
  counts equal those of `tri_seq` in `small_k2.txt` and NOTES (3, 1, 1, 4, 588, 220, 9). The class count for
  5^16 6^4 8^2 is 29, as C1 found. For 5^20 8^4 I get 2 classes.
- **Excluded sequences.** All 11 sequences of Table 2 give 0 for **every** possible start degree (30 runs, 5 s in
  total).
- **Further zeros.** The three zero sequences at n = 23 (5^19 7 8^3, 5^20 8 9^2, 5^20 8^2 10) are also 0, matching
  `small_k2.txt`.

So Proposition `exhaust` is now confirmed by three independently written programs with three different methods.

**Band patterns (`bandcount.py`).** Counting directly from the paper's Definition:

- **m = 6.** There are 5472 patterns of length 6. Of these, 96 have λ-multiset {5^4, 8^2}: 66 with both rings in
  the same direction and 30 opposite. The 66 same-direction patterns are exactly the set produced by
  `bandpatterns.py`. P6 as printed satisfies the Definition, with λ = (8,5,5,8,5,5).
- **m = 3.** There are 6 patterns with λ-multiset {5,5,8}, **all** same-direction (see issue 9).

I also recomputed the u- and d-vectors of P6 by hand. They are (3,1,2,3,1,2) and (3,2,1,3,2,1), as printed.

## B. Proofs: checked, no error

- **Lemma `lower`.** Correct, including the equality case and the "in particular" clause.
- **Lemma `char`.** Correct. It uses only that a surface with χ = 2 is the sphere; non-orientable surfaces have
  χ ≤ 1, so no orientation argument is needed.
- **Band-pattern facts and Lemma `ring`.** The remarks after the Definition (m triples of each form, u_P, d_P ≥ 1)
  and Lemma `ring` are correct.
- **Insertion lemma.**
  - Step 2 (the ψ_t argument): ψ_t is injective also for t = 1, where R_{1+t} = R_2 is old.
  - Face count: |F_t| = |F(G)| + 2mt.
  - Step 3: connectivity, and the Euler computation V − F/2 = 2.
  - Step 4: degrees.
- **Corollary `family`.** The window argument and T(n0 + 6t) = T(n0) + 4t are correct.
- **Theorem 1.** The residue cases are right: 24, 26, 27, 29, 34 and 37 cover residues 0, 2, 3, 5, 4 and 1 mod 6.
  The left-over orders 25, 28 and 31 are witnesses.
- **Corollary `58`.** Correct: n = 12 + 3p8, and 15 is the only multiple of 3 in X.
- **Discussion.** The k-general equality argument (degrees in {5, k+6}, n ≡ 12 mod (k+1)) and the
  "average degree 6" count are correct.

## C. Issues

1. **[error] AI statement, l. 394: "Two further AI instances were given the task of finding errors."** The next
   sentences name three checkers: C1, C2 and C3. With this report there are four.
   *Fix:* "Three further AI instances (C1, C2, C3) …", and update the count after this round. Also write
   "C2 and C3 reviewed the first draft and the first revision, respectively" (l. 397).

2. **[unsupported claim] Introduction, l. 77: "We have not found the case p8 ≥ 4 in the literature."** No search
   is documented.
   - `extension-k2/NOTES.md` still says, in Chinese: "whether the case p8 ≥ 4 is already in the literature has not
     yet been checked".
   - `02-literature.md` records searches only for the p7 (k = 1) question.
   - `REVISIONS.md`, round 1, says "p8 ≥ 4 was not found in the literature", which contradicts NOTES.

   The question is classical in form: which face vectors of 3-valent polyhedra with p3 = p4 = p6 = 0 are
   realizable, in the Eberhard/Grünbaum line. For ({5,8},3) with p6 = 0 it may well be known: Grünbaum's
   *Convex Polytopes* §13.3–13.4, Grünbaum 1968 (already in `../refs.bib`), Jendroľ/Jucovič, Fisher,
   Deza–Dutour Sikirić's *Geometry of Chemical Graphs*, and the "fulleroid" papers.
   *Fix:* a human literature search. Until then, write "We do not know whether the case p8 ≥ 4 is in the
   literature".

3. **[gap] Introduction, l. 73–77: the DDS comparison is still only half stated** (C3's issue 5).
   - `02-literature.md` records that DDS Theorem 2 says a ({a,b},3)-sphere with p_b = 2 is either the trivial snub
     prism or needs b/a to be an integer. 8/5 is not, so for b = 8 only the snub octagonal prism remains. That is
     consistent with the n = 18 witness, which is unique: C1 finds 1 class and the witness is the dual of that
     prism.
   - DDS Theorem 3 puts a congruence condition on b for (a,k) = (5,3). The paper must say that b = 8 passes it. If
     it did not, Theorem 3 would contradict the verified n = 21 witness 5^18 8^3.

   *Fix:* state the conclusions of DDS Theorems 1–3 for b = 8 explicitly. Say that the cases p8 = 0, 2, 3 agree
   with them, and what is new: 3-connectedness, and p8 ≥ 4. A human must read DDS Theorems 2 and 3; the notes in
   `../refs.bib` say only Theorems 1 and 3 were read.

4. **[minor] Missing citations.**
   - For p8 = 1 the nonexistence of 1-nearly Platonic graphs applies directly: KFK2018 with its corrigendum, and
     KM2019. The companion paper cites them for p7 = 1, and they already sit unused in this `refs.bib`. Cite them
     next to DDS.
   - plantri is mentioned (l. 401) but not cited. Cite Brinkmann–McKay, "Fast generation of planar graphs", MATCH
     2007.
   - Remove the unused DGMS2009 entry, or cite it.

5. **[gap] §4: the paper gives no soundness or completeness argument for either search program.** It lists pruning
   rules but never says why each is a necessary condition, or why every triangulation with the given sequence is
   reached. For a computer-assisted nonexistence result, a referee at EJC or DM will ask for this. Each program
   needs two or three sentences. C1's report has a model in its "Soundness/Completeness" bullets.

   The description of the first program (l. 331–334) is also incomplete. `legal()` also rejects:
   - a triangle that already exists;
   - an edge that would lie in a third triangle;
   - a closed vertex that would receive another triangle;
   - a degree above the largest prescribed degree.

   *Fix:* list these, or say "among others". This is C2's issue 20, still open.

6. **[minor] §4, l. 306–308: "By (1), the degree sequences … are those of Table 2."** This is a finite enumeration,
   not a direct consequence of (1). *Fix:* "A short enumeration (`allseq_k.py`; checked independently by C1, C3
   and here) shows …". Or give the two-line argument from the proof of Lemma `lower`: n − N8 ≤ T(n) forces
   N8 ≥ n − T(n), and then n6 + 2n7 + Σ_{d≥8}(d−8)n_d ≤ 3T(n) − 2n − 12, which is at most 2.

7. **[minor] §6 is inconsistent with §4.** §6 (l. 373) credits only C1 (t ≤ 20) with the family check, while §4
   (l. 299–300) lists C1, C2 and C3 (t ≤ 20, 12, 15). §6 also repeats §4 and the AI statement. For a short paper,
   merge §6 into §4, or into a single "Computational details" appendix, and keep one account of who checked what.

8. **[minor] Proof of Theorem 1, l. 354: "for every n ≤ 23, n ≠ 13"** should read "12 ≤ n ≤ 23, n ≠ 13".

9. **[minor] Discussion, l. 387–388: "rings of length 3 with degrees 5,5,8, do not occur (in either orientation)".**
   Under the paper's own Definition, all 6 length-3 patterns with λ-multiset {5,5,8} are same-direction; none is
   opposite (`bandcount_out.txt`). So "in either orientation" either means something else, such as the
   orientation of the embedding, or is vacuous. *Fix:* say "no {5,5,8}-tube of length 3 (there are 6 such
   patterns) occurs in any of our 20 graphs". Alternatively, cite NOTES' stronger fact that none of the 3 and 9
   labelled solutions for n = 25 and 28 has a tube of length 3, 6 or 9, if it can be backed by a stored run. At
   present it cannot.

10. **[minor] Small wording points.**
    - The title uses "2-spread", which is never defined. Define it, or retitle.
    - The outline (l. 83–86) says §4 "lists the base graphs and small graphs". It lists only degree sequences; the
      graphs are in the repository. The outline also omits §5–§7.
    - l. 285 "with values λ_P four 5's and two 8's" → "whose λ-values are four 5's and two 8's".
    - l. 335 `\path{extension-k1/independent/tri_seq.c}` is relative to `problems/001-mp-spread`, while the
      directory given at l. 252 is `…/extension-k2`. Give full repository paths.
    - l. 398 mixes `\path{extension-k2/referee2}` with `\path{referee3}`.
    - l. 346 "with one pruning rule switched off": name the rule (C1's genus test).

11. **[minor] Data provenance.**
    - C3's issue 3 asked for C1's `check.py` to be rerun on the final files with the output stored, and for the data
      to be frozen. Neither was done. I did the rerun: `c1_check_rerun_current_files.txt` is identical to C1's
      original output. Checksums are in `sha256_reviewed_files.txt`.
    - The statement in `RUNS.md` and REVISIONS that the faces and rings did not change rests on a git comparison
      that is not stored. Store the checksums with the data.
    - C3's issue 4(b), a log of which `tubesearch` patterns timed out and which failed for n = 34 and 37, is still
      missing. It is harmless, since the proof does not use it.

12. **[minor] Supporting material (not the paper): REVISIONS round 2 claims a fix that was only partly made.**
    Round 2 says the NOTES.md claim that "every n ≤ 26 was exhausted" was corrected. But the "候选结论" (candidate
    result) line in NOTES.md still says "n ≤ 26 由穷举" ("n ≤ 26 by exhaustive search"), although n = 24 and 26 were
    never fully searched.
    The status line is also out of date and contradicts the rest of NOTES:
    - it still says one AI review, though there are now four;
    - it says "全部未复核" ("none of it re-checked").

    NOTES also still says the p8 ≥ 4 literature has not been checked (issue 2).

13. **[unsupported claim, carried over] Literature and data facts that only a human can confirm.**
    - CSZ2026planar Theorem 12(i).
    - CLZ2019 Problem 2 as the origin of the question for δ ∈ {3,4,5}.
    - DDS Theorems 1–3 as described.
    - Whether BM2005 or A081621 really give 1, 0, …, 7290 for n = 12…24. The n = 21–24 values rest on an
      unarchived WebFetch mentioned in `REVISIONS.md` and on C1's memory. My census reaches only n = 21.
    - Whether the GitHub repository URL is public and contains these files.

## D. Coherence as a submittable short paper

- **Strengths.** The structure is clear:
  - the statement;
  - an elementary lower bound with its equality case;
  - a clean, self-contained insertion lemma;
  - finitely many computer-found base graphs;
  - two computer-assisted nonexistence results.

  The abstract and introduction match the body. Every cross-reference I followed points to the right object:
  Lemma `char` in the Insertion proof, Proposition `exhaust` from the intro, Table `exc`, Corollary `family` in the
  proof of the theorem, and `sec:computer` in Step 2.
- **Overlap with `paper-k1`.** §3 (Lemma `char` up to Lemma `insert`) is nearly verbatim in both. Submitting both
  papers separately invites a duplicate-publication objection, and each paper alone is thin for EJC or DM. I
  strongly recommend **merging k = 1 and k = 2 into one paper**, with one insertion lemma, two band patterns and two
  tables. That would also give a natural place for the general-k discussion.
- **Placement of the verification story.** The verification account (AI checkers by name, referee directories)
  sits in the main text in three places (§4, §6, AI statement). Journals expect one short computational-methods
  section or appendix and one disclosure statement. AI may not be an author. A human author must take
  responsibility, and the current text says no human has checked anything.
- **Corollary `58`.** This dual statement about cubic polyhedra with only pentagons and octagons is likely to
  interest a wider audience than MP(n,5,2). Its novelty must be settled first (issue 2).

## E. What a human must do before submission

1. Author names, affiliations and date (`\author{[Author name]}`, `\date{Draft, \today}`), and the same in the
   `K1paper` bib entry.
2. Check the proofs by hand. I found no error, but the journal needs a human who vouches for them. Then rewrite the
   AI statement: who checked what, and that a human now has.
3. Literature:
   - read CSZ2026planar (Theorem 12(i)), CLZ2019 (Problem 2) and DDS (Theorems 1–3, especially what Theorem 3 says
     for b = 8);
   - search the Eberhard-type and fulleroid literature for ({5,8},3)-polyhedra with p6 = 0 (issue 2);
   - check the BM2005/A081621 counts for n ≤ 24.
4. An independent plantri recount, at least for n ≤ 22 and the 11 sequences of Table 2. The tool is publicly
   available; it was not installed here.
5. Decide whether to merge with `paper-k1` (Section D). If the papers stay separate, rewrite §3 so that it is not
   copied verbatim.
6. Archive the code and data under a DOI, for example Zenodo, with a README mapping each claim to a file and
   command. Freeze the data with checksums, and check that the GitHub URL is public.
7. Compile the paper. There is no LaTeX on this machine. I saw no syntax problems in the source, but the table
   layout, the `\path` line breaks and the bibliography output (amsplain) have not been seen.
8. Choose the journal and adapt to its format and AI-disclosure policy.

## Verdict

**Minor revision.** The mathematics and the computations are sound. Issue 1 is a factual error in the text.
Issues 2 and 3 concern the literature context of Corollary `58` and must be resolved by a human. The rest is
presentation. The paper is not submittable until the items in Section E are done.
