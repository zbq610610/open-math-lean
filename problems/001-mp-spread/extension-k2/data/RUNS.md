# Runs (2026-12-16)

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

## findtube.py on each base file (t <= 30)
```
5^20 8^4 tube [[19, 18, 16, 15, 22, 23], [8, 7, 6, 14, 21, 17], [0, 5, 13, 20, 10, 1]] lambda (8, 5, 5, 8, 5, 5) family t<=30 ok
5^20 6^2 8^4 tube [[6, 7, 8, 10, 20, 15], [0, 1, 9, 18, 14, 5], [2, 11, 12, 13, 4, 3]] lambda (8, 5, 5, 8, 5, 5) family t<=30 ok
5^22 8^5 tube [[5, 4, 3, 11, 12, 13], [0, 2, 9, 20, 14, 6], [1, 10, 16, 15, 7, 8]] lambda (8, 5, 5, 8, 5, 5) family t<=30 ok
5^22 6^2 8^5 tube [[20, 22, 23, 26, 27, 25], [8, 21, 24, 19, 18, 7], [10, 12, 11, 6, 0, 1]] lambda (8, 5, 5, 8, 5, 5) family t<=30 ok
5^27 8^6 9^1 tube [[12, 17, 16, 15, 14, 13], [6, 11, 10, 9, 8, 7], [0, 5, 4, 3, 2, 1]] lambda (8, 5, 5, 8, 5, 5) family t<=30 ok
5^29 8^7 9^1 tube [[1, 2, 7, 8, 3, 4], [6, 12, 13, 9, 5, 0], [17, 14, 15, 10, 11, 16]] lambda (8, 5, 5, 8, 5, 5) family t<=30 ok
```
