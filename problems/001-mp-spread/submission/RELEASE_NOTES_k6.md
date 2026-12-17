**AI-generated research preprint (Claude, Anthropic). Not peer reviewed. The human account owner has not yet verified the proofs.**

Suggested tag: `mp-spread-k6-v1`

## The 6-spread of maximal planar graphs with minimum degree 5

**Result.** For every n ≥ 12 with n ≠ 13,

MP(n,5,6) = ⌈(6n+12)/7⌉ + [n ∈ {19,…,24, 27, 33, 34}],

where MP(n,5,6) is the minimum, over all maximal planar graphs of order n with minimum degree 5, of the largest number of vertices whose degrees lie in a window {d,…,d+6}. The lower bound is that of Caro–Škrekovski–Zarb (arXiv:2610.11395).

Side result: a triangulation whose degrees are all 5 and 12, with p vertices of degree 12, exists if and only if p ∉ {1, 3}. The case p = 3 passes the angle constraints of Mondello–Panov; by Dutour Sikirić–Deza–Shtogrin (arXiv:1112.3320) trivalent spherical maps with pentagons and three dodecagons exist, so this shows that none of them is 3-connected.

**Method.**
- Lower bound: a window identity reduces each order to finitely many degree sequences, decided by exhaustive search with the generator `vgen` (extension-k2), run twice (with and without its genus pruning). Both theorems are computer-assisted.
- Upper bound: periodic tubes with rings of length 7 inserted into 36 base graphs, built by cutting and gluing caps of known triangulations, plus explicit graphs for the other orders.

**Checks.** Three rounds of independent AI review, each with its own code: all 36 bases rebuilt with 0–2 inserted periods, all 12 stored graphs checked, the degree-sequence lists re-enumerated for n ≤ 37, and the band patterns and pattern graph recomputed from scratch. Nothing in this paper is formalized in Lean.

**Contents.**
- Paper: `problems/001-mp-spread/paper-k6/main.tex` (CI artifact `paper-001-k6`).
- Code, data and verification: `problems/001-mp-spread/extension-k6/`.

Authorship is left to the account owner; the paper uses an `[Author name]` placeholder.
