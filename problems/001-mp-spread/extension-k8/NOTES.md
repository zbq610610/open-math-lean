# k=8 (window [a,a+8]), delta=5 — working notes

Result (paper-k8, not yet reviewed): MP(n,5,8) = T8(n) + [21 <= n <= 26] for n >= 12, n != 13;
{5,14}-triangulations exist iff p != 1.

- T8(n) = ceil((8n+12)/9); s(n) = 9*T8 - 8n - 12 ≡ n+6 (mod 9). s=0 iff n ≡ 3 (mod 9): then every graph with
  sp_8 = T8 is a pure {5,14}-triangulation, n = 12+9p, 5^(12+8p) 14^p.
- Small orders (run_small.sh, data/small_k8_a.txt): n=12..33 exhaustive; no realisation at T8 for n = 21..26
  (n=21 is pure p=1). n=30 is pure p=2 (exists).
- n=39 (pure p=3): 5^36 14^3 EXISTS (vgen, wit/w8_n39_5-36_14-3.json, sp-T 0). Unlike k=5,6,7.
  Mondello-Panov: theta-1 = 9/5, distance (p+3)/5 >= 1, excludes only p=1.
- Witnesses (wit/): n=27..35, 39..42, all sp-T 0. The exhaustive runs for n=34..42 were stopped (not needed:
  every order there has a witness at T8).
- Band patterns ring length 9: 218709; pattern graph pg8.pkl: 1134 patterns on cycles, shortest cycle 1
  (tubecycles_k.py 8 9); every base found uses a 2-cycle (period 18: +16 fives, +2 fourteens).
- capbuild run 1 (sources: k7 bases/witnesses, k8 witnesses n=27..33; TMAX=1): 20 bases, orders 36-38, 43-56,
  63-65. Run 2 (run-1 sources plus the 20 bases, MODT=18 TARGET=3,4,5,6, TMAX=2; stopped once the residues were found)
  adds 57-60, 75-78, 93-96, 111; 33 bases in all. Run 3 (k8 witnesses incl. n=39 and k8 bases) was stopped
  before it found anything.
  verifybase8_out.txt: 132 graphs (j<=3), 0 bad. Every residue mod 18 has a base; 48 = 5^44 14^4 (p=4) and
  57 = 5^52 14^5 (p=5) give every p >= 4.
- No-genus rerun for the exceptions: compile extension-k5/vgen64.c with -DNOGENUS (here /tmp/k1/vg/vgen_ng64),
  VGEN=<that binary> ./run_small.sh 21 22 23 24 25 26 > data/small_k8_exc_nogenus.txt: 45 sequences, none realised.
