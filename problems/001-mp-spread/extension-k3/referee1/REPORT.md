# Referee report (referee 1) on `paper-k3/main.tex`: "The 3-spread of maximal planar graphs with minimum degree five"

Date: 2026-12-16. Files reviewed: `paper-k3/main.tex`, `paper-k3/refs.bib`, `extension-k3/data/*`,
`extension-k3/{checkwit3,verifybase3,findtube,allseq_k}.py`, `extension-k3/NOTES.md`, and, for the cited
results, `paper-k2/main.tex` (Sections 3 and 4).

A note on numbering. The theorem-like environments share one counter, so in the compiled paper the results are
numbered Theorem 1, Corollary 2 (`cor:59`), Conjecture 3 (`conj:mod8`), Conjecture 4 (`conj:res1`), Lemma 5
(`lem:lower`), Corollary 6 (`cor:eq`), Definition 7, Lemma 8 (`lem:insert`), Corollary 9 (`cor:family`),
Proposition 10 (`prop:witness`) and Proposition 11 (`prop:exhaust`). Below I cite them by number and label. (The
brief I was given called them "Lemma 2", "Corollary 3", "Corollary 4" and "Proposition 5"; I took these to mean
`lem:lower`, `cor:eq`, `cor:59` and `prop:exhaust`.)

## Verdict

**The mathematics is correct, and all of the data I could check reproduces. The paper is not ready as it stands:
one computer-assisted claim (n = 33) currently rests on only one of the two programs, although the abstract says
otherwise, and the text still contains a placeholder.** Fix the major issue below and the minor ones, and the paper
is in good shape. I found no error in any proof.

- Lemma 5 and Corollary 6 are correct, including s(n) ≡ n (mod 4) and the converse for {5,9}-triangulations.
- P8 is a valid band pattern. Its u, d and λ are as printed, and Corollary 9 is correct.
- Every witness and base file is a sphere triangulation with exactly the degree sequence and e of Table 1.
- Every base graph carries the printed P8 bands on its recorded rings, and G_t is correct for t ≤ 30.
- Table 2 agrees with an independent enumeration.
- The proof of Theorem 1 covers every n ≥ 12, n ≠ 13, exactly as stated, with U as defined.
- Every exhaustive search that I re-ran reproduced, node count for node count where both runs used the same program.

## Issues

### Major

1. **n = 33: one program only, contrary to the abstract.**
   - *Where:* main.tex l. 301 contains the bold placeholder "[n = 33 with the first program: running at the time of
     writing.]". The abstract (l. 36–37) and Section 6 (l. 338–339) say that the exceptional values come from
     "exhaustive searches with two separately written programs".
   - *Status:* for n = 33 (the sequences 5^27 6^1 9^5 and 5^28 9^4 10^1) only `vgen` has finished. `vgen` was run
     with and without its genus pruning, and I re-ran it with several start degrees (see below), always with no
     solution. The authors' two `tri_seq` runs in `/tmp/k1` started at 12:55:
     - `tri_seq 33 5:28 9:4 10:1` finished at 14:54 with 0 solutions and 13,681,421,192 nodes (`/tmp/k1/ex33b.err`;
       this is not yet in `data/`);
     - `tri_seq 33 5:27 6:1 9:5` was still running when I finished (about 15:10, 114 CPU minutes).

     So the sequence 5^27 6^1 9^5 is not yet covered by the first program.
   - *Fix:* either wait for the two `tri_seq 33 ...` runs to finish, put their output into `data/` (for example
     `data/exhaust_n33.txt`) and replace the placeholder with the node counts; or, if they do not finish, say plainly
     in the abstract, Section 4 and Section 6 that n = 33 rests on the second program alone, run with and without
     its non-local pruning rule and from several start vertices.
   - *Note:* the value MP(33,5,3) = T3(33)+1 feeds into Theorem 1(a) and the set X, so this matters for the main
     theorem.

### Minor

2. **Wrong lemma numbers in citations of the companion paper.**
   - In paper-k2 the theorem counter gives Theorem 1, Corollary 2, Lemma 3 (lower bound), Lemma 4
     (characterization (i)–(iii)), Definition 5, Lemma 6 (ring), Lemma 7 (insertion), Corollary 8, Propositions 9
     and 10.
   - l. 188: `\cite[Lemma~5]{K2paper}` for the insertion lemma should be **Lemma 7**. In paper-k2, number 5 is the
     band-pattern Definition.
   - l. 255–256: "conditions (i)–(iii) of `\cite[Lemma~2]{K2paper}`" should be **Lemma 4**.
   - *Suggested fix:* use these numbers, or cite by name ("the insertion lemma of [K2, Section 3]"), so that a later
     renumbering of K2 does not break them again.

3. **What DDS Theorems 1 and 3 say could not be verified, and the companion paper questions Theorem 3.** (l. 79–82)
   - *The claim:* the text says that DDS2011 Theorems 1 and 3 "exclude the cases p9 = 1 and p9 = 3". I could not
     check this: no network, and the paper is not in the repository.
   - *What the repository records:*
     - `../refs.bib` says Theorems 1 and 3 were read on ar5iv.
     - `extension-k1/NOTES.md` records Theorem 3 for (a,k) = (5,3) as "p_b = 3 exists iff b ≡ 2,5,8,4,6 (mod 10)".
       Read literally, that does exclude b = 9.
     - However, paper-k2 (l. 82–83) and `extension-k2/NOTES.md` (l. 64) state that "the congruence condition for
       a = 5 in the printed statement of their Theorem 3 appears to need correcting", and K2 deliberately does not
       rely on it.
   - *The problem:* citing Theorem 3 here without that caveat is inconsistent with the companion paper.
   - *Suggested fix:* write something like "Their Theorem 1 excludes p9 = 1; the printed statement of their
     Theorem 3 would also exclude p9 = 3, but (see [K2]) its congruence condition for a = 5 appears to need
     correcting, so we rely on our own searches." Also note, as K2 does, that their spheres need not be 3-connected,
     so their non-existence results do transfer to triangulations.
   - A human should read DDS Theorems 1 and 3 before submission.

4. **The Conjecture 3 check misses one degree sequence.**
   - *The claim:* l. 311–314 say that every sequence with all degrees ≡ 1 (mod 4) was checked for n ≤ 32, and that
     tri_seq confirmed "five of the six sequences for n = 32".
   - *What is missing:* for n = 32 there are **seven** such sequences (Σ(d−5)/4 = 5, and 5 has 7 partitions). The
     sequence **5^31 25^1** is missing from `data/mod4.txt`. The list also omits n = 12, which is harmless.
   - *What I checked:* 5^31 25^1 is not realizable. `vgen` and `vgen_ng` each finish in 196 nodes, and `tri_seq` in
     623 nodes.
   - *Fix:* add the sequence to `data/mod4.txt` and change "five of the six" to "six of the seven". The first program
     has not been run on 5^28 9^3 13^1.

5. **The Discussion overclaims.** l. 345–346: "the graphs of orders 41 and 49 show that the obstruction behind the
   exceptional orders 17, 25, 33 disappears for larger orders". The two graphs only show that it does not persist to
   n = 41 and n = 49; the next sentence concedes as much. Suggested wording: "...show that the obstruction does not
   persist to orders 41 and 49".

6. **"Both with and without" pruning is ambiguous.** l. 306–309: "We ran it on every sequence that the first
   program reported unrealizable for n ≤ 28, and on the sequences for n = 32, 33, both with and without its only
   non-local pruning rule".
   - `data/vgen_k3.txt` shows the runs without the genus test (-DNOGENUS) only for n = 32, 33.
   - Either restrict the phrase to n = 32, 33, or add the n ≤ 28 runs without the genus test. I did those runs:
     all agree; see `referee1/rerun_small.txt`.

7. **The witness provenance is described imprecisely.** l. 248–250.
   - The witnesses of order ≤ 28 were produced by `tri_init`, the variant of the first program described in K2, not
     by `tri_seq` itself; see their `found_by` fields.
   - Several witnesses (n = 32, 33, 40, 41) were found by `anneal.py` in a fixed-N6 mode, not with the "energy that
     penalizes the cost beyond s(n)".
   - None of this matters for the proofs, which are checked directly. Make the sentence accurate or say
     "for example".

8. **Definitions in Section 3 are incomplete.**
   - Definition 7 uses m without "Let m ≥ 3". K2 needs m ≥ 3 in Lemma 6, because the two ends of the path must be
     distinct.
   - The definition of G_t (l. 183–186) omits that the new rings R3, …, R_{2+t} are pairwise disjoint and disjoint
     from V(G).
   - Add both; they are one phrase each and are used in K2's proof.

9. **The proof of Corollary 9 is slightly terse.** l. 203–206. The statement claims minimum degree 5, and the
   proof does not say why. Add "so the minimum degree stays 5", since only degrees 5 and 9 are added. Also add that
   G_t is maximal planar by Lemma 8.

10. **Small inconsistency in exponent notation.** l. 102–103: `5^{33}6^19^7` and `5^{39}6^19^9` compile correctly
    but differ from the style elsewhere. Use `5^{33}6^{1}9^{7}` and `5^{39}6^{1}9^{9}`.

11. **Placeholders and statements that will go stale.**
    - `[Author name]` (l. 20).
    - The repository URL (l. 212), which I could not check.
    - Section 6 (l. 339–341) says that the results "have not been reviewed by an independent checker". Update this
      once referee reports exist.

12. **The verifybase3 description is slightly inexact.** l. 257–258 says that `verifybase3.py` checks the bands "of
    P8 exactly as printed above". In fact it reads the pattern from each JSON file. I checked separately that the
    `pattern` field of every base file equals the printed P8 as a set of 16 triples, so the claim is true. Say
    "the pattern recorded in the file, which equals P8".

13. **Unverifiable literature claims** (not errors).
    - CSZ2026planar Theorem 12(i) and CLZ2019 Problem 2: supported by the notes in `02-literature.md` and
      `../refs.bib`, which record reading those papers. I did not check the papers myself.
    - Izm2015 ("Izmestiev's proofs of Fisk's theorem and its relatives"): no note anywhere in the repository. Have
      it checked or soften it.
    - BM2005 / OEIS A081621 (nonexistence for n = 13 and n < 12): standard, and consistent with my run on 5^12 6^1
      (0 solutions with all three programs).
    - The monodromy heuristic in the Discussion is labelled as such, which is fine.

No LaTeX compiler is installed, so I could not compile the paper. Reading the source:
- all cited keys exist in `refs.bib`;
- `\path` is provided by `url`;
- the table has a consistent 9-column format;
- the unused bib entries are harmless with BibTeX.

## What I verified and how

All my scripts and outputs are in this folder. I wrote all code from scratch and did not read or reuse the code of
checkwit3.py, verifybase3.py, findtube.py or allseq_k.py. I only looked at their docstrings and at `charcheck`, to
check what Section 4 says about them.

1. **Lemma 5 and Corollary 6 (by hand).**
   - Identity: 4W − 3n − 12 = Σ_{d≤8}(4−3−(6−d))n_d + Σ_{d≥9}(−3−(6−d))n_d, which gives c(d) as defined. The
     identity was also asserted for every degree sequence with 12 ≤ n ≤ 33 in `enumseq.py`.
   - s(n) = 4⌈(3n+12)/4⌉ − 3n − 12 equals 0, 1, 2, 3 for n ≡ 0, 1, 2, 3 (mod 4), because 3n+12 ≡ 3n (mod 4).
   - n ≡ 0 (mod 4): s = 0 forces c ≡ 0, so all degrees are 5 or 9.
   - n ≡ 1 (mod 4): Σc ≤ 1, and Σc = 0 would force n ≡ 0 (mod 4); so there is exactly one vertex of degree 6 or 10.
   - Converse: in a {5,9}-triangulation, 5 and 9 never share a window of 4, and n5 = 12+3n9 = (3n+12)/4 > n9.
   - Theorem 1(c) follows. The reformulation of Conjecture 3 is also right: 5n − 4A = 12 with A = Σ(d−1)/4, and
     then n ≡ 4 (mod 8) iff A is even.

2. **P8** (`refcheck.py`, pattern typed in by hand from l. 171–172).
   - The 16 triples are all of the two admissible forms, and each ring pair lies in exactly one triple.
   - Every link of a_i and of b_i is a path with the right ends.
   - u = (1,1,1,2,2,6,2,1), d = (6,2,2,1,1,1,1,2), λ = (9,5,5,5,5,9,5,5), as printed.
   - Corollary 9: T3(n0+8t) = T3(n0) + 6t, since 3·8t/4 = 6t is an integer, and every window gains at most 6t.

3. **Witness and base files** (`refcheck.py`, output in `refcheck_out.txt`).
   - *Triangulation checks, all 48 files* (37 witness, 11 base). All pass:
     - faces are 3-sets with no repeats;
     - every edge lies in exactly two faces;
     - every vertex link is a single cycle, walked explicitly;
     - the graph is connected;
     - V − E + F = 2.
   - *Recomputed quantities:* degrees, minimum degree (5 everywhere), sp3, T3 and e.
   - *Comparison with the paper:* compared with Table 1 as parsed from main.tex (all 43 rows) and with each file's
     `seq` and `excess`. Everything agrees, including the extra base graph of order 49 (5^37 6^3 7^1 9^8, e = 1)
     named in the caption.
   - *Base graphs:*
     - the rings are 24 distinct vertices;
     - P8(R0,R1) ∪ P8(R1,R2) are faces;
     - the file's pattern equals the printed P8;
     - no cap face meets R1;
     - no cap face meets both R0 and R2, which confirms the remark at l. 193–195.
   - *G_t:* built directly from the definition (cut along R2, map R2 to R_{2+t}, insert t bands) for **t ≤ 30**,
     beyond the t ≤ 10 required. Each G_t is a sphere triangulation with degree multiset base ⊎ t·λ, minimum degree 5
     and sp3 = T3 + e.
   - *Negative tests:* a deleted face, a corrupted face, a disconnected union and rotated rings were all caught.
   - Also confirmed for every n ≤ 33 with n ∉ X and n ≠ 13: the Table 1 witness has e = 0.

4. **Table 2** (`enumseq.py`, output in `enumseq_out.txt`).
   - *Method:* independent enumeration of all partitions of n − 12 into parts d − 5 (degrees in [5, n−1], sum
     6n − 12), keeping those with max window-of-4 count ≤ T3(n), for 12 ≤ n ≤ 33.
   - *Table 2:* for n ∈ X the lists equal Table 2 exactly; T3 values and all sequences match, and no row is
     missing or extra.
   - *Coverage of the authors' runs:*
     - for n ≤ 28 the lists equal those run in `data/small_k3.txt`, so the first program was run on every needed
       sequence;
     - for n = 32, 33 they are contained in `data/vgen_k3.txt`.
   - *All-degrees-≡-1-(mod 4) sequences:* the same enumeration produced these, which gave issue 4.

5. **Proposition 11 spot checks.** I made my own builds in `/tmp/ref1k3`: `vgen` (gcc -O2), `vgen_ng` (-DNOGENUS),
   `tri_seq` (-O2). vgen's MAXN is 40, so n = 33 is within range.
   - *n ≤ 28* (`rerun_small.txt`): all three programs on every sequence with sp3 ≤ T3. All 64 runs agree with each
     other and with the counts in `data/small_k3.txt`.
     - All Table 2 sequences with n ≤ 26 give 0 solutions in all three programs, with and without the genus test.
     - The realizable counts (1, 3, 9, 54, 6, 207, 36, 80, 63, 81, 27) agree.
     - **5^24 9^4: 39 labelled solutions** in vgen, vgen_ng and tri_seq (tri_seq: 73,643,916 nodes), as claimed.
   - *n = 32 and n = 33* (`rerun_n32_n33.txt`, and `rerun_heavy.txt` for the extra runs). Node counts are identical to
     `data/vgen_k3.txt`.

     | sequence | program | result |
     |---|---|---|
     | 5^27 9^5 | vgen | 0 solutions, 1,928,307 nodes |
     | 5^27 9^5 | vgen_ng | 0 solutions, 2,817,497 nodes |
     | 5^27 9^5 | vgen -s 5 | 0 solutions, 1,833,683 nodes |
     | 5^27 6^1 9^5 | vgen | 0 solutions, 41,665,465 nodes |
     | 5^27 6^1 9^5 | vgen_ng | 0 solutions, 65,579,811 nodes |
     | 5^28 9^4 10^1 | vgen | 0 solutions, 4,177,034 nodes |
     | 5^28 9^4 10^1 | vgen_ng | 0 solutions, 6,015,743 nodes |

     Extra runs not in the paper, all with 0 solutions: vgen_ng with start degree 5 and 6 on 5^27 6^1 9^5, and with
     start degree 5 and 10 on 5^28 9^4 10^1.
   - *Conjecture 3 data* (`rerun_mod4.txt`): every line of `data/mod4.txt` reproduced exactly, node counts
     included. tri_seq also agrees for all n ≤ 28. The missing sequence 5^31 25^1 is not realizable.
   - *tri_seq on 5^27 9^5 (n = 32):* my own build, timeout 1 h, about 44 min. Result: **0 solutions, 5,292,506,955
     nodes**, exactly as in `data/exhaust_n32.txt` (`rerun_heavy.txt`). So p9 = 5 is excluded by both programs.

6. **Theorem 1 and Corollary 2.**
   - *Small orders:* the witnesses cover 12 ≤ n ≤ 46, n ≠ 13, 40, with e = [n ∈ X], plus n = 49, 50 with e = 0 and
     n = 40 with e = 1.
   - *Larger orders:* the bases 47, 48, 49(e=1), 51, 52, 53, 54, 58 cover the residues 7, 0, 1, 3, 4, 5, 6, 2
     (mod 8). By residue class:
     - n ≡ 2: only n = 50 lies between 46 and 58, and it is a witness;
     - n ≡ 1: 41 and 49 are witnesses with e = 0, and n ≥ 57 has only T3+1;
     - n ≡ 0: 40 and n ≥ 48 have only T3+1.
   - *Conclusion:* the orders with only the bound T3+1 are exactly U = {n ≥ 40, n ≡ 0 (mod 8)} ∪ {n ≥ 57,
     n ≡ 1 (mod 8)}, and X ∩ U = ∅. Parts (a)–(c) follow, and so does the abstract.
   - *Corollary 2:* p9 = 0, 2, 4, 6, 8 come from witnesses 12, 20, 28, 36, 44 (all pure {5,9}, verified), and
     p9 = 10 + 2t from base 52 (5^42 9^10) by Lemma 8. Non-existence for p9 = 1, 3, 5 is Proposition 11 at
     n = 16, 24, 32.

7. **Text.** The checks of the abstract, introduction and discussion against the results are reflected in
   issues 1, 3, 4, 5 and 13. I found nothing else overclaimed. In particular, the statement on the {5,9} case in
   the abstract and Theorem 1(c) is correct.
