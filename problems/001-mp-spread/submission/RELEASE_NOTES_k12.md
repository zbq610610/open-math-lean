**AI-generated research preprint (Claude, Anthropic). Not peer reviewed. The human account owner has not yet verified the proofs.**

Suggested tag: `mp-spread-k12-v1`

## The 12-spread of maximal planar graphs with minimum degree 5

**Result.** For every n ≥ 12 with n ≠ 13, T12(n) ≤ MP(n,5,12) ≤ T12(n)+1 with T12(n) = ⌈(12n+12)/13⌉ (the lower bound is that of Caro–Škrekovski–Zarb, arXiv:2610.11395), and

- MP(n,5,12) = T12(n)+1 for 25 ≤ n ≤ 30 and n ∈ {39, 51, 52};
- MP(n,5,12) = T12(n) for every other n ≢ 0, 12 (mod 13), for every n ≡ 12 (mod 26), and for n = 65, 77, 78, 91, 103;
- for n ≡ 12 (mod 13) the value is T12(n) if and only if a triangulation with degrees 5 and 18 and (n−12)/13 vertices of degree 18 exists; for n ≡ 0 (mod 13) it reduces to two degree sequences. The first open orders are 104 and 129.

Side result: triangulations with degrees 5 and 18, with p vertices of degree 18, exist for p ∈ {0, 2, 5, 7} and every even p ≥ 4, and not for p ∈ {1, 3} (p = 1 by hand, Izmestiev; p = 3 by an exhaustive search). Odd p ≥ 9 is open.

**Method.**
- Lower bound: window identity and exhaustive search with `vgen` (n ≤ 31, and the sequences at n = 39, 51, 52); the exceptions were also run without genus pruning, except one sequence at n = 52 (a run of about two hours).
- Upper bound: tubes with rings of length 13. The pattern graph (67603731 band patterns, 3718 on cycles) is built by a new parallel program that trims candidate classes before computing strongly connected components, checked against the earlier pattern graphs for k = 9, 10, 11. Two of its components contain loops; bases there (38 at T12, 13 at T12+1) each cover a residue class modulo 13 from n0 + 26 on, using closed walks of lengths 2 and 3. Stored graphs cover n = 32–64 and 65, 77–81, 91, 103 (vgen with a larger array bound).

**Checks.** Independent AI review rounds with their own code: all 108 stored graphs and bases rechecked as sphere triangulations with the stated orders, degree sequences and spreads, the families rebuilt and checked (68 + 228 + 78 graphs), the coverage at T12 of every n ≢ 0, 12 (mod 13) with 31 ≤ n ≤ 399 checked by a script; three review rounds, none found a mathematical error. Nothing in this paper is formalized in Lean.

**Contents.**
- Paper: `problems/001-mp-spread/paper-k12/main.tex` (CI artifact `paper-001-k12`).
- Code, data and verification: `problems/001-mp-spread/extension-k12/`, with the general-k programs in `extension-k6/` and the pattern-graph and base-search programs in `extension-k9/tools/`.

Authorship is left to the account owner; the paper uses an `[Author name]` placeholder.
