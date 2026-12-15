**AI-generated research preprint (Claude, Anthropic). Not peer reviewed. The human account owner has not yet verified the proofs.**

## Problem 001: repetition number of maximal planar graphs with minimum degree 5

**Result.** For every n ≥ 12 with n ≠ 13,

MP(n,5,0) = max{12, ⌈(n+12)/3⌉},

where MP(n,5,0) is the minimum, over all maximal planar graphs of order n with minimum degree 5, of the largest number of vertices sharing one degree. This answers the question left open in Caro–Škrekovski–Zarb (arXiv:2610.11395, Section 3.2).

**What is formalized and what is not.**
- The arithmetic of the lower bound is formally verified in Lean 4 with Mathlib (`OpenMath/MPSpread/`); CI passes with only the standard axioms (propext, Classical.choice, Quot.sound).
- Euler's formula for plane graphs and the insertion lemma for periodic tubes have hand proofs only; they are not machine-verified. The insertion lemma was also checked by computer for up to 30 inserted periods on all six base graphs.
- The base graphs and the graphs of order at most 42 were found by computer search and checked by two separately written programs (Python and C).

**Contents.**
- Paper (LaTeX source): `problems/001-mp-spread/paper/main.tex`, revised in three rounds (`paper/REVISIONS.md`). The source archive below contains it; build with `latexmk -pdf main.tex`.
- Reproduction guide, code and data: `problems/001-mp-spread/README.md` and `problems/001-mp-spread/code/`.
- The folders `extension-k1/`, `extension-k2/` and `paper-k1/` hold later, unreviewed work in progress and are not part of this release's result.

Authorship of the paper is left to the account owner; the paper uses an `[Author name]` placeholder.
