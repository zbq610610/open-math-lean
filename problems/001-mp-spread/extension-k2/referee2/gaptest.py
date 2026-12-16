# Does checkwit.py's charcheck accept a disconnected complex (sphere + torus, chi = 2+0)?
import json, sys
ico=json.load(open(sys.argv[1]))['faces']
# 7-vertex Moebius-Kantor/Csaszar torus: faces {i,i+1,i+3},{i,i+2,i+3} mod 7, relabelled 100..106
tor=[[100+i%7,100+(i+1)%7,100+(i+3)%7] for i in range(7)]+[[100+i%7,100+(i+2)%7,100+(i+3)%7] for i in range(7)]
json.dump({'seq':'x','faces':ico+tor},open('fake_sphere_plus_torus.json','w'))
