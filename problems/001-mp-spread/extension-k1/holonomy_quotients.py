import sys
def mul(a,b,N):  # Eisenstein (x+y w)(u+v w), w^2=-1-w
    x,y=a;u,v=b
    return ((x*u - y*v)%N, (x*v+y*u - y*v)%N)
def solve(N, maxb=8):
    Z=(1,1); pw=[(1,0)]
    for i in range(5): pw.append(mul(pw[-1],Z,N))
    def comp(g,h):  # g∘h : x -> zg(zh x + th)+tg
        (tg,rg),(th,rh)=g,h
        t=mul(pw[rg],th,N); t=((t[0]+tg[0])%N,(t[1]+tg[1])%N)
        return (t,(rg+rh)%6)
    T=[(x,y) for x in range(N) for y in range(N)]
    Cp=[(t,1) for t in T]; Cm=[(t,5) for t in T]
    e=((0,0),0)
    res={}
    # sets reachable: after b copies of Cm and a copies of Cp; a=b+12
    S={e}
    Sb=[S]
    for b in range(1,maxb+1):
        S={comp(s,c) for s in S for c in Cm}; Sb.append(S)
    for b in range(0,maxb+1):
        S=Sb[b]
        for i in range(b+12): S={comp(s,c) for s in S for c in Cp}
        res[b]= e in S
    return res
for N in [2,3,4,6,8]:
    print(N, solve(N, 6), flush=True)
