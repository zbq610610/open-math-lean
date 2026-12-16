# Referee 1 report: MP(n,5,2) = T(n) + [n in {15,16,17,19,22}]

Date: 2026-12-16. Everything below was run inside `extension-k2/referee1/`. I used only Python 3.13 (standard library)
and gcc 13.3. I did not read or reuse `../tri_init.c`, `../allseq_k.py`, `../findtube.py`,
`../../extension-k1/independent/tri_seq.c` or `tri.c`. From `..` I read only `NOTES.md` and `data/*.json`
(plus `data/small_k2.txt`, to compare results). I also read Section "Periodic tubes" of `../../paper-k1/main.tex`.

**Verdict.** I confirm the claim, as a computer-assisted result, for maximal planar graphs (sphere triangulations).
I found no error that affects it. There are only minor remarks on wording (Section 6).

## 1. Lower bound (NOTES.md, first section)

The argument is correct. For a triangulation, Σ(6−d)n_d = 12, so
n5 = 12 + n7 + Σ_{d≥8}(d−6)n_d ≥ 12 + n7 + 2·N8 ≥ 12 + 2·N8, where N8 = #{deg ≥ 8}. Then:

- n ≥ n5 + N8 ≥ 12 + 3·N8, so N8 ≤ (n−12)/3;
- sp_2 ≥ n5 + n6 + n7 = n − N8 ≥ (2n+12)/3;
- sp_2 is an integer, so sp_2 ≥ T(n).

The equality statement (no rounding: n6 = n7 = 0, all large degrees equal to 8, n5 = 12 + 2·n8) is also correct.
So is the remark that for n ≡ 1 (mod 3) only 5^a 6 8^b and 5^a 8^b 9 have sp_2 ≤ T(n). For n = 3q+1 one gets
N8 = q−4 and n6 + 2n7 + Σ_{d≥8}(d−8)n_d ≤ 1. My own enumeration of sequences agrees (see `seqs.py` below).

The bound uses only Σ(6−d)n_d ≥ 12. It therefore holds for every planar graph with minimum degree ≥ 5. Gap: none.

## 2. Exceptions: independent exhaustive generator

### Method (`vgen.c`)

My generator works by **vertex completion**. It does not glue single triangles at an open edge.

- **State.** The state is a set of *oriented* triangles. Each directed edge is used at most once.
- **Step.** At each step it takes an incomplete vertex v: one with the fewest missing neighbours, ties broken by
  smallest label. It then closes v's whole rotation in one step. The current link of v is a disjoint union of
  directed paths. The program branches over:
  - the cyclic order of these paths;
  - for each gap between consecutive paths, the sequence of neighbours that fills it. Each such neighbour is
    either a *new* vertex, whose degree is taken from the remaining multiset, or an *existing* incomplete vertex
    not yet adjacent to v.
- **Start.** Vertex 0 is a vertex of a chosen degree d0. The default d0 is the maximum degree; `-s d` picks another.
- **Pruning.**
  - A vertex may not have more neighbours than its prescribed degree.
  - A vertex link that closes must be a single cycle of exactly the prescribed length.
  - An optional genus test (disabled with `-DNOGENUS`). Unpinch the partial complex at vertices with several link
    components; then every component of the resulting surface must be planar, i.e. V'−E+F = 2c'−b.
- **Soundness.** At the end every link is one cycle, the faces are coherently oriented, the complex is connected
  and V = n. Σd = 6n−12 then forces E = 3n−6 and F = 2n−4, so χ = 2 and the complex is a sphere.
- **Completeness.** Take any triangulation G in one orientation, starting at a vertex of degree d0. The true
  rotation of the chosen vertex is always among the branches. Placed neighbours that still lack faces must be
  incomplete; unplaced neighbours get new labels in order. So G is reached.
- **Isomorphism classes.** These are counted with a canonical code: the lexicographically smallest BFS rotation
  code over all darts and both orientations. This counts graphs up to isomorphism, reflections included.

### Validation

| test | expected | vgen |
|---|---|---|
| n=12, 5^12 | unique (icosahedron) | 1 class (1 labelled solution) |
| n=13, 5^12 6^1 (only sequence) | none | 0 |
| n=14, 5^12 6^2 | exactly 1 class | 1 class |
| n=14, 5^13 7^1 | none | 0 |
| n=16, 5^12 6^4 | exists | 2 classes |
| all min-deg-5 triangulations, n = 12..24, summed over every degree sequence | OEIS A081621: 1,0,1,1,3,4,12,23,73,192,651,2070,7290 | **1,0,1,1,3,4,12,23,73,192,651,2070,7290** |

The reference values for n ≤ 20 are the ones recorded in this repository (`extension-k1`). Those for n = 21..24 are
the A081621/plantri values as I remember them, since I had no network access. All 13 values agree.

I ran three further consistency checks:

- the full n = 12..22 census with a different start degree (`-s 5`);
- the same census with the genus pruning switched off (`vgen_nogenus`);
- every exceptional sequence with every possible start degree.

All per-sequence class counts were identical in all runs (139 sequences for n = 12..22). The genus test hardly ever
prunes: node counts are almost unchanged. So nothing depends on it.

### Results for the exceptional orders

Every degree sequence with all degrees ≥ 5, Σ(6−d)n_d = 12, n vertices and sp_2 ≤ T(n) comes from my own
enumeration (`seqs.py`). The lists coincide with `data/small_k2.txt` and NOTES.md.

| n | T(n) | sequences with sp_2 ≤ T(n) | triangulations found (all start degrees) | witness at T(n)+1 |
|---|---|---|---|---|
| 15 | 14 | 5^14 8 | 0 | 5^12 6^3 (1 class) |
| 16 | 15 | 5^14 6 8; 5^15 9 | 0; 0 | 5^12 6^4 (2), 5^14 7^2 (1) |
| 17 | 16 | 5^14 6^2 8; 5^15 6 9; 5^15 7 8; 5^16 10 | 0; 0; 0; 0 | 5^12 6^5 (3), 5^13 6^3 7 (1) |
| 19 | 17 | 5^16 6 8^2; 5^17 8 9 | 0; 0 | 5^14 6^4 8 (1), 5^15 6^2 7 8 (1), 5^16 7^2 8 (1) |
| 22 | 19 | 5^18 6 8^3; 5^19 8^2 9 | 0; 0 | e.g. 5^16 6^4 8^2 (29 classes; 588 labelled, as in NOTES) |

So MP(n,5,2) = T(n)+1 for n in X: the lower bound T(n)+1 comes from the search, and the upper bound from the
witness files (Section 3) and from my own witnesses.

Existence at sp_2 = T(n), found by my program and re-checked with `check.py` (`own_witnesses/`):

| n | sequences |
|---|---|
| 12 | 5^12 |
| 14 | 5^12 6^2 |
| 18 | 5^16 8^2 (1 class) |
| 20 | 5^16 6^2 8^2 (3 classes), 5^18 9^2 (1 class) |
| 21 | 5^18 8^3 (1 class) |
| 23 | 5^18 6^2 8^3 (9 classes), 5^19 6 8^2 9 (1 class); 5^19 7 8^3, 5^20 8^2 10 and 5^20 8 9^2 have none |
| 24, 25, 26 (extra) | 5^20 8^4, 5^21 8^3 9, 5^20 6^2 8^4 |

n = 13 has no triangulation with minimum degree 5 (the only sequence, 5^12 6, gives 0).

Every run took seconds. The largest was the full n=23,24 census: 4 minutes on 4 cores.

## 3. Witness and base files

`check.py` is my own code. It checks a face list against conditions (i)–(iii) of Lemma char:

- every edge lies in exactly two faces;
- every vertex link is a single cycle;
- the graph is connected;
- V−E+F = 2.

It then checks minimum degree, F = 2n−4, the `seq` field and sp_2. Negative tests behave as expected: a dropped
face, a wrong face, two disjoint spheres and the 7-vertex torus are all rejected.

All 20 files pass (`check_data.txt`):

| file | degrees | sp_2 | T(n) |
|---|---|---|---|
| witness_n12 | 5^12 | 12 | 12 |
| witness_n14 | 5^12 6^2 | 14 | 14 |
| witness_n15 | 5^12 6^3 | 15 | 14 (+1) |
| witness_n16 | 5^12 6^4 | 16 | 15 (+1) |
| witness_n17 | 5^12 6^5 | 17 | 16 (+1) |
| witness_n18 | 5^16 8^2 | 16 | 16 |
| witness_n19 | 5^14 6^4 8 | 18 | 17 (+1) |
| witness_n20 | 5^16 6^2 8^2 | 18 | 18 |
| witness_n21 | 5^18 8^3 | 18 | 18 |
| witness_n22 | 5^16 6^4 8^2 | 20 | 19 (+1) |
| witness_n23 | 5^18 6^2 8^3 | 20 | 20 |
| witness_n25 | 5^21 8^3 9 | 21 | 21 |
| witness_n28 | 5^23 8^4 9 | 23 | 23 |
| witness_n31 | 5^25 8^5 9 | 25 | 25 |

Base files 24, 26, 27, 29, 34 and 37 each have sp_2 = T(n). For each of them I checked the following:

- The three rings are 18 distinct vertices.
- The pattern satisfies the paper's definition of a band pattern: triple forms, each ring pair in exactly one
  triple, and the link of each a_i and b_i is the required path.
- λ = [8,5,5,8,5,5], which agrees with the file.
- P(R0,R1) ∪ P(R1,R2) are faces of G.
- No cap face meets both R0 and R2.

I then built F_t = φ_t(caps) ∪ ⋃_{k=0}^{1+t} P(R_k,R_{k+1}) exactly as defined in the paper, for t = 0..20. Every
G_t has these properties:

- it is a sphere triangulation of order n+6t with minimum degree 5;
- its degree multiset equals base + t·{5,5,5,5,8,8};
- sp_2(G_t) = T(n+6t).

This covers orders 24..157.

The result holds for all t, not only t ≤ 20. A window [d,d+2] never contains both 5 and 8. So window [5,7] gains 4t,
and every other window gains at most 2t. For the base graph, n5+n6+n7 ≥ T(n0) ≥ sp_2(G_0) by Section 1, so the
window [5,7] is maximal. Hence sp_2(G_t) = T(n0)+4t = T(n0+6t).

## 4. Coverage (`coverage.py`)

- Witnesses: 12, 14–23, 25, 28 and 31, with sp_2 = T(n)+[n∈X].
- Families: 24+6t, 26+6t, 27+6t, 29+6t, 34+6t and 37+6t, with sp_2 = T.

These give every n ≥ 12 with n ≠ 13. The program found no uncovered n in [12, 5000]; the families are periodic
mod 6, so the check extends to all n. The orders below each family's base are the witnesses:

| residue mod 6 | orders covered by witnesses |
|---|---|
| ≡ 4 | 16, 22, 28 |
| ≡ 1 | 19, 25, 31 (13 excluded) |
| ≡ 5 | 17, 23 |
| ≡ 0 | 12, 18 |
| ≡ 2 | 14, 20 |
| ≡ 3 | 15, 21 |

## 5. Insertion lemma for ring length m = 6

The lemma and its proof (paper-k1, Lemmas char, ring, Insertion) are stated and proved for an arbitrary m ≥ 3 and an
arbitrary band pattern. The only uses of m are these:

- In Lemma ring, x_{1,i−1} ≠ x_{1,i+1}, which needs m ≥ 3.
- Each triple contains exactly one ring pair, which follows from the definition.

Nothing depends on m = 4 or 8, or on the λ-values. So the lemma applies verbatim to the m = 6 pattern used here. I
checked that this pattern is a valid band pattern (Section 3).

What does *not* carry over is Corollary cor:family. It assumes half of the λ are 5 and half are 7, whereas here
λ = {5^4, 8^2}. NOTES.md replaces it with the direct window argument. That argument is correct; I wrote it out in
Section 3.

I re-read the proof steps:

- injectivity of φ_t and ψ_t;
- caps avoid R1 (Lemma ring);
- distinctness of members;
- the link of each vertex class;
- connectivity;
- the Euler count.

I found no gap. My explicit construction for t ≤ 20 agrees with it.

## 6. Minor remarks (not errors in the claim)

1. **Planar vs. maximal planar.** NOTES.md says "平面图（等价地，三角剖分）", i.e. planar graphs, *equivalently*
   triangulations. This equivalence is not justified, because adding edges changes degrees. The claim and all the
   searches concern **maximal planar** graphs, which is the definition in CLZ/CSZ and in paper-k1. The lower bound
   holds for all planar graphs with δ ≥ 5. The exceptional values, however, are proved only for triangulations. For
   example, a non-maximal planar graph of order 17 with degrees 5^16 8 (E = 44) would have sp_2 = T(17), and it was
   not searched. The wording should be fixed to "maximal planar graphs".
2. Statements in NOTES.md that the claim does not need were not checked:
   - the 66 band patterns;
   - "n = 25, 28 solutions contain no tube";
   - the n = 24–28 rows beyond existence;
   - the DDS remark.

   For the record, the NOTES table agrees with my results at n = 23–26 where I ran them.
3. The A081621 values for n = 21–24 are quoted from memory, since there was no network access. All other evidence
   is self-contained.

## 7. Exact commands (run in `extension-k2/referee1/`)

```
gcc -O2 -Wall -o vgen vgen.c
gcc -O2 -Wall -DNOGENUS -o vgen_nogenus vgen.c
./vgen 12 5:12 ; ./vgen 13 5:12 6:1 ; ./vgen 14 5:12 6:2 ; ./vgen 14 5:13 7:1 ; ./vgen 16 5:12 6:4
./vgen 16 5:12 6:4 -c | sort -u          # canonical codes -> 2 classes
python3 seqs.py 12 13 14 15 16 17 18 19 20 21 22 23                       # sequences with sp2 <= T(n)
python3 run_all.py count 12 22      > count_d0max.txt                     # census, start = max degree (17 s)
python3 run_all.py count 23 24      > count_d0max_23_24.txt               # census n=23,24 (4 min)
python3 run_all.py count 12 22 -s 5 > count_d05.txt                       # census, start degree 5
VGEN_BIN=vgen_nogenus python3 run_all.py count 12 22 > count_nogenus.txt  # census without genus pruning
python3 run_all.py low 15 16 17 19 22 > low_X.txt
VGEN_BIN=vgen_nogenus python3 run_all.py low 15 16 17 19 22 > low_X_nogenus.txt
# every start degree for every exceptional sequence:
for job in "15 5:14 8:1" "16 5:14 6:1 8:1" "16 5:15 9:1" "17 5:14 6:2 8:1" "17 5:15 6:1 9:1" \
  "17 5:15 7:1 8:1" "17 5:16 10:1" "19 5:16 6:1 8:2" "19 5:17 8:1 9:1" "22 5:18 6:1 8:3" "22 5:19 8:2 9:1"; do
  for d in $(echo $job | tr ' ' '\n' | tail -n +2 | cut -d: -f1); do
    echo -n "$job -s $d: "; ./vgen_nogenus $job -s $d; done; done > low_X_allstarts.txt
python3 -I check.py ../data/*.json > check_data.txt                       # witnesses, bases, G_t for t<=20
python3 -I own_witnesses.py > own_witnesses.txt                           # my own witnesses, re-checked
python3 -I coverage.py > coverage.txt
```

(`run_all.py` reads the binary name from `VGEN_BIN`, default `vgen`. The first `count` runs were made before that
option existed, with the same binary.)

## Files

| file | contents |
|---|---|
| `vgen.c` | generator (vertex completion) |
| `seqs.py` | degree sequences, sp_2, T |
| `run_all.py` | driver |
| `check.py` | face-list, pattern and tube checker |
| `own_witnesses.py`, `own_witnesses/` | my own witnesses |
| `coverage.py` | coverage check |
| `*.txt` | outputs of the commands above |
