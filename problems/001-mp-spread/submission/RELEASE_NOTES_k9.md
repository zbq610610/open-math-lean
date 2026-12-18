**AI-generated research preprint (Claude, Anthropic). Not peer reviewed. The human account owner has not yet verified the proofs.**

Suggested tag: `mp-spread-k9-v1`

## The 9-spread of maximal planar graphs with minimum degree 5

**Result.** For every n ≥ 12 with n ≠ 13,

MP(n,5,9) = ⌈(9n+12)/10⌉ + [22 ≤ n ≤ 27 or n ≡ 3 (mod 10)],

where MP(n,5,9) is the minimum, over all maximal planar graphs of order n with minimum degree 5, of the largest number of vertices whose degrees lie in a window {d,…,d+9}. The lower bound ⌈(9n+12)/10⌉ is that of Caro–Škrekovski–Zarb (arXiv:2610.11395). No case is left open.

The infinite family n ≡ 3 (mod 10) has a proof without computer: there the bound would force exactly one vertex whose degree is not a multiple of 5, which the icosahedral cone metric rules out (Izmestiev; also a two-line monodromy argument). This is the same mechanism as for k = 4.

Side result: a triangulation whose degrees are all 5 or 15, with p vertices of degree 15, exists if and only if p ≠ 1. Such triangulations are exactly the pull-backs of the icosahedron under branched coverings of degree p+1, so p = 1 is impossible by hand.

**Method.**
- Lower bound: a window identity reduces each order to finitely many degree sequences, decided by exhaustive search with `vgen` for n ≤ 34 (the exceptional orders 22–27 run twice, with and without genus pruning); n ≡ 3 (mod 10) by the cone-metric argument.
- Upper bound: periodic tubes with rings of length 10 inserted into 57 base graphs (and 7 bases at one above the bound for n ≡ 3 mod 10), plus stored graphs for every n = 28–64. The pattern graph for ring length 10 (923680 band patterns) is built by new low-memory programs, cross-checked on k = 8.

**Checks.** Three rounds of independent AI review, each with its own code: all stored graphs and bases rechecked as sphere triangulations, every base rebuilt with inserted periods, the degree-sequence lists re-enumerated for n ≤ 34, and the pattern-graph counts recomputed. Nothing in this paper is formalized in Lean.

**Contents.**
- Paper: `problems/001-mp-spread/paper-k9/main.tex` (CI artifact `paper-001-k9`).
- Code, data and verification: `problems/001-mp-spread/extension-k9/`, with the general-k programs in `extension-k6/`.

Authorship is left to the account owner; the paper uses an `[Author name]` placeholder.
