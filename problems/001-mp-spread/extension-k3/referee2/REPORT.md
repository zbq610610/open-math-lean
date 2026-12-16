# Referee report, round 2, on `paper-k3/main.tex` ("The 3-spread of maximal planar graphs with minimum degree five")

Date: 2026-12-16. I reviewed:
- `paper-k3/main.tex` and `paper-k3/refs.bib`;
- `extension-k3/data/*`, `checkwit3.py`, `verifybase3.py`, `NOTES.md`;
- the round-1 report and outputs in `extension-k3/referee1/`;
- for the cited results, `paper-k2/main.tex` (Lemmas 4, 6, 7 and Section 4).

All my scripts and outputs are in this folder (`referee2/`). I wrote the checker code from scratch and did not reuse
`checkwit3.py`, `verifybase3.py`, `findtube.py` or `referee1/refcheck.py`. I only ran `checkwit3.py`, as a black
box, to confirm the claim in the paper that it passes. Builds and long runs were done in `/tmp/ref2k3`.

Numbering: in the compiled paper, theorem-like environments share one counter. That gives Theorem 1, Corollary 2
(`cor:59`), Conjecture 3, Lemma 4 (`lem:lower`), Corollary 5 (`cor:eq`), Definition 6, Lemma 7 (`lem:insert`),
Corollary 8 (`cor:family`), Proposition 9 (`prop:witness`) and Proposition 10 (`prop:exhaust`). Line numbers below
refer to `main.tex` as of 15:14.

## Verdict

**Minor revision.**
- The mathematics is correct. The theorem, as now stated with the new U, is fully covered by the data, and every
  graph in the data is what the paper says it is.
- The new central fact reproduces exactly, node count included: `vgen_ng 40 5:33 9:7` gives 21 labelled
  solutions. The planarity-pruned build gives the same 21. All 21 are one and the same triangulation up to
  isomorphism, which is the witness of order 40.
- The n = 33 caveat is now stated honestly and consistently.
- However, the revision introduced or kept several false or inaccurate sentences in the text:
  - the icosahedron is forgotten in the mod-4 "pattern" (issue 1);
  - the Discussion claims that 40, 41 and 49 are the only known graphs with an odd number of vertices of degree 9
    (issue 2);
  - the description of which `vgen` build ran which sequences is now the reverse of what `data/vgen_k3.txt` shows
    (issue 3);
  - the introduction still speaks of a congruence obstruction "we cannot prove in general", although the paper now
    disproves it (issue 4).

  None of these affects a proof, but all should be fixed before the paper goes out.

## Issues

### Major

None.

### Minor (factual errors in the text; please fix)

1. **The icosahedron is forgotten in the mod-4 pattern.**
   - *Where:* l. 91–93, "every triangulation whose degrees are all congruent to 1 modulo 4 has order 20 or 28,
     never 16, 24 or 32".
   - *The problem:* the icosahedron (5^12, order 12) is such a triangulation. The statement as written is false.
   - *Related omission:* the mod-4 paragraph (l. 312–317) and `data/mod4.txt` also leave out n = 12.
   - *Fix:* write "has order 12, 20 or 28", and add n = 12 (5^12, realizable) to the paragraph or to `mod4.txt`.
     My enumeration in `cover2_out.txt` gives 1, 1, 2, 3, 5, 7 sequences for n = 12, 16, …, 32.

2. **The Discussion's "three graphs with an odd number of vertices of degree 9 that we know" is false.**
   - *Where:* l. 351–354.
   - *The counterexamples:* the paper's own data contains other graphs with odd n9. My checker
     (`check2_out.txt`) gives these clusters of degree-9 vertices:

     | graph | degree sequence | clusters of degree-9 vertices |
     |---|---|---|
     | witness n = 27 | 5^21 6^3 9^3 | one cluster of 3 |
     | witness n = 34 | 9^5 | one cluster of 5 |
     | witness n = 35 | 9^5 | one cluster of 5 |
     | witness n = 39 | 9^5 | one cluster of 5 |
     | base n = 59 | 5^45 6^3 9^11 | one cluster of 11 |
     | the G_t of base n = 59 | p9 = 11 + 2t | |

   - *A further point:* the witnesses 27, 34, 35 and 39 also show that odd clusters of size 3 and 5 do occur. They
     only occur together with vertices of degree 6. This should be said if the "minimum cluster size" heuristic is
     kept.
   - *Fix:* restrict the sentence. For example: "in the three graphs we know that attain T3(n) with n ≡ 0 or 1
     (mod 8) and an odd number of vertices of degree 9 (orders 40, 41, 49), seven of them form one cluster (in
     order 49 the other two form a second cluster); in graphs with additional vertices of degree 6, odd clusters of
     size 3 and 5 occur."
   - *Also in the Discussion (l. 349–351):* "in each block the reason is the same: there are no
     {5,9}-triangulations with p9 = 1,3,5". This is a heuristic and should say so. For n ≡ 1 (mod 8) a graph with
     sp3 = T3 may also have a vertex of degree 10 and an *even* p9. The excluded sequences 5^16 10^1,
     5^22 9^2 10^1 and 5^28 9^4 10^1 are of this kind, and they are not about {5,9}-triangulations with odd p9.

3. **The description of the `vgen` runs is the reverse of the data.**
   - *Where:* l. 306–310: "for all of these it was run without its only non-local pruning rule …, and for
     n = 32, 33 also with it".
   - *What the data shows:* `data/vgen_k3.txt` lists the opposite.
     - All its runs on the n ≤ 27 sequences and on n = 32, 33 used the default build `vgen.c (gcc -O2)`, which has
       the planarity test.
     - Only n = 32, 33 (and n = 40) were also run with `-DNOGENUS`.
     - The `-DNOGENUS` runs for all n ≤ 28 exist, but they were done by the round-1 referee
       (`referee1/rerun_small.txt`), and all agree.
   - *Fix:* "for all of these it was run with its planarity test, and for n = 32, 33 also without it (the round-1
     check repeated the n ≤ 28 runs without it, `referee1/rerun_small.txt`)". This was round-1 issue 6. The new
     wording overcorrected it.

4. **The introduction still announces an obstruction that the paper now disproves.**
   - *Where:* l. 54–55: "a congruence obstruction that we can verify for small orders but cannot prove in general".
   - *The problem:* the paper now shows (n = 40) that the obstruction does *not* hold in general. As written, the
     sentence suggests it might.
   - *Suggested wording:* "…where a new phenomenon appears: {5,9}-triangulations with p9 = 1, 3, 5 vertices of
     degree 9 do not exist, which makes the orders 16–19, 24–26 and 32–33 exceptional; for p9 = 7 they exist again,
     and whether every larger odd p9 occurs is open."

5. **The abstract's condition for n ≡ 0 (mod 8) is missing "of order n".**
   - *Where:* l. 31–33: "the lower bound is attained exactly when there is a triangulation of the sphere whose
     vertices all have degree 5 or 9 with an odd number of vertices of degree 9".
   - *The problem:* without "of order n", the sentence reads as a condition that does not depend on n. Read that
     way, the condition is already met (p9 = 7), so it would wrongly imply MP = T3 for all n ≡ 0 (mod 8).
   - *Fix:* "…exactly when there is a triangulation of order n whose vertices all have degree 5 or 9 (it then has an
     odd number (n−12)/4 of vertices of degree 9)."

### Minor (precision, attribution, consistency)

6. **"It would suffice" and "Equivalently" need qualifiers.**
   - *Discussion, l. 354–356:* a base graph containing a P8-tube settles a residue class only from its own order on.
     Say "a base graph of order at most 48 (for n ≡ 0) and at most 57 (for n ≡ 1) with sp3 = T3(n0) that contains
     a P8-tube (or such a base graph of larger order together with witnesses for the orders of U below it)".
   - *Conjecture 3, l. 101:* the equivalence holds given Theorem 1 and Corollary 2 (p9 = 6, 7, 8 are known). Add
     "Equivalently (by Theorem 1 and Corollary 2)". I checked that the equivalence is correct:
     n ≡ 0 (mod 8), n ≥ 48 corresponds exactly to odd p9 ≥ 9.

7. **Attribution and reproducibility in the mod-4 paragraph.**
   - *Where:* l. 312–317 and `data/mod4.txt`.
   - *Attribution:* both programs' runs on 5^31 25^1 were done by the round-1 referee. That includes the sixth of
     the "six of the seven" first-program confirmations. `mod4.txt` says so, but the paper says "we". Attribute it.
   - *Missing script:* the authors' first-program results for n = 32 are said to come from `mod4enum.py`, which
     is not in the repository, and those lines carry no node counts. Add the script, or the raw `tri_seq` output.
   - *Cosmetic:* in `mod4.txt` the referee line sits above the table header.

8. **Section 6 is now partly stale.**
   - *Where:* l. 342–345: "A separate AI instance rechecked … every face list".
   - *The problem:* the round-1 check predates the new `data/witness3_n40.json`. That file is dated 15:02; round 1's
     `refcheck_out.txt` is dated 14:17. The old order-40 graph of round 1 is now `data/witness3x_n40.json`.
   - *Fix:* update the sentence to mention this round.
   - *Unused file:* `witness3x_n40.json` (5^30 6^4 9^6, e = 1; valid) is no longer used or mentioned. Either
     mention it in the caption or note it in `NOTES.md` as superseded.

9. **The `verifybase3.py` wording is unchanged (round-1 issue 12).**
   - *Where:* l. 257–258: the script "checks that the recorded rings carry the bands of P8 exactly as printed above".
   - *What the script does:* it reads `pattern` and `lambda` from each file.
   - *What I checked* (`basecheck2_out.txt`): in all 11 base files, the file's pattern equals the printed P8 as a set
     of 16 triples, and the `lambda` field equals λ computed from P8. So the claim is true in effect.
   - *Fix:* reword to "the pattern recorded in each file, which equals P8".

10. **The n = 33 caveat: consistent, but still open.**
    - *Consistency:* the caveat is stated consistently in the abstract (l. 35–36), Section 4 (l. 302–304) and
      Section 6 (l. 342). The introduction and the Conjecture do not touch it, which is fine.
    - *Still running:* the first-program run `tri_seq 33 5:27 6:1 9:5` was still running when I finished
      (≈157 CPU minutes at about 15:57, timeout 40000 s).
      - If it finishes, put its output in `data/exhaust_n33.txt` and update all three places.
      - If it does not, Section 4 can strengthen the remaining case by mentioning that `vgen_ng` also found no
        solution from start degrees 5 and 6 (`referee1/rerun_heavy.txt`).
    - *Abstract wording:* "all but one of them repeated with a second, separately written program" is slightly
      off. The exceptional search was done *only* by the second program. Suggest "all but one of them done with
      two separately written programs".

11. **Suggested addition: the order-40 triangulation is unique.**
    - *What I found:* the complete runs show more than the paper says.
      - All 21 labelled solutions of 5^33 9^7 have the same canonical code, including reflections.
      - That code equals the code of `data/witness3_n40.json` (`canon2_out.txt`).
      - So, by the second program, the {5,9}-triangulation with p9 = 7 is **unique up to isomorphism**.
      - Its automorphism group has order 6: 3 rotations and 3 reflections.
      - Consistency check: 7·9·2/6 = 21 labelled solutions.
    - *What to add:* this is worth stating (as "by the second program"), together with the node counts:
      - 931,167,706 nodes without pruning;
      - 310,219,188 nodes with planarity pruning, the latter not in the data yet.
    - *A consequence:* "In each of these three graphs …" (l. 97) is then true of every {5,9}-triangulation of
      order 40, not just of the one found.

12. **Small LaTeX and style points.**
    - `[Author name]` remains at l. 20 and in `refs.bib` (K1paper, K2paper).
    - "By a triangulation we always mean a maximal planar graph" (l. 75) comes after Theorem 1(c) already uses the
      word. Move it before the theorem.
    - The roadmap (l. 105–108) omits Sections 6 and 7.
    - `sec:verification` and `sec:discussion` are unreferenced, which is harmless.
    - The abstract writes `[\,n\in X\,]` but the theorem writes `[n\in X]`. Harmless.
    - Reading the source (no compiler is installed):
      - all cite keys exist;
      - every `\ref` has a label;
      - Table 1 has 9 cells in every row, including the two short rows 26/27;
      - `\path` comes from `url`;
      - nothing should fail to compile.

### Literature claims I could not verify (no network)

- CSZ2026 Theorem 12(i).
- CLZ2019 Problem 2.
- DDS2011 Theorem 1. Only p_b = 1 is now used, and the Theorem 3 caveat now matches paper-k2, as round 1 asked.

A human should check these before submission.

## Status of the round-1 issues

| # | round-1 issue | status |
|---|---|---|
| 1 | n = 33 rests on one program | **Addressed honestly.** Stated in the abstract, Section 4 and Section 6. The run is still going; see issue 10. |
| 2 | lemma numbers in K2 citations | **Fixed.** Lemma 7 (insertion) and Lemma 4 ((i)–(iii)) agree with the numbering of `paper-k2/main.tex`. |
| 3 | DDS Theorem 3 caveat | **Fixed.** Only Theorem 1 is used, with the same caveat as K2. |
| 4 | "five of six" for the mod-4 check | **Fixed** (six of seven, 5^31 25^1 added). Attribution: see issue 7. |
| 5 | Discussion overclaim | **The old sentence is gone, but a new false sentence came in** (issue 2). |
| 6 | "with and without pruning" ambiguous | **Not fixed: now reversed** (issue 3). |
| 7 | witness provenance | **Fixed.** It agrees with the `found_by` fields: tri_init for n ≤ 28, vgen_ng for 40, anneal.py (slack or N6 mode) for the rest. |
| 8 | Definition 6: m ≥ 3, new rings | **Fixed.** |
| 9 | proof of Corollary 8 | **Fixed** (maximal planar by Lemma 7, minimum degree stays 5). |
| 10 | exponent notation | **Fixed.** |
| 11 | placeholders, Section 6 | Section 6 updated, but now stale again (issue 8). `[Author name]` remains. |
| 12 | `verifybase3` wording | **Not changed** (issue 9). The claim is true in effect. |
| 13 | Izm2015 | No longer cited. The entry is still in `refs.bib`, which is harmless with BibTeX. |

## What I verified and how

1. **A fresh checker, `check2.py`** (output in `check2_out.txt`).
   - *Files:* all 37 witness files (including `witness3x_n40.json`) and all 11 base files.
   - *Sphere checks*, all passed:
     - faces are 3-sets with no repeats and labels 0..n−1;
     - every edge lies in exactly two faces;
     - every vertex link is one cycle, walked explicitly, of length deg v;
     - the graph is connected;
     - V − E + F = 2.
   - *Recomputed quantities:* degree multiset, minimum degree, sp3, T3 and e. Every file agrees with its `seq` and
     `excess` and with Table 1 (all 43 rows), including the caption's base 49 (5^37 6^3 7^1 9^8, e = 1).
   - *New witnesses:*
     - `witness3_n40.json`: 5^33 9^7, sp3 = 33 = T3(40), e = 0;
     - `witness3_n49.json`: 5^39 6^1 9^9, sp3 = 40 = T3(49), e = 0;
     - `witness3_n41.json`: 5^33 6^1 9^7, e = 0.
   - *Black-box run:* `checkwit3.py` also reports "ok" on these three files.

2. **Clusters of degree-9 vertices** (components of the induced subgraph).

   | graph | cluster sizes | note |
   |---|---|---|
   | order 40 | [7] | 12 induced edges |
   | order 41 | [7] | |
   | order 49 | [7, 2] | |

   So "seven vertices of degree 9 form one connected cluster" (l. 97, l. 352–353) is **true** for all three graphs.
   Other graphs with odd n9 are listed under issue 2.

3. **P8-tube search.**
   - *Method:* `check2.py` searches exhaustively for rings R0, R1, R2 (24 distinct vertices) with
     P8(R0,R1) ∪ P8(R1,R2) ⊆ F(G). It seeds with every ordered edge as (b0, b1) and propagates along the 32 band
     triangles, using the at most two faces on each edge.
   - *Positive control:* it finds the recorded tube in every base file (2 placements each).
   - *Result:* it finds **no** P8-tube in the witnesses of orders 40, 41 and 49, nor in any other witness file. So
     "None of the three graphs above contains a P8-tube" is **true**.
   - *On orientation:* the definition uses unordered faces, so it is invariant under reflection, and searching over
     the printed P8 alone is complete.

4. **`vgen_ng 40 5:33 9:7`, rerun** (own build of the unchanged `vgen.c`, `gcc -O2 -DNOGENUS`; see
   `vgen40_out.txt`).
   - *Without pruning:* **21 labelled solutions, 931,167,706 nodes**, identical to `data/vgen_k3.txt`; 6 min 36 s.
   - *With the planarity pruning* (`gcc -O2`): **21 labelled solutions, 310,219,188 nodes**; 18 min 41 s.
   - *Canonical codes* (`-c`, isomorphism including reflection): all 42 codes from both runs are identical.
     `canon2.py`, my own implementation of the same code, gives that code for `witness3_n40.json`.
   - *Automorphisms:* the witness has 6 automorphisms (3 orientation-reversing), and 126/6 = 21 is consistent.

5. **Base graphs and families** (`basecheck2.py`, output in `basecheck2_out.txt`).
   - *P8 itself:* recomputed u = (1,1,1,2,2,6,2,1), d = (6,2,2,1,1,1,1,2), λ = (9,5,5,5,5,9,5,5), as printed.
   - *For each of the 11 base files:*
     - the file pattern equals P8;
     - the `lambda` field equals λ;
     - the bands on the recorded rings are faces;
     - no cap face meets R1;
     - **no cap face meets both R0 and R2**, which confirms the remark at l. 190–192.
   - *Families:* G_t built from the definition for t ≤ 12. Each is a sphere triangulation of order n0 + 8t, with
     degree multiset base ⊎ t·λ, minimum degree 5 and sp3 = T3 + e (e = 1 for the bases 48 and 49, e = 0 for the
     others).

6. **Theorem 1 with the new U** (`cover2.py`).
   - *Method:* for every 12 ≤ n ≤ 2000 with n ≠ 13, take the minimum e over the Table 1 witnesses (n ≤ 46 and
     n = 49, 50) and the base families 47, 48(e=1), 49(e=1), 51, 52, 53, 54 and 58 with n ≡ n0 (mod 8), n ≥ n0.
   - *Result:* e = 1 exactly for n ∈ X ∪ U, and e = 0 otherwise. No order is uncovered, and X ∩ U = ∅.
   - *The case list in the proof* (l. 322–331) is consistent with Table 1:
     - n ≡ 2: base 58, and n = 50 from Table 1;
     - n ≡ 1: base 49 with e = 1 for n ≥ 57; 41 and 49 from Table 1;
     - n ≡ 0: base 48 with e = 1; 40 from Table 1.
   - *Parts (a), (b) and (c)* follow from Lemma 4 (`lem:lower`), Corollary 5 (`cor:eq`) and Proposition 10. I
     re-derived Lemma 4 and Corollary 5 by hand.
   - *Corollary 2:* p9 = 0, 2, 4, 6, 7, 8 come from the pure-{5,9} witnesses 12, 20, 28, 36, 40, 44, and
     p9 = 10 + 2t from base 52. Correct.

7. **Table 2 and the mod-4 lists** (`cover2.py`, own enumeration of degree sequences).
   - Table 2 is exact for every n ∈ X: 1, 2, 4, 7, 1, 2, 5, 1, 2 sequences.
   - The all-degrees-≡-1 (mod 4) lists for n ≤ 32 agree with `data/mod4.txt`, apart from the missing n = 12
     (issue 1).
   - The text's description of which program ran what was checked against `data/mod4.txt`, `data/vgen_k3.txt`,
     `data/exhaust_n32.txt`, `data/exhaust_n33.txt`, `data/small_k3.txt` and the round-1 outputs. That check gave
     issues 3 and 7.
   - The node counts quoted in Section 4 (5.3·10^9 and 1.4·10^10) match the data files.

8. **K2 cross-references.** I checked these in `paper-k2/main.tex`:
   - Lemma 4 is the characterization (i)–(iii);
   - Lemma 7 is the insertion lemma, proved for general m ≥ 3 and general P;
   - Section 4 states that `vgen` reproduced the counts for n = 12, …, 24.

   The citations in K3 are accurate.
