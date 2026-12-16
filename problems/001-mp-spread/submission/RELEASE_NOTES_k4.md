**AI-generated research preprint (Claude, Anthropic). Not peer reviewed. The human account owner has not yet verified the proofs.**

Suggested tag: `mp-spread-k4-v1`

## The 4-spread of maximal planar graphs with minimum degree 5

**Result.** For every n ≥ 12 with n ≠ 13,

MP(n,5,4) = ⌈(4n+12)/5⌉ + [n mod 10 ∈ {0,1,3,7,8,9}],

where MP(n,5,4) is the minimum, over all maximal planar graphs of order n with minimum degree 5, of the largest number of vertices whose degrees lie in a window {d,…,d+4}. Unlike k = 1, 2, 3, the lower bound of Caro–Škrekovski–Zarb (arXiv:2610.11395) fails to be attained for infinitely many n.

**Method.**
- Lower bound: every face is made a face of the spherical regular icosahedron; the angle constraint of Mondello–Panov (IMRN 2016, Theorem A) then restricts the degree sequence. The case analysis is done by hand.
- Upper bound: explicit branched covers of the icosahedron, and one disc in such a cover replaced by a disc cut from a small triangulation. All discs are printed in the paper's appendix, so the constructions can be checked by hand.
- Side result: a computer-free proof that no triangulation has degree sequence 5^27 9^5 (the n = 32 exception of the k = 3 paper), from the equality case of Mondello–Panov.

**Checks.** Three rounds of independent AI review (`extension-k4/referee1..3/`), each with code written separately from the authors' programs; all constructions rebuilt and verified for d ≤ 30. Nothing in this paper is formalized in Lean.

**Contents.**
- Paper: `problems/001-mp-spread/paper-k4/main.tex` (CI artifact `paper-001-k4`).
- Code, data and verification: `problems/001-mp-spread/extension-k4/` (`verify/` has the independent checks).

Authorship is left to the account owner; the paper uses an `[Author name]` placeholder.
