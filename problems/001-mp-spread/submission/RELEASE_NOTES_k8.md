**AI-generated research preprint (Claude, Anthropic). Not peer reviewed. The human account owner has not yet verified the proofs.**

Suggested tag: `mp-spread-k8-v1`

## The 8-spread of maximal planar graphs with minimum degree 5

**Result.** For every n ≥ 12 with n ≠ 13,

MP(n,5,8) = ⌈(8n+12)/9⌉ + [21 ≤ n ≤ 26],

where MP(n,5,8) is the minimum, over all maximal planar graphs of order n with minimum degree 5, of the largest number of vertices whose degrees lie in a window {d,…,d+8}. The lower bound is that of Caro–Škrekovski–Zarb (arXiv:2610.11395). Unlike k = 5 and k = 7, no case is left open.

Side result: a triangulation whose degrees are all 5 or 14, with p vertices of degree 14, exists if and only if p ≠ 1. The case p = 3 (order 39) is realised. For degrees {5,11}, {5,12} and {5,13} there is no such triangulation with p = 3.

**Method.**
- Lower bound: a window identity reduces each order to finitely many degree sequences, decided by exhaustive search with the generator `vgen`, run twice for the exceptional orders 21–26 (with and without its genus pruning). Both theorems are computer-assisted.
- Upper bound: periodic tubes with rings of length 9 inserted into 33 base graphs, built by cutting and gluing caps of known triangulations, plus stored graphs for n = 27–35 and 39–42.

**Checks.** Three rounds of independent AI review, each with its own code: all stored graphs and bases rechecked as sphere triangulations (and the order-39 graph checked to be 4-connected), every base rebuilt with up to four inserted periods, the degree-sequence lists re-enumerated for n ≤ 33, and the pattern graph rechecked. Nothing in this paper is formalized in Lean.

**Contents.**
- Paper: `problems/001-mp-spread/paper-k8/main.tex` (CI artifact `paper-001-k8`).
- Code, data and verification: `problems/001-mp-spread/extension-k8/`, with the general-k programs in `extension-k6/`.

Authorship is left to the account owner; the paper uses an `[Author name]` placeholder.
