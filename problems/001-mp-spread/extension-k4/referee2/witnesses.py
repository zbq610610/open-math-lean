"""Referee-2: check Table 2 against witness files, and size of the complement H \\ D of each disc."""
import json, glob, sys, itertools
sys.argv = ['x', '1']
exec(open('/home/user/open-math-lean/problems/001-mp-spread/extension-k4/referee2/rebuild.py').read().split("bad = 0")[0])
from collections import Counter
TAB2 = {12: '5^12', 15: '5^12 6^3', 17: '5^12 6^5', 19: '5^12 6^7', 20: '5^12 6^8', 21: '5^12 6^9', 22: '5^20 10^2', 23: '5^19 6^2 9^1 10^1', 24: '5^20 6^2 10^2', 14: '5^12 6^2'}
for f in sorted(glob.glob(DATA + 'witness4_n*.json'), key=lambda s: int(s.split('_n')[1].split('.')[0])):
    js = json.load(open(f)); F = [tuple(x) for x in js['faces']]
    ok, msg = sphere_test(F); dg = degs_of(F); n = len(dg); c = Counter(dg.values())
    e = sp4(list(dg.values())) - T4(n)
    flag = ''
    if n in TAB2: flag = 'TABLE2 match' if fmt(c) == TAB2[n] else 'TABLE2 MISMATCH (%s)' % TAB2[n]
    print(n, fmt(c), msg, 'mindeg', min(dg.values()), 'sp-T4', e, 'eps', eps(n), 'OK' if ok and e == eps(n) and min(dg.values()) == 5 else 'BAD', flag)
print('\ncomplements H \\ D:')
for r in [3, 4, 5, 6, 7, 8, 9, 0, 1]:
    js = json.load(open(DATA + 'family4_mod%d.json' % r)); rec = js['recipe']
    src = js['found_by'].split('disc of data/')[1].split(' ')[0]
    H = [tuple(x) for x in json.load(open(DATA + src))['faces']]
    Bs = set(frozenset(x) for x in rec['B'])
    comp = [f for f in H if frozenset(f) not in Bs]
    print('r=%d H=%s |H faces|=%d |D|=%d |H\\D|=%d  H\\D=%s Bcyc=%s map=%s' % (r, src, len(H), len(rec['B']), len(comp), comp if len(comp) <= 12 else '...', rec['Bcyc'], rec['map']))
