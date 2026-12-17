# k=8 (window [a,a+8]), delta=5 — working notes (not reviewed)

- T8(n) = ceil((8n+12)/9); s(n) = 9*T8 - 8n - 12 ≡ -8n-12 ≡ n-3 (mod 9). s=0 iff n ≡ 3 (mod 9): then every
  graph with sp_8 = T8 is a pure {5,14}-triangulation, n = 12+9p, 5^(12+8p) 14^p.
- Small orders (run_small.sh, data/small_k8_*.txt): n=12..33 done; no realisation at T8 for n = 13 (no graph),
  21..26. n=21 is pure p=1 (none). n=30 is pure p=2 (exists).
- n=39 (pure p=3): 5^36 14^3 EXISTS (vgen, wit/w8_n39_5-36_14-3.json, sp-T 0). Unlike k=5,6,7, the first odd p
  is realised. (Mondello-Panov: theta-1 = 9/5, distance (p+4)/5 >= 1, excludes nothing beyond p=1 equality.)
- Band patterns ring length 9: 218709; pattern graph pg8.pkl: 1134 patterns on cycles, shortest cycle 1
  (tubecycles_k.py 8 9), but every base found so far uses a 2-cycle (period 18, +16 fives, +2 fourteens).
- capbuild run 1 (sources: k7 bases/witnesses, k8 witnesses n=27..33; TMAX=1): 20 bases, orders 36-38, 43-56,
  63-65; verifybase8_out.txt: 80 graphs (j<=3), 0 bad. Residues mod 18 still missing: 3, 4, 5, 6.
- capbuild runs 2/3 target residues 3,4,5,6 mod 18 (run 3 includes the n=39 {5,14} graph as a source).
