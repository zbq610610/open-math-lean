# 001 extension: the 1-spread MP(n,5,1)

**Result (candidate theorem, not yet checked by a human).** For every n ≥ 12 with n ≠ 13,
MP(n,5,1) = ⌈(n+12)/2⌉ + [n ∈ {14, 15, 17, 18, 22, 26}],
where MP(n,5,1) is the minimum, over all maximal planar graphs of order n with minimum degree 5, of the largest number of vertices whose degrees lie in a set {d, d+1}. Corollary: a triangulation of the sphere with all degrees 5 or 7 and p₇ vertices of degree 7 exists if and only if p₇ ∉ {1, 3, 5, 7}.

AI-generated research (Claude, Anthropic). Not peer reviewed. The paper is in `../paper-k1/` (`main.tex`, revision notes in `REVISIONS.md`). Working notes in Chinese: `NOTES.md`.

## What is proved, and how it was checked

| Part | Status | Evidence |
|---|---|---|
| Lower bound ⌈(n+12)/2⌉; for even n equality iff a {5,7}-triangulation exists | hand proof (paper Lemma 1) | elementary |
| Insertion lemma for periodic tubes of any ring length | hand proof (paper Lemmas 4–6), not machine-verified | insertion checked by computer: `k1family.py`/`independent_check.py` (P4 bases, t ≤ 30), `insert_band.py` (P8, P8' bases, t ≤ 10), reviewers' programs in `referee3/`, `referee4/`, `referee5/` (all five bases, up to t ≤ 30); `referee5/gen_m.py` checks every band pattern of ring length 3–5 |
| Witness graphs for 12 ≤ n ≤ 34 (n ≠ 13), 38, 42 | computer-verified | `data/` (see `data/WITNESSES.md`), C checker `../code/independent/verify.c`, reviewers' Python checkers |
| No {5,7}-triangulation of order 14, 18, 22, 26 | computer search; 14 and 18 also in Dutour Sikirić–Deza–Shtogrin | `independent/tri_seq.c`, `enum57.py` (separate method), reviewer's `referee3/gen57.c` |
| All min-degree-5 triangulations for n ≤ 20 (gives n = 15, 17) | computer search, class counts match OEIS A081621 | `independent/tri_seq.c`, `independent/allseq_results.txt`, `independent/allseq_classes.txt`; reviewer's `referee3/gen5.c` |

Review reports: `referee3/REPORT.md` (independent re-implementation), `referee4/report.md`, `referee5/report.md`, `referee6/report.md` (three reviews of the paper). None found a mathematical error.

## Reproducing the checks

Requirements: Python 3 (standard library only) and a C compiler. From this directory:

```
gcc -O2 -o vc ../code/independent/verify.c
python3 independent_check.py                         # 207 graphs (data files, P4 insertions t <= 30), C checker: "checked 207 bad 0"
python3 k1family.py 30 data/base_n31.json data/base_n32.json data/base_n33.json   # P4 tube present, insertion t <= 30
python3 referee5/ins.py 30                           # all five bases incl. P8, P8', t <= 30 (independent code)
python3 referee6/check.py                            # witness table, patterns, tubes, insertion t <= 6 (independent code)

gcc -O2 -o tri_seq independent/tri_seq.c
./tri_seq 22 5:17 7:5                                # labelled_solutions=0 (no {5,7}-triangulation of order 22)
./tri_seq 26 5:19 7:7                                # labelled_solutions=0, about 10 s
python3 independent/allseq.py 17 99 ./tri_seq        # every degree sequence for n = 17
TRI_SEQ=$PWD/tri_seq python3 referee5/counts.py 12 20   # class counts 1,0,1,1,3,4,12,23,73 (as in OEIS A081621), about 10 s
```

Data format: JSON files have `n` and `darts` (oriented triangles, each face three times); `.txt` files are one line of faces `a,b,c`. In the tube files the rings are R0 = 0..m−1, R1 = m..2m−1, R2 = 2m..3m−1.

Tested 2026-12-15 on a clean copy of this directory (Python 3, gcc).
