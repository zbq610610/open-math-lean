# Referee report 6: paper-k1/main.tex, revision 2

## Verdict

I found no mathematical error. The proofs of Lemmas lem:lower, lem:char, lem:ring and lem:insert, the band-pattern definition and its "automatically" paragraph, Corollary cor:family, the proof of the main theorem and Corollary cor:57 are correct as written. Every table entry I could check against the data matches.

The problems are these:
- one citation claim (DGMS, "in particular") that the repository notes do not support and that may not follow from the cited theorem;
- one wrong statement of where a witness came from;
- an AI statement that misdescribes what the earlier reviews found and what was fixed;
- inconsistent wording about who checked what;
- citations that the notes say were not read;
- leftover draft and note-to-self text.

Revision 2 fixed every issue that REVISIONS.md marks as fixed. The items REVISIONS.md defers to a human are still open, and the AI statement wrongly implies they were fixed (issue 3).

## What I checked (scripts in /tmp/referee6)

- **Proofs.** I read every proof line by line, including:
  - the algebra of Lemma lem:lower;
  - injectivity of ψ_t in Step 2, also for t = 1;
  - the count |F_t| = |F(G)| + 2mt;
  - connectivity in Step 3;
  - χ = |V(G)| − |F(G)|/2 = 2;
  - T(n0) + mt/2 = T(n0 + mt);
  - the residue split for n ≥ 35;
  - 2p + 12 ∈ E if and only if p ∈ {1, 3, 5, 7};
  - the Discussion's equality claim for the bound (kn+12)/(k+1). It is correct: equality forces A = n5 and every degree in {5, k+6}.
- **check.py, written independently of the repository code.**
  - The three patterns in Table tab:patterns, transcribed from the TeX, satisfy the definition. Their λ values are 5577, 55577775 and 55775577.
  - All 23 data-backed rows of Table tab:wit satisfy conditions (i)–(iii) of Lemma lem:char, with the stated n, degree sequence, minimum degree 5, sp1 and T(n). The files used are small_n14 to small_n29 (with small_n15_k1 and small_n17_k1), n30_57_example, base_n31/32/33, n34_57_example, and the n38/n42 tube8 examples.
  - P(R0,R1) ∪ P(R1,R2) ⊆ F(G), with R0 = 0..m−1, R1 = m..2m−1 and R2 = 2m..3m−1. This holds for P4 in bases 31/32/33, for P8 in both n38 files and for P8' in both n42 files.
  - No cap face meets R1, and none meets both R0 and R2.
  - My own construction of F_t, exactly as the paper defines it, for t = 0..6 on all five bases gives sphere triangulations. The order, face count and degree multiset are as Lemma lem:insert states, with minimum degree 5 and sp1 = T(n).
- **seqs.py and classes.py.**
  - The sequence lists in independent/allseq_results.txt are exactly all sequences with minimum degree 5 and Σ(6−d) = 12, for n = 12..20.
  - The sp column is correct, and the minimum sp1 over sequences that have solutions equals the "min sp" row of Table tab:exhaust.
  - I recompiled tri_seq.c in /tmp and reduced its face lists with my own canonical form (BFS planar code over all darts and both orientations). Class counts are 1, 0, 1, 1, 3, 4, 12, 23, 73 for n = 12..20, as in the paper.
  - tri_seq gives 0 labelled solutions for 5^17 7^5 and for 5^19 7^7.

## Issues

1. **gap (citation), l.79–81 and l.383–385.** "DGMS proved an Eberhard-type theorem …; in particular infinitely many p occur." The repository has no record that DGMS was read.
   - 02-literature.md lists it under "still to check" and says it "does not answer directly".
   - ../refs.bib has no entry for it, and REVISIONS.md leaves its status to a human.
   - Eberhard-type theorems prescribe the other face counts subject to Euler's relation. If DGMS's hypothesis is Σ_{k≠5,7}(6−k)p_k = 12, as in Eberhard's theorem with hexagons replaced by pentagon–heptagon pairs, then the pure case p_k = 0 for k ≠ 5, 7 is not covered. The "in particular" would then be false.
   - The Discussion paraphrase ("for prescribed numbers of faces of other sizes, infinitely many pairs (p5,p7) are realizable") also omits the hypothesis.
   - Fix: read DGMS and quote its exact hypothesis. Otherwise delete "in particular infinitely many p occur"; Corollary cor:57 gives infinitely many p anyway. Rephrase the Discussion as "for prescribed numbers of other faces satisfying [their condition]".

2. **error (wrong provenance), l.293–294.** "The other graphs were found by computer: by local search; …" covers the order-17 witness, which was not found by local search.
   - NOTES.md l.18 says the annealing search did not find n = 15 or 17 at the target value.
   - NOTES.md l.149–152 records small_n17_k1.json (and small_n15_k1.json) as output of the exhaustive program tri_seq. The file itself starts with the labelled full wheel 0;1..7 that tri_seq uses.
   - Fix: "for order 17 by the exhaustive search described below; the remaining orders ≤ 29 by local search; …".

3. **error (disclosure is inaccurate), AI statement l.391–396.** The sentence "they reported wording and citation issues, which have been addressed, and no mathematical error" is wrong on two counts.
   - (a) The issues were not only wording and citation:
     - Referee 4 #1 and Referee 5 #1 were classed as errors: false statements about what had been verified and about independence.
     - Referee 4 #24 was a false mathematical statement in the Discussion.
   - (b) Not all were addressed. REVISIONS.md defers these to a human:
     - the plantri cross-check;
     - the DGMS published version;
     - which DDS version the theorem numbers refer to;
     - the arXiv version numbers in the bibliography.
   - Fix, for example: "…reported no error in the proofs, but found inaccurate statements about how the computations were checked and one false remark in the Discussion; these were corrected. Their suggestions [list] remain open."

4. **wording (disclosure), l.392–393.** "one rechecked the computations." That instance also contributed computations.
   - It wrote independent/tri.c (NOTES.md l.88; PROGRESS.md l.22).
   - tri.c found the order-30 witness. Its 64-vertex versions found the order-34, 38 and 42 witnesses, and the main exhaustive program tri_seq is derived from it.
   - The statement that the computer searches were produced by "an AI system" and that the further instances only looked for errors therefore understates that instance's role.
   - PROGRESS.md l.26 also records a separate AI review of the insertion-lemma draft. Please recount the instances (four or five?).
   - Fix: state each instance's role accurately.

5. **wording (draft text), l.20–21, l.378–379.** These must be removed or resolved before submission:
   - the "[Author name]" placeholder and "Draft, \today";
   - "The results have not yet been checked by a human, and no part of this paper is formally verified in Lean."
   - That sentence reads as a repository status note. Lean is mentioned nowhere else, and a journal will not consider a paper whose responsible author has not checked it.
   - l.371, "have hand proofs", is ambiguous next to l.378. Write "have complete written proofs" if that is what is meant.

6. **wording (inconsistent terminology), l.297–301, l.332, l.373–375, l.392.** Who did what is described inconsistently:
   - l.297–298 says "two of the reviewers mentioned at the end of the paper", but the end of the paper says "AI instances", not "reviewers";
   - l.300 and l.373 say "the project's (insertion) program(s)", and "project" is never defined;
   - the text varies between "a reviewer", "an independent reviewer" and "separately written" without saying separate from what. At l.330 the Python program enum57.py was written by the main AI, separately from tri.c, which a reviewer wrote.
   - Fix: give the instances names once (e.g. Reviewers A–D in the AI statement), refer to them by those names, and name the programs (tri_seq, enum57.py, gen5.c/gen57.c, k1family.py, insert_band.py) with their paths in the repository.

7. **gap (reproducibility), Table tab:exhaust (l.343) and check (a) l.326–327.** The "classes" row is not backed by any output file in the repository.
   - independent/allseq_results.txt holds only labelled counts.
   - The class counts appear only in NOTES.md and the referee reports.
   - I reproduced them (1, 0, 1, 1, 3, 4, 12, 23, 73), but a reader cannot check them from the stated data.
   - Fix: add the canon.py output (classes per n and per sequence) to the repository and cite the file.

8. **gap (minor; the argument can be made stronger), l.326–335 and l.353–355.**
   - Agreement of the class totals with Brinkmann–McKay for every n ≤ 20 implies that the search found every class. Proposition prop:exhaust(2), and part (1) for n = 14 and 18, then follow without trusting the search's completeness. The paper calls this a "check" but does not draw that conclusion.
   - Check (c) says only that the independent program reproduced the class counts. It does not say that its solutions for n = 15 and 17 have the stated degree sequences. Referee 4 recorded that they do: 13 solutions, all 5^12 6^3; 189 solutions, split 99/90.
   - The abstract's "repeated with an independently written program" needs that statement.
   - Also, n = 15 follows at once from the count 1 and the C26 witness.
   - Fix: add these two sentences.

9. **wording (ambiguous data reference), caption l.290.** "the face lists are in data/" does not say which file belongs to which row.
   - For n = 30 there are three candidates:
     - small_n30.json, whose sequence is 5^21 6 7^7 8 with sp1 = 22, which contradicts the table row;
     - base_n30_x.json, also sp1 = 22;
     - n30_57_example.json, the correct one.
   - base_n34_x.json likewise has sp1 = 24, not 23.
   - Fix: give the file name for each row in a footnote or a README in data/, and mark the superseded files.

10. **wording, l.299.** "with the rings labelled as in the data files" does not say what the labelling is.
    - Fix: "R0 = (0,…,m−1), R1 = (m,…,2m−1), R2 = (2m,…,3m−1)". This is what my check and the referees' checks used, and it lets a reader verify Proposition prop:witness directly.

11. **wording, l.220.** "(in fact none does, but we do not need this)" is asserted without proof in a general argument.
    - It is true: the two bands form an annulus (χ = 3m − 7m + 4m = 0, two boundary cycles), so each cap face lies in one of the complementary discs.
    - Fix: give that one-line reason, or say "(in the five base graphs none does; the argument does not need this)". Also split the sentence; it is 50 words long.

12. **gap (one-line step), Lemma lem:lower proof, l.106–107.** "If … sp(G,1) = T(n) = (n+12)/2, then Σε = 0" uses n5 + n6 ≤ sp(G,1), which is not stated.
    - Fix: "…then (n+12)/2 ≤ n5 + n6 ≤ sp(G,1) = (n+12)/2, so Σε = 0".

13. **wording (undefined or overloaded notation).**
    - (a) l.148: "ring pair" is undefined. Write "one of the pairs a_i a_{i+1}, b_j b_{j+1}".
    - (b) l.61 uses E for the exceptional set {14, 15, 17, 18, 22, 26}, while l.124 and l.233 use E(·) for edge sets. Rename the set, e.g. to 𝓔 or X.
    - (c) l.190: the definition of a P-tube does not say that G is maximal planar, though F(G) is defined only for such G.
    - (d) l.243: Corollary cor:family needs m even. Say so.
    - (e) l.359–360: n0 is used for the P8 and P8' cases but defined only in the P4 case.
    - (f) l.132: "(and |V| ≥ 4)" is unexplained. Write "(each link has at least 3 vertices, so |V| ≥ 4)".
    - (g) l.234 uses |F(G)| = 2|V(G)| − 4 silently. Cite Euler's formula or condition (iii) for G.

14. **wording, l.69 and l.74–75.** "Triangulation" is never defined as simplicial, i.e. without multiple edges. Corollary cor:57 is false or unclear for triangulations with multiple edges, and its proof goes through Lemma lem:lower, which is about maximal planar graphs.
    - Fix: "a (simplicial) triangulation, i.e. a maximal planar graph, is a {5,7}-triangulation if …".

15. **citation (not read per the repository's own notes), l.78–79 and refs.bib.**
    - KM2019 is cited, but its bib note in ../refs.bib says "title only seen, paper not read". REVISIONS.md also says a human must read it before submission.
    - For KFK2018, only the zbMATH review is recorded.
    - For DDS2011, the theorem numbers come from the arXiv/ar5iv version, but the bib entry also names the 2013 book chapter. State that the numbers refer to arXiv:1112.3320, or check them in the chapter.
    - For DGMS2009, see issue 1.
    - For BM2005, the issue number and DOI in paper-k1/refs.bib have no verification record in the notes.
    - For CSZ2026planar, give the arXiv version used (v1).
    - Fix: read these sources or drop them. A "see also" should cite only works the authors have read.

16. **notes inconsistency (not in the paper, but relevant to l.57).** The notes still disagree about what Example 14 of CSZ states.
    - 02-literature.md says it gives MP(24,5,0) = 12, with no mention of k = 1.
    - NOTES.md l.11 says it gives MP(24,5,1) ≥ 18.
    - REVISIONS.md says a reread confirmed both, but 02-literature.md was not updated. Referee 4 #4 flagged this disagreement.
    - Fix: record the reread, with the version and date, in 02-literature.md.

17. **wording (minor accuracy), l.330–331.** "gives the same counts for {5,7} sequences with n ≤ 26": per enum57_results.txt, the n = 24 count (357) comes from the first version of enum57.py, before the multi-fan branch. The current version was not rerun at n = 24; only enum57_alt.py rechecked it.
    - Fix: say so, or rerun the current enum57.py at n = 24.

18. **presentation.**
    - (a) l.293–296: the sentence "found by computer: by local search; for orders 30 and 34 by …; and for orders 38 and 42 by …" is hard to parse. Use a list of orders and methods.
    - (b) l.260: a GitHub URL is not a permanent archive. Referee 4 #18 asked for a URL or a DOI; give an archived snapshot (e.g. a Zenodo DOI) together with a commit hash.
    - (c) Table tab:patterns: a p{11.2cm} column plus two further columns at \small comes close to the 16.5 cm text width. I could not compile (no TeX installed), so check for an overfull box.
    - (d) The notation varies: p_7 in the abstract and Discussion, p in Corollary cor:57. Unify.
    - (e) The remark environment is defined but never used; this is harmless.
