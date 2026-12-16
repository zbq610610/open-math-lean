"""Save one witness per order: run tri_seq (FACES=1, first solution) on a degree sequence and store faces.
Usage: python3 savewit.py /abs/tri_init n d:c ... > data/witness_n<n>.json"""
import sys, os, subprocess, json
exe=sys.argv[1]; args=sys.argv[2:]
r=subprocess.run([exe]+args,capture_output=True,text=True,env=dict(os.environ,FACES='1',STOP1='1'),timeout=3000)
line=r.stdout.strip().splitlines()[0]; seq,fs=line.split('|')
print(json.dumps({'seq':seq.strip(),'faces':[list(map(int,x.split(','))) for x in fs.split()],'found_by':'tri_init '+' '.join(args)+' (no INIT), first solution'}))
