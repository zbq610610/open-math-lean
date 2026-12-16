# Runs (2026-12-16, rerun after review C3)

The base files were last rewritten on 2026-12-16 only to add the field `found_by`; faces and rings are unchanged.

## python3 checkwit.py data/*.json
```
data/base_n24.json n 24 degrees 5^20 8^4 sp2 20 want 20 ok
data/base_n26.json n 26 degrees 5^20 6^2 8^4 sp2 22 want 22 ok
data/base_n27.json n 27 degrees 5^22 8^5 sp2 22 want 22 ok
data/base_n29.json n 29 degrees 5^22 6^2 8^5 sp2 24 want 24 ok
data/base_n34.json n 34 degrees 5^27 8^6 9^1 sp2 27 want 27 ok
data/base_n37.json n 37 degrees 5^29 8^7 9^1 sp2 29 want 29 ok
data/witness_n12.json n 12 degrees 5^12 sp2 12 want 12 ok
data/witness_n14.json n 14 degrees 5^12 6^2 sp2 14 want 14 ok
data/witness_n15.json n 15 degrees 5^12 6^3 sp2 15 want 15 ok
data/witness_n16.json n 16 degrees 5^12 6^4 sp2 16 want 16 ok
data/witness_n17.json n 17 degrees 5^12 6^5 sp2 17 want 17 ok
data/witness_n18.json n 18 degrees 5^16 8^2 sp2 16 want 16 ok
data/witness_n19.json n 19 degrees 5^14 6^4 8^1 sp2 18 want 18 ok
data/witness_n20.json n 20 degrees 5^16 6^2 8^2 sp2 18 want 18 ok
data/witness_n21.json n 21 degrees 5^18 8^3 sp2 18 want 18 ok
data/witness_n22.json n 22 degrees 5^16 6^4 8^2 sp2 20 want 20 ok
data/witness_n23.json n 23 degrees 5^18 6^2 8^3 sp2 20 want 20 ok
data/witness_n25.json n 25 degrees 5^21 8^3 9^1 sp2 21 want 21 ok
data/witness_n28.json n 28 degrees 5^23 8^4 9^1 sp2 23 want 23 ok
data/witness_n31.json n 31 degrees 5^25 8^5 9^1 sp2 25 want 25 ok
files 20 bad 0
```

## python3 verifybase.py 30 data/base_n*.json  (stored rings, P6 as printed in the paper)
```
data/base_n24.json stored rings [[14, 21, 17, 8, 7, 6], [20, 10, 1, 0, 5, 13], [9, 2, 3, 4, 12, 11]] P6 bands present and G_t ok for t<=30
data/base_n26.json stored rings [[10, 20, 15, 6, 7, 8], [18, 14, 5, 0, 1, 9], [13, 4, 3, 2, 11, 12]] P6 bands present and G_t ok for t<=30
data/base_n27.json stored rings [[6, 5, 4, 12, 13, 14], [0, 3, 11, 20, 15, 7], [2, 9, 10, 16, 8, 1]] P6 bands present and G_t ok for t<=30
data/base_n29.json stored rings [[25, 27, 26, 21, 23, 22], [19, 24, 10, 8, 20, 18], [12, 1, 0, 7, 6, 11]] P6 bands present and G_t ok for t<=30
data/base_n34.json stored rings [[5, 4, 3, 7, 2, 1], [9, 8, 12, 6, 0, 10], [13, 17, 16, 11, 15, 14]] P6 bands present and G_t ok for t<=30
data/base_n37.json stored rings [[3, 4, 5, 0, 1, 2], [9, 10, 11, 6, 7, 8], [15, 16, 17, 12, 13, 14]] P6 bands present and G_t ok for t<=30
bad 0
```
