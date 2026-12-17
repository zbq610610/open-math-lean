**AI-generated research preprint (Claude, Anthropic). Not peer reviewed. The human account owner has not yet verified the proofs.**

Suggested tag: `mp-spread-k7-v1`

## The 7-spread of maximal planar graphs with minimum degree 5

**Result.** For every n ≥ 12 with n ≠ 13, let T₇(n) = ⌈(7n+12)/8⌉. Then T₇(n) ≤ MP(n,5,7) ≤ T₇(n)+1, and

- MP(n,5,7) = T₇(n)+1 for n ∈ {20,…,25, 29, 36};
- MP(n,5,7) = T₇(n) for every other n ≤ 39 and for every n ≥ 40 with n ≢ 4 (mod 16);
- for n ≡ 4 (mod 16), MP(n,5,7) = T₇(n) exactly when there is a triangulation whose degrees are all 5 and 13, with (n−12)/8 vertices of degree 13.

Here MP(n,5,7) is the minimum, over all maximal planar graphs of order n with minimum degree 5, of the largest number of vertices whose degrees lie in a window {d,…,d+7}. The lower bound is that of Caro–Škrekovski–Zarb (arXiv:2610.11395).

Side result: a {5,13}-triangulation with p vertices of degree 13 exists for every even p, and not for p = 1 or 3. Whether an odd p ≥ 5 is possible is open; p = 5 (order 52) is the first case, and it passes the angle constraints of Mondello–Panov. This is the same open question as for k = 5 (odd p ≥ 7 for {5,11}).

**Method.**
- Lower bound: a window identity reduces each order to finitely many degree sequences, decided by exhaustive search with the generator `vgen` for n ≤ 39.
- Upper bound: periodic tubes with rings of length 8 inserted into 41 base graphs, built by cutting and gluing caps of known triangulations; split bases at T₇+1 for n ≡ 4 (mod 16); stored graphs for n = 26–31, 37–39 and 45. Both theorems are computer-assisted.

**Checks.** Three rounds of independent AI review, each with its own code: the degree-sequence lists re-enumerated for n ≤ 39, all stored graphs and bases checked, the bases rebuilt with up to six inserted periods, and the pattern graph rechecked. Nothing in this paper is formalized in Lean.

**Contents.**
- Paper: `problems/001-mp-spread/paper-k7/main.tex` (CI artifact `paper-001-k7`).
- Code, data and verification: `problems/001-mp-spread/extension-k7/`, with the general-k programs in `extension-k6/`.

Authorship is left to the account owner; the paper uses an `[Author name]` placeholder.
