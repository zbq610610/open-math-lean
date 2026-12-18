**AI-generated research preprint (Claude, Anthropic). Not peer reviewed. The human account owner has not yet verified the proofs.**

Suggested tag: `mp-spread-k10-v1`

## The 10-spread of maximal planar graphs with minimum degree 5

**Result.** For every n ≥ 12 with n ≠ 13,

MP(n,5,10) = ⌈(10n+12)/11⌉ + [23 ≤ n ≤ 28],

where MP(n,5,10) is the minimum, over all maximal planar graphs of order n with minimum degree 5, of the largest number of vertices whose degrees lie in a window {d,…,d+10}. The lower bound ⌈(10n+12)/11⌉ is that of Caro–Škrekovski–Zarb (arXiv:2610.11395). No case is left open.

Side result: a triangulation whose degrees are all 5 or 16, with p vertices of degree 16, exists if and only if p ≠ 1 (p = 1 by hand: it would have exactly one vertex whose degree is not a multiple of 5).

**Method.**
- Lower bound: a window identity reduces each order to finitely many degree sequences, decided by exhaustive search with `vgen` for n ≤ 31 (the exceptional orders 23–28 run twice, with and without genus pruning).
- Upper bound: periodic tubes with rings of length 11 (period 11 or 22) inserted into 25 base graphs, plus stored graphs for every n = 29–64. The pattern graph for ring length 11 (3879755 band patterns) is built by the low-memory programs of the k = 9 paper.

**Checks.** Three rounds of independent AI review, each with its own code: all stored graphs and bases rechecked as sphere triangulations, families rebuilt with up to five inserted periods, the degree-sequence counts recounted, and the pattern-graph counts confirmed. Nothing in this paper is formalized in Lean.

**Contents.**
- Paper: `problems/001-mp-spread/paper-k10/main.tex` (CI artifact `paper-001-k10`).
- Code, data and verification: `problems/001-mp-spread/extension-k10/`, with the general-k programs in `extension-k6/` and the low-memory pattern-graph programs in `extension-k9/tools/`.

Authorship is left to the account owner; the paper uses an `[Author name]` placeholder.
