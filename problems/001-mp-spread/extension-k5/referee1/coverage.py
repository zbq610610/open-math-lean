"""Coverage of the upper bounds in Theorem main / Prop plus1, from the objects verified in
base_check.py (families n0+12j), wit_check.py (single witnesses) and seq_check.py (data at n<=34)."""
import pickle, sys
sys.path.insert(0, '.')
import r1lib as L
S = pickle.load(open('/tmp/r1_bases.pkl', 'rb'))  # (slack, n0) -> Counter
fam0 = sorted(n0 for (s, n0) in S if s == 0); fam1 = sorted(n0 for (s, n0) in S if s == 1)
print('bases (slack 0):', len(fam0), fam0)
print('bases_plus1 (slack 1):', fam1)
def fmt(c): return ' '.join('%d^%d' % (d, c[d]) if c[d] > 1 else '%d' % d for d in sorted(c))
print('residue table (smallest base per residue mod 12):')
for r in range(12):
    b = [n for n in fam0 if n % 12 == r]
    print('  %2d: %s' % (r, ('%d  %s' % (b[0], fmt(S[(0, b[0])]))) if b else 'none'))
data_T5 = {12, 14, 15, 16, 17, 24, 25, 26, 27, 28, 29, 34}          # seq_check.py: realisable at T5
wit_T5 = {36, 37, 38, 39, 40, 41, 45, 46, 55, 56, 57}               # wit_check.py: sp5 = T5
data_T5p1 = set(range(18, 24)) | set(range(30, 34))                 # seq_check.py T5+1 witnesses
fuller = {n for n in range(12, 24) if n != 13}                      # 5^12 6^(n-12), sp5 = n <= T5+1 iff n <= 23
assert all(n <= L.T5(n) + 1 for n in fuller)
N = 600
T5ok = {n for n in range(12, N) if n in data_T5 or n in wit_T5 or any(n >= b and (n - b) % 12 == 0 for b in fam0)}
P1ok = T5ok | data_T5p1 | fuller | {n for n in range(12, N) if any(n >= b and (n - b) % 12 == 0 for b in fam1)}
print('n in [12,%d) with no construction at <= T5+1:' % N, sorted(set(range(12, N)) - P1ok))
noT5 = sorted(set(range(12, N)) - T5ok - {13})
print('n in [12,%d), n!=13, with no construction at T5, not = 6 mod 12:' % N, [n for n in noT5 if n % 12 != 6])
print('                                 ... and = 6 mod 12:', [n for n in noT5 if n % 12 == 6][:8], '...')
# Theorem main (2) list as printed
claimed = {12} | set(range(14, 18)) | set(range(24, 30)) | set(range(34, 42)) | {n for n in range(45, N) if n % 12 != 6}
print('Theorem main(2) claimed set minus constructed set:', sorted(claimed - T5ok))
# what the proof of Thm main(2) says: 35-41 and 47-53 are bases; check
print('35..41 all bases?', all(n in fam0 for n in range(35, 42)), ' 47..53 all bases?', all(n in fam0 for n in range(47, 54)))
print('needed from wit/ beyond bases for n>=45:', sorted(n for n in range(45, 100) if n % 12 != 6 and not any(n >= b and (n - b) % 12 == 0 for b in fam0)))
# Prop plus1 exactly as its proof is written: n<=34 data + fullerene duals, split families 42,43,44,54,
# and the families of Table tab:families (first base per residue) -- no wit/ files, no other bases.
first = {}
for b in fam0: first.setdefault(b % 12, b)
P1proof = (data_T5 | data_T5p1 | fuller | {n for n in range(12, N) if any(n >= b and (n - b) % 12 == 0 for b in [42, 43, 44, 54])}
           | {n for n in range(12, N) if n % 12 in first and n >= first[n % 12]})
print('Prop plus1 as written (Table families + splits + n<=34): uncovered', sorted(set(range(12, N)) - P1proof - {13}))
