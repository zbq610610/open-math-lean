import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chk import *
E={14,15,17,18,22,26}
files={n:'small_n%d.json'%n for n in range(14,30)}
files[15]='small_n15_k1.json'; files[17]='small_n17_k1.json'
files.update({30:'n30_57_example.json',31:'base_n31.json',32:'base_n32.json',33:'base_n33.json',34:'n34_57_example.json',38:'n38_57_tube8_example.json',42:'n42_57_tube8_example.json'})
table={12:{5:12},14:{5:12,6:2},15:{5:12,6:3},16:{5:14,7:2},17:{5:13,6:3,7:1},18:{5:14,6:2,7:2},19:{5:15,6:1,7:3},20:{5:16,7:4},21:{5:16,6:1,7:4},22:{5:16,6:2,7:4},23:{5:17,6:1,7:5},
24:{5:18,7:6},25:{5:18,6:1,7:6},26:{5:18,6:2,7:6},27:{5:20,7:6,8:1},28:{5:20,7:8},29:{5:20,6:1,7:8},30:{5:21,7:9},31:{5:22,7:8,8:1},32:{5:22,7:10},33:{5:22,6:1,7:10},34:{5:23,7:11},38:{5:25,7:13},42:{5:27,7:15}}
for n,f in sorted(files.items()):
    F=load(f); deg,msg=char(F); assert msg=='ok',(f,msg)
    c=dict(Counter(deg.values()))
    s=sp1(deg)
    print(n,f,len(deg)==n, c==table[n], s, T(n)+(n in E), 'OK' if (len(deg)==n and c==table[n] and s==T(n)+(n in E)) else 'BAD')
for n,d in table.items():
    assert sum(d.values())==n and sum((6-k)*v for k,v in d.items())==12, n
# decomposition
for n in range(35,100000):
    if n%4!=2:
        n0={3:31,0:32,1:33}[n%4]; t=(n-n0)//4; assert t>=1 and n0+4*t==n
    elif n%8==6: t=(n-38)//8; assert t>=0 and 38+8*t==n
    else: t=(n-42)//8; assert t>=0 and 42+8*t==n, n
print('decomp ok')
