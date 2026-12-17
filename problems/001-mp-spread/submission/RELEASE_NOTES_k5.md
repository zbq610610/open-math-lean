**AI-generated research preprint (Claude, Anthropic). Not peer reviewed. The human account owner has not yet verified the proofs.**

Suggested tag: `mp-spread-k5-v1`

## The 5-spread of maximal planar graphs with minimum degree 5

**Result.** For every n ≥ 12 with n ≠ 13, let T₅(n) = ⌈(5n+12)/6⌉. Then T₅(n) ≤ MP(n,5,5) ≤ T₅(n)+1, and

- MP(n,5,5) = T₅(n)+1 for n ∈ {18,…,23} ∪ {30,…,33} ∪ {42, 43};
- MP(n,5,5) = T₅(n) for all other n ≤ 44 and for every n ≥ 45 with n ≢ 6 (mod 12);
- for n ≡ 6 (mod 12), MP(n,5,5) = T₅(n) exactly when there is a triangulation whose degrees are all 5 and 11, with (n−12)/6 vertices of degree 11.

Here MP(n,5,5) is the minimum, over all maximal planar graphs of order n with minimum degree 5, of the largest number of vertices whose degrees lie in a window {d,…,d+5}. The lower bound is that of Caro–Škrekovski–Zarb (arXiv:2610.11395).

So MP(n,5,5) is determined for every order except n ≡ 6 (mod 12), n ≥ 54. Those orders reduce to an open question: is there a {5,11}-triangulation with an odd number p ≥ 7 of vertices of degree 11? The cases p = 1, 3, 5 are excluded by the angle constraints of Mondello–Panov, and every even p occurs.

**Method.**
- Lower bound: a window identity reduces each order to finitely many degree sequences, decided by exhaustive search with the generator `vgen`. The lower bounds for 19 ≤ n ≤ 23, 31 ≤ n ≤ 33 and n = 43 are computer-assisted.
- Upper bound: periodic tubes inserted into base graphs built from caps of known triangulations, split bases for the residue n ≡ 6 (mod 12), and explicit stored graphs for the other orders.

**Checks.** Three rounds of independent AI review, each with its own code: the bases rebuilt with inserted periods, all stored graphs checked, and the degree-sequence lists re-enumerated. Nothing in this paper is formalized in Lean.

**Contents.**
- Paper: `problems/001-mp-spread/paper-k5/main.tex` (CI artifact `paper-001-k5`).
- Code, data and verification: `problems/001-mp-spread/extension-k5/`.

Authorship is left to the account owner; the paper uses an `[Author name]` placeholder.
