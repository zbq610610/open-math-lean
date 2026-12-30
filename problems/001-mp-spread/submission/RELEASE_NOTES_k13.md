**AI-generated research preprint (Claude, Anthropic). Not peer reviewed. The human account owner has not yet verified the proofs.**

Suggested tag: `mp-spread-k13-v1`

## The 13-spread of maximal planar graphs with minimum degree 5

**Result.** For every n ≥ 12 with n ≠ 13, T13(n) ≤ MP(n,5,13) ≤ T13(n)+1 with T13(n) = ⌈(13n+12)/14⌉ (the lower bound is that of Caro–Škrekovski–Zarb, arXiv:2610.11395), and

- MP(n,5,13) = T13(n)+1 for 26 ≤ n ≤ 31 and n ∈ {54, 55};
- MP(n,5,13) = T13(n) for every other n ≢ 0, 1, 12, 13, 26, 27 (mod 28), and for n ∈ {12, 40, 41, 68};
- for n ≡ 12 (mod 14) the value is T13(n) iff a triangulation with degrees 5 and 19 and (n−12)/14 vertices of degree 19 exists (yes for p = 0, 2, 4; no for p = 1, 3); for n ≡ 13 (mod 14) it reduces to two degree sequences; the classes 0, 1 (mod 28) are open. The smallest open orders are 56, 57, 69, 82, 83.

**Method.**
- Lower bound: window identity; exhaustive search with `vgen` for n ≤ 33; the Mondello–Panov angle condition on the icosahedral cone metric excludes every allowed degree sequence at n = 26–29, 54, 55 (a small program lists the sequences that survive it).
- Upper bound: tubes with rings of length 14 (period 28). The pattern graph is built by a new program that generates only the words with at most one long run of each letter; it reproduces the pattern graphs for k = 9–12 exactly (k = 12 in 45 s instead of 88 min). 22 bases at T13 and 10 at T13+1, stored graphs for n = 34–53, 58–64 and 68.

**Checks.** Three rounds of independent AI review with their own code (all 60 stored graphs and bases rechecked, all 32 families rebuilt independently, degree sequences re-enumerated, Mondello–Panov distances recomputed). The first round found that n = 55 is decided by the angle condition; this was added. The statement of Mondello–Panov's Theorem A was checked against the arXiv version. Nothing in this paper is formalized in Lean.

**Contents.**
- Paper: `problems/001-mp-spread/paper-k13/main.tex` (CI artifact `paper-001-k13`).
- Code, data and verification: `problems/001-mp-spread/extension-k13/`, with the general-k programs in `extension-k6/` and the pattern-graph, base-search and checking programs in `extension-k9/tools/`.

Authorship is left to the account owner; the paper uses an `[Author name]` placeholder.
