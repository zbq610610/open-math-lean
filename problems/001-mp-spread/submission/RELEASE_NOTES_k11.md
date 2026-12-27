**AI-generated research preprint (Claude, Anthropic). Not peer reviewed. The human account owner has not yet verified the proofs.**

Suggested tag: `mp-spread-k11-v1`

## The 11-spread of maximal planar graphs with minimum degree 5

**Result.** For every n ≥ 12 with n ≠ 13, T11(n) ≤ MP(n,5,11) ≤ T11(n)+1 with T11(n) = ⌈(11n+12)/12⌉ (the lower bound is that of Caro–Škrekovski–Zarb, arXiv:2610.11395), and

- MP(n,5,11) = T11(n)+1 for 24 ≤ n ≤ 29 and n ∈ {37, 48};
- MP(n,5,11) = T11(n) for every other n ≤ 71, for n = 85 and 109, and every n ≥ 72 with n ≢ 0, 13 (mod 24);
- for n ≡ 0 (mod 24), n ≥ 72, the value is T11(n) if and only if a triangulation with degrees 5 and 17 and an odd number (n−12)/12 of vertices of degree 17 exists; for n ≡ 13 (mod 24), n ≥ 133, it reduces to two degree sequences. These cases are open.

Side result: triangulations with degrees 5 and 17, with p vertices of degree 17, exist for p = 0 and every even p ≥ 2, and not for p ∈ {1, 3} (both by hand: Izmestiev, and Dutour Sikirić–Deza–Shtogrin).

**Method.**
- Lower bound: window identity and exhaustive search with `vgen` (n ≤ 29, and the sequences at n = 37, 48), each exception also run without genus pruning.
- Upper bound: periodic tubes with rings of length 12 (period 24) in 28 base graphs at T11 and 4 at T11+1, plus stored graphs for every n = 30–64 and for n = 85, 109 (vgen with a larger array bound). The pattern graph (16224792 band patterns) is built by a new parallel program, checked against the earlier pattern graphs for k = 8, 9, 10.

**Checks.** Three rounds of independent AI review, each with its own code: all stored graphs and bases rechecked as sphere triangulations, the families rebuilt independently, the degree-sequence counts re-enumerated, and the pattern-graph counts confirmed. The graphs at n = 85 and 109 were added after the three rounds and checked separately (independent sphere and spread check). Nothing in this paper is formalized in Lean.

**Contents.**
- Paper: `problems/001-mp-spread/paper-k11/main.tex` (CI artifact `paper-001-k11`).
- Code, data and verification: `problems/001-mp-spread/extension-k11/`, with the general-k programs in `extension-k6/` and the pattern-graph and base-search programs in `extension-k9/tools/`.

Authorship is left to the account owner; the paper uses an `[Author name]` placeholder.
