# Referee report 4: paper-k1/main.tex ("The 1-spread of maximal planar graphs with minimum degree five")

## Verdict
I found no mathematical error in the main theorem or in Corollary 57. Every computational claim I could re-run held up. The problems are: two unsupported or inaccurate statements about how things were checked, citations that need tightening, a few small gaps in the proofs, and presentation.

## What I checked (scratch code in /tmp/referee4)
- **Band patterns.** `pat.py` checks the definition for P4, P8 and P8' (2m triples, allowed forms, each ring pair in exactly one triple, each a-b pair in 0 or 2 triples, every link a path with the right ends).
  - All three patterns pass.
  - λ = (5,5,7,7), (5,5,5,7,7,7,7,5) and (5,5,7,7,5,5,7,7), as in the table.
- **Tubes in the witness graphs.** A backtracking search finds P(R0,R1) ∪ P(R1,R2) ⊆ F(G) with R0 = 0..m-1, R1 = m..2m-1, R2 = 2m..3m-1 under the identity labelling of the table.
  - It finds exactly one such tube in each of base_n31, base_n32, base_n33 (P4), n38 (P8, both the .txt and the .json) and n42 (P8', both files).
  - The R1 degrees equal λ.
  - No cap face meets R1. No cap face meets both R0 and R2.
- **Insertion.** `ins.py` implements F_t exactly as the paper defines it, for t = 0..8 on all five bases.
  - Every G_t is a sphere triangulation of order n0 + mt with minimum degree 5 and sp1 = T(n).
- **Witness table.** `chk.py`, my own checker of (i)–(iii), confirms all 23 data-backed rows: the degree sequence, sp1 and T(n) match line by line.
  - I also ran the repo's C checker (code/independent/verify.c) on oriented copies. All files pass.
- **n = 15 and 17.** I recompiled referee3/gen5.c in /tmp.
  - n = 15: 13 labelled solutions, all 5^12 6^3.
  - n = 17: 189 labelled solutions, 99 of type 5^12 6^5 and 90 of type 5^13 6^3 7^1.
  - This agrees with Proposition 9(2).
- **Arithmetic.**
  - For n in [35, 400] minus {38, 42}, the decomposition in the main proof always has t ≥ 1, and T(n0) + mt/2 = T(n).
  - 2p + 12 ∈ E if and only if p ∈ {1, 3, 5, 7}.

## Issues (severity; line numbers in main.tex)

1. **error (unsupported claim), l.249–251.** "two separately written programs (one in Python, one in C), which verify … and that the listed triangles form the stated tube." The C checker (code/independent/verify.c, driven by extension-k1/independent_check.py) only checks that the input is an oriented sphere triangulation and reports the degree histogram. It does not check the tube.
   - Also, independent_check.py still uses the old target T(n) + [n ≡ 2 mod 4], so it would flag the 30/34/38/42 {5,7} examples.
   - Fix: say that the tube was checked by the Python programs (repo and referee), and that the C program checks only (i)–(iii) and the degrees. Or add a tube check to the C program.

2. **error (wording conflates two programs), l.277–278.** The referee program that "prescribes no degree sequence" (gen5.c) was run only for n ≤ 20. The non-existence for n = 14, 18, 22, 26 came from gen57.c, a variant restricted to degrees {5,7}.
   - Fix: "…reproduced all counts for n ≤ 20; a variant restricted to degrees 5 and 7 found no {5,7}-triangulation of order 14, 18, 22, 26."

3. **gap (overclaim), abstract l.38–39.** "whose counts agree with the known numbers of triangulations with minimum degree 5." This agreement exists only for n ≤ 20, where the search is run over all degree sequences.
   - The decisive searches (n = 22, 26, degrees {5,7} only) cannot be compared with A081621.
   - Fix: "…come from exhaustive computer searches, validated against the known counts for n ≤ 20 and repeated with an independently written program."
   - Strong suggestion: plantri (Brinkmann–McKay) with option -m5 lists all minimum-degree-5 triangulations up to n = 26 (A081621(26) is only about 9·10^4) in seconds. That would give a check of Proposition 9 by programs from outside the project, and cite plantri. A081621 at n = 21..26 would then also be matched.

4. **gap (citation), l.56–57.** "[Example 14] … gives MP(24,5,1) ≥ 18." The repository's own literature notes disagree with each other.
   - 02-literature.md and 05-review.md (read from the PDF) and the companion paper (paper/main.tex l.77–78) cite Example 14 for MP(24,5,0) = 12.
   - extension-k1/NOTES.md says Example 14 states MP(24,5,1) ≥ 18.
   - Fix: re-read Example 14 of arXiv:2610.11395 (state the version). If it covers only k = 0, drop the sentence or rephrase it as a consequence of their Theorem 12(i). Also cite "Theorem 12(i)" rather than "Theorem 12" (their 12(ii) is the k = 0 bound).

5. **gap (citation accuracy), l.76.** "The cases p=1 and p=3 were known [DDS2011, KFK2018]." KFK covers only p = 1. p = 3 rests on DDS Theorem 3 alone, and the repo notes say only the ar5iv version was read.
   - KFK2018 has a corrigendum (Australas. J. Combin. 72 (2018) 163, recorded in ../refs.bib but not cited). There is also Khorsandi–Musawi, arXiv:1911.03087, "Absence of 1-nearly Platonic graphs", which suggests the KFK result may be partial.
   - Fix: "p = 1 [DDS, Thm 1; see also KFK and its corrigendum, KM2019]; p = 3 [DDS, Thm 3]". Check the theorem numbers against the published book chapter if that is the version cited.

6. **gap (novelty claim), l.77.** "We have not found the complete answer in the literature" is fine as phrased. Before submission, check:
   - whether DDS 2011, or the Deza–Dutour Sikirić enumerations, tabulate ({5,7},3)-spheres for small p7 (which would already settle p7 = 5, 7);
   - whether DGMS states anything explicit about the pure {5,7} case.
   - Also cite the published DGMS (I believe Discrete Comput. Geom. 44 (2010) 931–945; please verify).

7. **gap (missing reference), l.57 and l.109.** "In a companion manuscript …" and "(see the companion paper for details)" point to an uncited, unavailable work. The face-set characterization (i)–(iii) is used as the engine of Lemma 6.
   - Fix: either cite the companion paper properly (arXiv number), or prove the characterization in a few lines. It is short:
     - (i) makes F a closed combinatorial 2-manifold;
     - (ii) and (iii) make it a sphere by the classification of surfaces;
     - simplicial, so the graph is simple and maximal planar;
     - Whitney gives uniqueness of the faces.
   - Or cite a standard source (e.g. Mohar–Thomassen).

8. **wording/gap, l.110–113.** In the characterization, the letter G names both the sought maximal planar graph and the graph formed by the pairs in (ii), which is circular. Also, "the link of every vertex is a single cycle" should say it is a cycle through all neighbours (it is, by definition, but say so).
   - Fix: "Let G_F be the graph on V whose edges are the pairs contained in members of F. Then F = F(G) for a maximal planar graph G (necessarily G = G_F) iff …"

9. **gap (minor), Lemma 5 proof l.154–158.** "The union is a cycle" needs each of the two paths to have at least one interior vertex. Otherwise the union is a doubled edge.
   - This follows from the definition (no triple contains b_{i-1}, b_i, b_{i+1}, so d_P(i) ≥ 1, and likewise u_P(i) ≥ 1), but it is not said.
   - Fix: add "each path has an interior vertex, since no triple contains three b's (resp. three a's), so d_P(i), u_P(i) ≥ 1."

10. **wording, l.116.** "m ≥ 4" is never used. The proofs only need x_{i-1} ≠ x_{i+1}, i.e. m ≥ 3. Either use m ≥ 3 or say m ≥ 4 is assumed only for convenience.

11. **wording, l.117–120.** "a set of 2m triples" is redundant: the conditions on ring pairs force m triples of each form. "every pair a_ib_j lies in zero or two triples" follows from the link conditions (an interior vertex of a path has degree 2).
    - Fix: drop both, or mark them "(automatically)".
    - Also say explicitly that "link" here is the graph on the symbols with an edge xy for each triple {a_i,x,y} ∈ P, and that it is required to be a path (so it has no other components).

12. **wording, l.121 and l.147–148.** The notation x_i, y_j, x_{1,i} is never introduced.
    - Fix: "for rings R = (x_0,…,x_{m-1}) and S = (y_0,…,y_{m-1})…", and "write R_k = (x_{k,0},…,x_{k,m-1})".

13. **gap (question raised by the editor, answered).** Is the definition strong enough?
    - Disjointness of R0, R1, R2 is part of "3m distinct vertices". That is what Lemma 5 needs (R0 ∩ R2 = ∅) and what Step 2 needs.
    - Caps may meet both R0 and R2, and the proof is still correct. φ_t is applied to whole faces, so a cap edge x_{0,i}x_{2,j} becomes x_{0,i}x_{2+t,j}. The x-side links are injective images of the old ones, and the R_{2+t}-side links are ψ_t-images.
    - Caps need not be disjoint from R0 or R2; only "no cap meets R1" is needed, and Step 1 proves it.
    - So no extra hypothesis is required.
    - Fix: add one sentence in Step 2 saying that a cap face may contain vertices of both R0 and R2, and that this is harmless for the reason above. Readers will ask. (In the five witnesses no cap meets both.)

14. **wording, l.162–170.**
    - "Let C be the remaining faces" → "Let C = F(G) \ (P(R0,R1) ∪ P(R1,R2)) (cap faces)."
    - Say that the new rings R3,…,R_{2+t} are pairwise disjoint and disjoint from V(G).
    - Say that the old vertices of R2 stay in place as an inner ring, while R_{2+t} replaces R2 in the caps. The overloaded symbol R2 confuses on first reading.
    - "cutting G along R2" is informal; mark it "informally".

15. **wording, Step 3 l.196.** "since every edge lies in exactly two members" should be justified as a consequence of (i), proved in Step 2. The edge count is cleaner as follows: by (i), 2|E_t| = 3|F_t|; |F_t| = |F(G)| + 2mt by Step 2; |V_t| = |V(G)| + mt; hence χ = |V(G)| − |F(G)|/2 = 2.

16. **wording, Step 3 l.194–195.** Clarify the claim: "every edge with an endpoint outside the rings lies only in cap faces, since band triangles have all three vertices on rings". Also note that each ring is connected by its ring edges. Only "consecutive rings are joined by band edges" is stated.

17. **wording, Corollary 8 proof l.210–211.**
    - "Each inserted ring" → "each inserted band (new inner ring)".
    - Add "by Table 1, half of the λ_P(i) are 5 and half are 7".
    - Add "a window {d,d+1} contains at most one of 5 and 7".
    - Add "minimum degree stays 5 since λ_P(i) ∈ {5,7}".
    - "because m is even" is correct; "because mt/2 is an integer" is more direct.

18. **wording, Proposition 9 / Table 2 l.217–245.** These are computer-assisted statements. Label them as such, and give a permanent location for the data (URL or DOI plus file names). Caption "in the accompanying repository" is not enough for a journal.
    - Also l.248–249: "started for 38 and 42 from the two bands of a tube" is unclear. Say "searching for completions of a prescribed P8- (resp. P8'-) tube", and say whether that search was exhaustive.

19. **wording, Method l.265–270.**
    - "picks an edge lying in only one triangle at the vertex with the most triangles" is ambiguous (which vertex? ties?).
    - "For each n" should state the range: all sequences for n ≤ 20; only 5^{(n+12)/2} 7^{(n-12)/2} for n = 22, 26 (and 30?).
    - State how isomorphism classes were computed (canonical form).

20. **wording, l.274–276.** "labelled counts" is undefined. Define what one labelled solution is: a completion rooted at a labelled wheel? a flag?

21. **wording, l.279.** "as a complete rooted search must" → "as expected for a complete search rooted at a flag". It is a consistency check, not a proof of completeness.

22. **wording, l.313–315.** "checked for t ≤ 20 for each base graph, with two separately written insertion programs" is only roughly accurate.
    - k1family.py checked t ≤ 30 (P4 bases).
    - insert_band.py checked t ≤ 10 (P8 bases; referee3 reran it at t = 20).
    - referee3/myinsert.py checked t ≤ 20 on all five bases.
    - Fix: state it this way, or state the common range.

23. **wording/style, l.317.** "Reviews by fresh AI instances … one of which rewrote all checks with its own code, found no error in the statements proved here."
    - This is not a mathematical statement and "all checks" is too strong: referee3 used its own verifier, insertion, generator and canonical form, but it also re-ran the repo's tri_seq.
    - Move it to the AI statement and be factual: "three AI reviews; one wrote its own verifier, insertion program, exhaustive generator and canonical form; they reported wording issues only".

24. **gap (inaccurate), Discussion l.325–326.** "the lower bound of [CSZ] is attained only by triangulations with degrees in {5,k+6} and n ≡ 12 (mod k+1)" is false for the rounded bound. For k = 1 and odd n, the bound ⌈(n+12)/2⌉ is attained with a vertex of degree 6 (e.g. n = 19, 21, 23).
    - Fix: "the bound (kn+12)/(k+1) holds with equality (no rounding) only if all degrees lie in {5,k+6}, which forces n ≡ 12 (mod k+1)".

25. **wording, l.322–324.**
    - "answers, for pentagons and heptagons, the question of which face vectors of ({a,b},3)-spheres occur" → "determines the p7 for which a ({5,7},3)-sphere exists". Give a citation where this was asked, if any.
    - The DGMS paraphrase ("for every admissible vector, adding pentagon–heptagon pairs gives a realizable vector infinitely often") should state their hypotheses precisely, or be replaced by "DGMS showed that for any prescribed numbers of other faces, infinitely many (p5,p7) are realizable".

26. **wording, abstract l.26.** "whose degrees lie in a set {d,d+1}" → "in a set of the form {d,d+1}".

27. **wording, abstract l.33–36.**
    - "the bound is attained" → "the bound T(n) is attained".
    - "As a by-product such graphs exist" → "In particular, such triangulations exist".
    - "The upper bounds come from periodic tubes" → "For n ≥ 35 the upper bounds come from periodic tubes; smaller orders use explicit graphs".
    - Also mention that the lower bounds for n = 14, 18 are known from the literature and were rechecked by computer.

28. **wording, l.51.** "an interval of length k" → "an integer interval [d,d+k]".

29. **wording, l.59/62.** Define the Iverson bracket ([S] = 1 if S holds, 0 otherwise).

30. **wording, l.65.** Move the n = 13 remark before Theorem 1, or into it as a footnote, since the theorem excludes n = 13 without explanation at first reading.

31. **wording, l.69.** "simple cubic polyhedral graph": "polyhedral" already implies simple and 3-connected. Write "cubic polyhedral graph", and add "(dual of a triangulation of minimum degree 5, hence 3-connected)".

32. **wording, l.175.** Write the degree multiset as a multiset union: "deg(G) ⊎ t·{λ_P(0),…,λ_P(m−1)}".

33. **wording, l.205–206.** The corollary holds for any band pattern with exactly m/2 values 5 and m/2 values 7. State it generally and then apply it to the three patterns.

34. **wording, l.292.** Table 3 caption: "over all maximal planar graphs of order n with minimum degree 5". Also say that n = 13 is omitted (no graphs).

35. **wording, l.299 and l.304–305.**
    - "Proposition 9(2) shows sp(G,1) ≥ 15 and ≥ 16" → "shows that every such G has sp(G,1) ≥ 15 (resp. ≥ 16)".
    - "In all cases sp(G,1) = T(n)": G is undefined there. Write "the graph G_t of Corollary 8 has sp(G_t,1) = T(n)".
    - Optionally drop the exclusion of 38 and 42 by allowing t ≥ 0.

36. **wording, l.307–309.** Proof of Corollary 2: add "p ≥ 0, so 2p+12 ≥ 12 is even and ≠ 13, and Theorem 1 applies; the even elements of E are 14, 18, 22, 26".

37. **presentation, l.20, l.21, l.332.** "[Author name]" placeholder; "A human author must check the proofs before submission" is a note to self that must be removed. The AI-use statement should follow the target journal's policy.

38. **bibliography, refs.bib.**
    - Add arXiv versions (v1) for CSZ2026planar and DGMS2009, and the journal version of DGMS if it exists.
    - Add the KFK corrigendum and KM2019.
    - Add plantri if it is used.
    - DDS2011: say which version the theorem numbers refer to.
