"""Referee 4: re-run the command recorded in the field found_by of each witness file (tri_init, no INIT, first
solution) and compare the first solution's face list with the stored one.  Usage: python3 repro_found_by.py ./tri_init_r4 ../data/witness_n*.json"""
import sys, json, os, subprocess
exe = sys.argv[1]
for fn in sys.argv[2:]:
    d = json.load(open(fn)); fb = d['found_by']
    assert fb.startswith('tri_init ') and '(no INIT), first solution' in fb
    args = fb.split('tri_init ')[1].split(' (no INIT)')[0].split()
    try:
        r = subprocess.run([exe] + args, capture_output=True, text=True, timeout=300,
                           env=dict(os.environ, FACES='1', STOP1='1'))
        line = r.stdout.strip().splitlines()[0]
        faces = [list(map(int, x.split(','))) for x in line.split('|')[1].split()]
        print(os.path.basename(fn), args, 'identical face list' if faces == d['faces'] else
              ('same face set' if sorted(map(sorted, faces)) == sorted(map(sorted, d['faces'])) else 'DIFFERENT'))
    except subprocess.TimeoutExpired:
        print(os.path.basename(fn), args, 'timeout 300s')
