# Which file is which witness (paper-k1, Table "Witness graphs")

| n | file | how it was found |
|---|---|---|
| 12 | none (the icosahedron) | |
| 14, 16, 18–29 | `small_n<n>.json` | local search (simulated annealing) |
| 15 | `small_n15_k1.json` | exhaustive search `independent/tri_seq.c` (dual of the fullerene C26) |
| 17 | `small_n17_k1.json` | exhaustive search `independent/tri_seq.c` |
| 30 | `n30_57_example.json` (all classes: `n30_57_classes.txt`) | `independent/tri.c`, restricted to degrees 5 and 7, exhaustive |
| 31, 32, 33 | `base_n31.json`, `base_n32.json`, `base_n33.json` (contain a P4 tube) | local search |
| 34 | `n34_57_example.json` | `independent/tri64full.c`, degrees 5 and 7, stopped at the first solution |
| 38 | `n38_57_tube8_example.json`, `n38_57_tube8_labelled.txt` (contain a P8 tube) | `independent/tri64_tube_nv.c`, completions of a prescribed tube, stopped at the first solution |
| 42 | `n42_57_tube8_example.json`, `n42_57_tube8_labelled.txt` (contain a P8' tube) | as for 38 |

Tube labelling in the tube files: R0 = 0..m-1, R1 = m..2m-1, R2 = 2m..3m-1.

Superseded files (kept for the record; they do not reach the final value): `small_n30.json` and `base_n30_x.json` (sp1 = 22 at n = 30), `base_n34_x.json` (sp1 = 24 at n = 34). `base_n35.json` is a spare base graph that is not used in the paper.
