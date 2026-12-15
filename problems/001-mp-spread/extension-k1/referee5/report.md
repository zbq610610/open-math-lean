# Referee report 5: paper-k1/main.tex, revision 1

## Verdict
I found no mathematical error. The new proofs are correct as stated:
- Lemma lem:char;
- the band-pattern definition with m >= 3 and the "automatically" paragraph;
- Lemma lem:ring;
- Steps 1-4 of the insertion lemma;
- Corollary cor:family;
- the upper-bound decomposition;
- Corollary cor:57.

Several statements in Section 4 about *how* things were checked do not match the repository. One of them claims more independence than exists. There is also one definitional gap about DDS's "({5,7},3)-spheres".

## What I re-checked (scratch code in /tmp/referee5)
- **Patterns (pat.py).** P4, P8 and P8' satisfy the definition, with lambda = 5577, 55577775 and 55775577.
- **Tubes and insertion (ins.py).** In all five bases (and in both the .json and .txt copies for 38 and 42), P(R0,R1) ∪ P(R1,R2) ⊆ F(G) under the identity labelling. No cap face meets R1 or meets both R0 and R2.
  - I built F_t exactly as the paper defines it, for t <= 30 on all five bases.
  - Lemma char's (i)-(iii) hold, |F_t| = |F(G)| + 2mt, and the degree multiset matches the lemma.
  - Minimum degree is 5 and sp1 = T(n) in every case.
- **The proof's generality (gen_m.py).** Every band pattern of length m = 3, 4, 5 (21, 124 and 605 patterns) passes when capped by two cones, with insertion for t <= 4. This includes m = 3.
- **Witnesses (wit.py).** All 23 data-backed rows of Table 2 match: degree sequence, sp1 and T(n) + [n in E].
- **Decomposition.** For every n in [35, 10^5), the decomposition gives t >= 1 for the P4 cases and t >= 0 for the P8 cases.
- **Exhaustive search.** I recompiled independent/tri_seq.c and ran every degree sequence for n = 12..20 (FACES), reducing with canon.py.
  - Classes: 1, 0, 1, 1, 3, 4, 12, 23, 73. Minimum sp1 matches Table 3.
  - {5,7} runs: 0 labelled solutions for n = 22 and 26; 336 for n = 30 (5 min 46 s).
- **Code against text.** tri_seq.c matches the stated rule:
  - vertex: most triangles, then larger current degree, then smallest label;
  - edge: the one in a single triangle whose other end has the smallest label;
  - branching: existing vertex or fresh label;
  - pruning: link closing with the wrong length, the degree-count bounds, F <= 2n-4 and E <= 3n-6.
  - canon.py is the BFS code minimised over all darts and both orientations, as stated.

## Math checks of the new material (no error found)
- **lem:char.** The hypothesis |V| >= 4 is automatic: a link cycle has >= 3 vertices. "Members distinct" is automatic because F is a set. The link's vertices are exactly the G_F-neighbours of v.
  - Converse: (i) gives a closed combinatorial surface; (ii) and (iii) make it S^2; the 1-skeleton is simple with all faces triangles, so E = 3V-6; Whitney gives uniqueness.
- **m = 3.** x_{i-1} ≠ x_{i+1}. No triple contains three a's or three b's, so u, d >= 1 and Lemma lem:ring's union is a genuine cycle. Substitution is injective (2m distinct vertices), so triples cannot coincide.
  - Adjacency of x_{1,i-1} and x_{1,i+1} (via the ring pair when m = 3) is irrelevant: the link of x_{1,i} contains only edges from triples through x_{1,i}.
- **Step 2.**
  - ψ_t is injective on V(G) also for t = 1, where it maps R1 to R2 and R2 to R3.
  - |F_t| = |F(G)| - 4m + (2+t)·2m = |F(G)| + 2mt.
  - Old R2 is covered as the inner ring k = 2.
- **Step 3.** The connectivity argument and χ = |V(G)| - |F(G)|/2 = 2 are correct.
- **cor:family and cor:57.** Both are correct. m is even implicitly.

## Issues

1. **error (claimed independence that does not exist), l.324-325.**
   - The text says: "the labelled counts agree with a separately written program of the same type (for instance 0 … for n=22,26 and 336 for n=30)."
   - The other program is independent/tri.c. tri_seq.c is a direct modification of it. `diff tri.c tri_seq.c` shows identical structure, comments, vertex/edge rule and branching, with only the degree pruning generalised. NOTES.md l.135 calls tri_seq "tri.c 的推广" (a generalisation of tri.c).
   - So this agreement is a regression check, not an independent confirmation. (The numbers themselves are right: I reproduced 0, 0, 336.)
   - Fix: write "agree with tri.c, the two-degree program from which it was derived". Rest the independence on enum57.py (vertex-by-vertex, n <= 26) and on the referee's gen57.c.

2. **wording (inaccurate provenance), l.291-293.** "by the exhaustive program below for orders 30 and 34" is inaccurate on two counts.
   - n = 30 was found by tri.c, and n = 34 by tri64full.c (tri.c with MAXN 64), not by the program described under "Method" (tri_seq).
   - The n = 34 run was stopped at its first solution (NOTES.md "跑满之前停掉", i.e. stopped before it finished). The contrast with "stopped at the first solution" for 38/42 suggests otherwise.
   - Fix: "by tri.c and a 64-vertex version of it (for n = 34 stopped at the first solution)".

3. **gap (verification claim not supported for P8/P8'), l.295-297.** The text says the stated tube "was checked by the insertion programs of Section 6 and by a separately written script of the third reviewer". For 38 and 42 this does not hold.
   - insert_band.py takes F[:2m] as the band. It never compares it with the P8/P8' triples of Table 1, and never checks that the second band is the shifted first band. It only locates the upper side by a flood fill.
   - referee3/myinsert.py computes `same` (B12 = shift(B01)) but only prints it. Neither program compares with Table 1.
   - The check against the listed patterns is in referee4/pat.py and ins.py (and in my ins.py). For P4 it is k1family.py (asserts band0 and band1 ⊆ F).
   - Fix: cite referee4's scripts, or add an assertion to insert_band.py that P(R0,R1) ∪ P(R1,R2) for the Table 1 pattern is contained in F.

4. **wording (inaccurate), l.294-295.** "Each face list was checked by two separately written programs, one in Python and one in C."
   - In the project, the Python checker (k1family.check) runs only on the base_n*.json files.
   - small_n*.json, n30, n34, n38 and n42 were checked by the C verifier (independent_check.py / orient_check.py → verify.c), and in Python only by the referees' scripts (referee3/sphere.py, referee4/chk.py).
   - Fix: name the programs actually used.

5. **wording, l.367-372.**
   - (a) "on the two P8 base graphs": one is a P8' base. Write "on the P8 and P8' base graphs".
   - (b) "The separately written programs also built a witness for every n ∈ {12} ∪ [14,260] from the base graphs" is inaccurate. referee3/coverage.py uses the Table 2 graphs for n <= 34 (and builds the icosahedron in-script). Only n >= 35 comes from the base graphs (38 and 42 via the .txt copies). The witnesses for 31-33, 38 and 42 are those graphs themselves with t = 0.
   - Fix: "built and checked a witness for every n ∈ {12} ∪ [14,260]: the Table 2 graphs for n <= 34 and insertions into the base graphs for n >= 35".

6. **wording (missing record), l.316 and l.322.** The Method and check (a) claim the run covered n = 12, 13, …, 20 (count 0 for n = 13).
   - independent/allseq_results.txt has no "## n=13" block. It goes from n = 12 to n = 14.
   - I ran `tri_seq 13 5:12 6:1` (the only sequence): 0 solutions, 28 nodes. So the claim is true, but it is not in the repository output.
   - Fix: add the n = 13 run to allseq_results.txt.

7. **gap (definition / scope of a claim), l.71-72, l.378 (also l.307).**
   - The text identifies cubic polyhedral graphs with "({5,7},3)-spheres in the language of DDS", and the Discussion says Corollary cor:57 "determines the numbers p7 for which a ({5,7},3)-sphere exists".
   - DDS define (R,k)-spheres as k-regular maps on the sphere. The repo's own notes (NOTES.md l.63) record that it was never checked whether their notion is broader (non-3-connected allowed). The remark about their Theorem 2 conflicting with 5^14 7^2 suggests their framework differs.
   - If it is broader, the nonexistence for p = 1, 3 is fine (it is stronger). But for p = 5, 7 the paper excludes only 3-connected ones, and the Discussion sentence overclaims. The dual of a 2-connected, non-3-connected such map is a triangulation with a digon, which Lemma lem:lower does not cover.
   - Fix: check DDS's definition. Otherwise write "polyhedral (3-connected) ({5,7},3)-sphere" at l.71 and l.378, or prove that every ({5,7},3)-sphere is 3-connected.

8. **wording (vacuous case presented as possible), l.217-219.** "A cap face may contain vertices of both R0 and R2" cannot occur.
   - The union of the two bands is a connected surface with boundary cycles R0 and R2 and χ = 3m - 7m + 4m = 0, so it is an annulus.
   - Each cap face lies in one of the two complementary discs, whose closures meet the rings only in R0 or only in R2. The data agree: 0 such faces in all five bases.
   - The proof is right either way.
   - Fix: "(In fact no cap face meets both R0 and R2, but the argument does not need this.)"

9. **wording, l.113-133 (Lemma lem:char).**
   - F(G) is used (l.175, l.189) but never defined. Define it before the lemma as the face set of the embedding, unique by Whitney, for maximal planar graphs of order >= 4. The paper's convention (l.47) that maximal planar means order >= 4 is what excludes K3, which has F = {abc}; it may be worth repeating in the lemma.
   - "Glue triangles … along common edges": common vertices must be identified as well. This follows because the star of v is edge-connected by (i). Better: "take the geometric realization of the simplicial complex generated by F".

10. **wording, l.58.** "Here we determine MP(n,5,1) for all n" should read "for all n >= 12 with n ≠ 13 (the orders for which it is defined)".

11. **wording, l.288.** The caption says the face lists are in data/. There is none for n = 12. Say that it is the icosahedron (as l.291 does), or add the file.

No issue found with:
- the abstract's mathematical claims;
- the band pattern definition (m >= 3) and its "automatically" paragraph;
- Lemma lem:ring;
- Steps 1-4;
- Corollary cor:family;
- the upper-bound decomposition;
- Corollary cor:57;
- the Method description of the search rule and canonical form.
