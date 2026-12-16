"""Save one witness: run vgen64 -1 -f on a degree sequence and store faces as JSON.
Usage: python3 savewit4.py /abs/vgen n d:c ... > data/witness4_n<n>.json"""
import sys, subprocess, json
exe=sys.argv[1]; args=sys.argv[2:]
r=subprocess.run([exe]+args+['-1','-f'],capture_output=True,text=True,timeout=20000)
fl=[l for l in r.stdout.splitlines() if l.startswith('FACES')]
if not fl: sys.exit('no solution: '+r.stdout[-200:])
faces=[list(map(int,x.split(','))) for x in fl[0].split()[1:]]
seq=' '.join(a.replace(':','^') for a in args[1:])
print(json.dumps({'seq':seq,'faces':faces,'found_by':'vgen '+' '.join(args)+' -1 -f (first solution)'}))
