# 001 — Repetition number of maximal planar graphs with minimum degree 5

**Result.** For every n ≥ 12 with n ≠ 13,
MP(n,5,0) = max{12, ⌈(n+12)/3⌉},
where MP(n,5,0) is the minimum, over all maximal planar graphs of order n with minimum degree 5, of the largest number of vertices sharing one degree. This answers the question left open in Caro–Škrekovski–Zarb, arXiv:2610.11395, Section 3.2.

AI-generated research (Claude, Anthropic). Not peer reviewed. The human account owner has not yet verified the proofs.

## What is proved, and how it was checked

| Part | Status | Evidence |
|---|---|---|
| Lower bound max{12, ⌈(n+12)/3⌉} | hand proof; arithmetic formalized | `OpenMath/MPSpread/LowerBound.lean` (`rep_lower_bound`, `rep_lower_bound_ceil`); CI, axioms only propext / Classical.choice / Quot.sound |
| n ≤ 11 and n = 13 impossible; value 12 for 12 ≤ n ≤ 24 | classical | Euler's formula; Grünbaum–Motzkin, Canad. J. Math. 15 (1963) 744–751 |
| Insertion lemma (adding one tube period adds degrees 5,5,6,6,7,7) | hand proof only, not machine-verified | paper Lemma 5; checked by computer for 0 ≤ t ≤ 30 periods on all six base graphs |
| Base graphs n = 43…48 and graphs for 12 ≤ n ≤ 42 | computer-verified | `code/data/*.json`, two separately written checkers (Python and C) |

Files: `01-selection.md` (problem and goal), `02-literature.md` and `refs.bib` (sources, each checked in two databases or marked unverified), `03-roadmap.md`, `04-results.md` (results and proofs), `05-review.md` (review checklist), `paper/` (LaTeX paper, `paper/REVISIONS.md`), `code/` (search, data, checkers).

## Reproducing the checks

Requirements: Python 3 (tested with 3.13, standard library only), a C compiler (tested with gcc 13). From `code/`:

```
python3 verify.py data/*.json                 # 36 graphs: triangulation of the sphere, min degree 5, rep = target
python3 family.py 30 data/base_n*.json         # insert 0..30 periods into each base graph and check (186 graphs)
gcc -O2 -o v independent/verify.c
for f in data/*.json; do sh independent/tojson.sh "$f" | ./v; done   # second checker, different method
```

Run the Python scripts from inside `code/` without `-I` (family.py imports verify.py).

Data format: each JSON file has `n` and `darts`, a list of oriented triangles `[x, y, z]` (each face appears three times, once per rotation). In the base graphs, the tube uses vertices 0–14 with ring R_k = (3k, 3k+1, 3k+2), k = 0…4, and `m = 1` means a tube of length 4.

The Lean part is checked by the repository's CI (`scripts/check.sh`; GitHub Actions "Lean strict check"). The paper is compiled by the "Paper build" workflow.

## Search code (not needed to check the results)

`flip_search.py` (simulated annealing over edge flips, small graphs), `cap_search.py` (keeps a tube fixed and flips only cap edges, base graphs), `tube_enum.py` (enumerates band patterns to find the period).
