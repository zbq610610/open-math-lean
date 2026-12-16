"""Referee 4 misc: (1) sequences with sp_2 <= T(n), my own enumeration, compared with data/small_k2.txt and Table 2;
(2) no cap face meets both R0 and R2 in the base files; (3) residue coverage of the proof of Theorem 1."""
import json, glob, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from holefill import all_sequences
T = lambda n: -(-(2 * n + 12) // 3)
sp = lambda s: max(sum(s.get(d + j, 0) for j in range(3)) for d in range(5, 60))
fmt = lambda s: ' '.join('%d:%d' % x for x in sorted(s.items()))
small = open('../data/small_k2.txt').read()
listed = {}
for blk in small.split('== n=')[1:]:
    n = int(blk.split()[0]); listed[n] = sorted(re.findall(r'^\d+ (.*?) labelled', blk, re.M))
for n in range(12, 27):
    mine = sorted(fmt(s) for s in all_sequences(n) if sp(s) <= T(n))
    print(n, 'T', T(n), 'mine', mine, '| small_k2.txt', 'same' if listed.get(n) and sorted(listed[n]) == mine else listed.get(n, 'not run'))
for fn in sorted(glob.glob('../data/base_n*.json')):
    d = json.load(open(fn)); R0, R1, R2 = map(set, d['rings'])
    print(os.path.basename(fn), 'faces meeting both R0 and R2:', sum(1 for f in d['faces'] if R0 & set(f) and R2 & set(f)),
          '(includes band faces? R0 and R2 never share a band face)')
wit = {12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 25, 28, 31}; base = [24, 26, 27, 29, 34, 37]
unc = [n for n in range(12, 20001) if n != 13 and n not in wit and not any(n >= b and (n - b) % 6 == 0 for b in base)]
print('uncovered n in [12,20000]:', unc)
