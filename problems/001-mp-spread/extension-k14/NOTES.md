# k=14 (window [a,a+14]), delta=5 — working notes (started 2026-12-30, partial, unreviewed)

- T14(n) = ceil((14n+12)/15); large degree 20 (= 5+15), ring length 15; c(d) = d-5 (d <= 19), d-20 (d >= 20).
  s(n) = 15 T14 - 14n - 12 = n+3 (mod 15); nb = n - T14 = (n-12-s)/15 vertices of degree >= 20.
- KEY (by hand, Mondello-Panov): degree 20 has theta = 4, theta-1 = 3 an integer. For a triangulation with
  sp_14 <= T14(n), take the integer vector with 0 at the small cone points and 3 at the big ones: distance s/5,
  coordinate sum = 3 nb = nb (mod 2).
  * nb odd and s <= 4: distance < 1 with odd sum -> impossible. These are exactly n = 27..31 (mod 30).
  * nb even and s = 1: move the vertex with c = 1 to the other neighbouring integer: distance 4/5 -> impossible.
    These are n = 13 (mod 30), n >= 43.
  So MP(n,5,14) >= T14+1 for n = 27,...,31 (mod 30) and n = 13 (mod 30), n >= 43 (infinitely many, by hand).
  Confirmed by extension-k9/tools/mp_filter.py for n = 27..160 (all sequences excluded exactly at these n).
  Pure {5,20} (s=0): odd p impossible; even p: distance exactly 1 (equality, coaxial holonomy only).
  (Compare k=9, big degree 15, theta = 3: the n = 3 (mod 10) exceptions of paper-k9 are of the same kind.)
