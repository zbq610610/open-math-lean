# k=11 (window [a,a+11]), delta=5 — working notes (started 2026-12-18, partial, unreviewed)

- T11(n) = ceil((11n+12)/12); s(n) = 12*T11 - 11n - 12 ≡ n (mod 12), with s(n) = sum c(d) n_d,
  c(d) = d-5 (d <= 16), d-17 (d >= 17). s = 0 iff n ≡ 0 (mod 12): then sp_11 = T11 forces a pure
  {5,17}-triangulation, n = 12+12p, 5^(12+11p) 17^p. p = 1 (n=24): one vertex of degree not divisible by 5,
  impossible (paper-k9, lem:one). Mondello-Panov: theta-1 = 12/5, distance (2p+1)/5, excludes only p = 1.
- Small orders (run_small.sh; data/small_k11_a.txt, n = 12..29, complete): no realisation at T11 for
  n = 24..29 (and n = 13); each realised at T11+1 (5^12 6^(n-12)).
  sequences/realisable: 12:1/1 14:2/1 15:3/1 16:5/2 17:7/2 18:11/4 19:15/7 20:22/9 21:30/15 22:42/19
  23:56/29 24:1/0 25:2/0 26:4/0 27:7/0 28:12/0 29:19/0.
  Exhaustive runs for n >= 30 are not needed where a witness at T11 exists, and were stopped.
- No-genus reruns (vgen_ng64): n = 24..29 data/small_k11_exc_nogenus.txt (45 sequences, none realised);
  the n = 37 and n = 48 sequences data/n37_n48_nogenus.txt (none realised).
- Witnesses (wit/, tools/chk11.py): family 5^(11r+12) 6^(n-12-12r) 17^r, r = floor((n-12)/12), at T11 for every
  n = 30..64 except n = 37 and n = 48.
- n = 48 (pure {5,17}, p = 3): 5^45 17^3 has NO realisation (complete vgen64 run,
  data/wit/vgen_48_5-45_17-3.txt). Like {5,11}, {5,12}, {5,13} with p = 3 (k = 5, 6, 7) and unlike {5,14},
  {5,15}, {5,16} (k = 8, 9, 10). So MP(48,5,11) = T11+1 (realised: 5^34 6^12 17^2, wit/).
  p = 4 (n = 60, 5^56 17^4) exists. p = 5 (n = 72) is beyond vgen64 (MAXN 64): open.
- n = 37 (s = 1): the only sequences at T11 are 5^34 6 17^2 and 5^35 17 18; both have NO realisation
  (data/wit/vgen_37_*.txt, complete runs). So MP(37,5,11) = T11+1 (realised: 5^23 6^13 17, wit/).
  Mondello-Panov allows both sequences, so this is a combinatorial obstruction.
- So far (computer-assisted, unreviewed): MP(n,5,11) = T11 + [24 <= n <= 29 or n in {37, 48}] for
  12 <= n <= 64, n != 13.
- Pattern graph, ring length 12 (extension-k9/tools/build_pg_par.py 11, data/build_pg_par_11.txt, 20 min on
  4 cores): 16224792 band patterns, 2880 on cycles, 34560 arcs, no loops (period 24: +22 fives, +2 seventeens).
  Installed as extension-k6/pg11.pkl (not committed).
- capbuild (KWIN=11, from scratch directories with a link wit -> extension-k11/wit, so sources are recorded as
  wit/...): run a (TMAX=1, wit n=30..47), run b (TMAX=1, wit n=49..64), run c (TMAX=2, MODT=24 TARGET=0,12,
  sources n=36,37,48,60,61: found nothing), run e (TMAX=2, MODT=24 TARGET=1..7,13..17 NMAX=120, wit n=30..36,
  50..59); logs data/capbuild11_run_*.txt. bases/: 28 files (46, 47, 53..60, 62..71, 73..79, 83).
  verifybase (J=3): data/verifybase11_out.txt, 112 graphs, 0 bad.
- Smallest base per residue mod 24: 1:73 2:74 3:75 4:76 5:53 6:54 7:55 8:56 9:57 10:58 11:59 12:60 14:62 15:63
  16:64 17:65 18:66 19:67 20:68 21:69 22:46 23:47. Base 60 = 5^56 17^4 (pure p=4), so every even p >= 4 exists.
- Still open: residue 0 mod 24 (n = 72, 96, ...: pure {5,17} with odd p >= 5) and residue 13 mod 24 for
  n >= 85 (n = 37 is an exception, n = 61 is not). Run f (TMAX=2, MODT=24 TARGET=13 NMAX=140, sources wit n=49,60,61,62; data/capbuild11_run_f.txt) found
  nothing. Run g (TMAX=1, TARGET=0,13, sources the bases) was started. Run h (SLACK=1, TARGET=0,13, for upper bounds T11+1)
  needed more than 10 GB twice (first time killed by the system, second time stopped by me): capbuild_k.py keeps,
  for every pattern on a cycle (2880 here), a list of (cap, orientation, ring) entries, and with SLACK=1 far more
  caps qualify. extension-k9/tools/capbuild_lean.py (tables keep only cap and orientation indices) still grew past
  8 GB on this run (sources n=37,48,60,61, SLACK=1) and was stopped. Run g (bases as sources, TMAX=1) died without
  output, most likely from the same memory limit. Run j (capbuild_lean, TMAX=1, MODT=24 TARGET=0,13 NMAX=130,
  sources the bases of orders 53..69; data/capbuild11_run_j.txt) built 19684 caps and was stopped at the end of the
  session before it finished the pairing step. Next: filter caps by what the target residues allow before the
  tables are built, or run the sides separately.
- Literature: DDS2011 Theorem 3 (three b-gons only for b ≡ 2,4,5,6,8 mod 10) excludes p = 3 for b = 17 without
  computer; for k=12 (b=18 ≡ 8) their maps exist but need not be 3-connected, and our search found no
  {5,18}-triangulation with p = 3.
- Status: MP(n,5,11) = T11 + [24 <= n <= 29 or n in {37, 48}] for n <= 71, and = T11 for every n >= 65 with
  n mod 24 not in {0, 13} (computer-assisted, unreviewed).

## 2026-12-26
- New search programs: extension-k9/tools/capbuild_lean2.py (first records which (cap size, excess) pairs occur,
  then keeps only caps that can complete an admissible order) and capbuild_np.py (same, numpy scan). On the k=10
  run c they find the same orders, sequences and walks (tables 242 entries instead of 54450).
- Run k (capbuild_np, SLACK=1, MODT=24 TARGET=0,13 NMAX=130, TMAX=1, sources wit n=30..64): T11+1 bases of orders
  48, 72 (n ≡ 0 mod 24) and 61, 85 (n ≡ 13 mod 24), in bases_plus1/; SLACK=1 verifybase (J=3):
  data/verifybase11_plus1_out.txt, 16 graphs, 0 bad. Hence MP(n,5,11) <= T11+1 for every n ≡ 0, 13 (mod 24).
- Runs l (TARGET=13) and m (TARGET=0), SLACK=0, TMAX=2, NMAX=140, same sources: no (cap size, excess) pair
  combination is admissible at all ("wanted pairs 0 0"), so this construction gives no T11 base for these residues.
- Status (computer-assisted, unreviewed): MP(n,5,11) = T11+1 for 24 <= n <= 29 and n in {37, 48}; = T11 for all other
  n with n mod 24 not in {0, 13} or n <= 71; for n ≡ 0 (mod 24), n >= 72: T11 iff a {5,17}-triangulation with
  p = (n-12)/12 (odd) exists, else T11+1; for n ≡ 13 (mod 24), n >= 85 (now n >= 133, see below): T11 iff a triangulation with degree sequence
  5^(11r+12) 6 17^r or 5^(11r+13) 17^(r-1) 18 exists, r = (n-13)/12, else T11+1.

- Larger orders (same day): vgen64.c with MAXN 120 (/tmp/k1/vg/vgen120; same node counts as vgen64 at n=37, 61).
  n = 85: 5^78 6 17^6 EXISTS, n = 109: 5^100 6 17^8 EXISTS (wit/, data/wit/), so MP = T11 at 85 and 109.
  extension-k9/tools/find_band.py finds no band (two 12-cycles with a band on a cycle of the pattern graph) in
  either graph, so they do not give families; it does find one in bases/capbase11_n60.json (check).
  n = 72 (5^67 17^5, p=5, about 62 min) and n = 96 (5^89 17^7, p=7, about 45 min): vgen120 -1 stopped by timeout
  without finishing (no output).
  Open now: n ≡ 0 (mod 24), n >= 72, and n ≡ 13 (mod 24), n >= 133.
