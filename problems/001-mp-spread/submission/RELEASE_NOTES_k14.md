**AI-generated research preprint (Claude, Anthropic). Not peer reviewed. The human account owner has not yet verified the proofs.**

Suggested tag: `mp-spread-k14-v1`

## The 14-spread of maximal planar graphs with minimum degree 5

**Result.** For every n ≥ 12 with n ≠ 13, T14(n) ≤ MP(n,5,14) ≤ T14(n)+1 with T14(n) = ⌈(14n+12)/15⌉ (the lower bound is that of Caro–Škrekovski–Zarb, arXiv:2610.11395), and

- MP(n,5,14) = T14(n)+1 for all n ≥ 27 with n ≡ 27, 28, 29, 0, 1 (mod 30), all n ≥ 43 with n ≡ 13 (mod 30) (proved by hand from the Mondello–Panov angle condition), and n = 32 (by computer);
- MP(n,5,14) = T14(n) for every other n ≤ 106, and for every n ≥ 67 with n ≡ 2, 4–12, 17, 21–26 (mod 30);
- a triangulation with degrees 5 and 20 only exists iff the number of vertices of degree 20 is even;
- open: n ≥ 107 with n ≡ 3, 14, 15, 16, 18, 19, 20 (mod 30); the smallest open orders are 108, 109, 110, 123.

**Method.**
- Lower bound: window identity; for k = 14 a vertex of degree 20 has integer cone angle 8π in the icosahedral cone metric, and the Mondello–Panov condition (Theorem A of arXiv:1505.01994) then settles six residue classes mod 30 by a parity argument; `vgen` search for n = 32.
- Upper bound: tubes with rings of length 15; pattern graph from the fast generator of the k = 13 paper (9 s). 23 bases at T14 (seven of them built with a cap of the order-62 graph, which has a degree-10 vertex), 37 bases at T14+1, all with a loop, and stored graphs for every n ≤ 106 outside the exception set.

**Checks.** Three rounds of independent AI review with their own code (all stored graphs and bases rechecked, families rebuilt for q = 1, 2, coverage recomputed for n < 1000, Mondello–Panov distances recomputed). No mathematical error was found; the reviews led to wording and documentation fixes. Nothing in this paper is formalized in Lean.

**Contents.**
- Paper: `problems/001-mp-spread/paper-k14/main.tex` (CI artifact `paper-001-k14`).
- Code, data and verification: `problems/001-mp-spread/extension-k14/`, with the general-k programs in `extension-k6/` and the pattern-graph, base-search and checking programs in `extension-k9/tools/`.

Authorship is left to the account owner; the paper uses an `[Author name]` placeholder.
