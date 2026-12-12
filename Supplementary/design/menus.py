import math as m, random, subprocess
from math import pi,ceil,log,sin
def gap(t):
    return max(b-a for a,b in zip(t,t[1:]+[t[0]+pi]))
def design(D,c):
    K=ceil(c*D/log(D))
    u=[pi*j/K for j in range(K)]
    a=K//2
    while m.gcd(a,K-a)!=1:a-=1
    b=K-a
    rng=random.Random(D*1000+K)
    def jit(amp):return sorted([(j+rng.uniform(-amp,amp))*pi/K%pi for j in range(K)])
    menus=dict(grid=u,random=sorted(rng.random()*pi for j in u),jitter=jit(.25),golden=sorted(pi*((j*(m.sqrt(5)-1)/2)%1) for j in range(K)),two=sorted(set([j*pi/a for j in range(a)]+[(2*j+1)*pi/(2*b) for j in range(b) if ((2*j+1)*a)%(2*b)])))
    # Distinct settings only. Repair coincident grids by a quarter-spacing shift if needed.
    if len(menus['two'])<K:
        shift=next(q for q in range(3,100) if a%q)
        menus['two']=sorted([j*pi/a for j in range(a)]+[(j+1/shift)*pi/b for j in range(b)])
    def score(t):
        return max(abs(sum(m.cos(2*d*x) for x in t)+1j*sum(m.sin(2*d*x) for x in t))/K for d in range(1,D))
    candidates=[menus['jitter']]+[jit(v) for v in (.12,.18,.23,.29,.35,.4,.45) for _ in range(3)]
    menus['selected']=min((t for t in candidates if gap(t)<=1.5*pi/K+1e-12),key=score)
    for name,t in menus.items():
        assert len(t)==K and min(b-a for a,b in zip(t,t[1:]))>1e-10
        print(D,c,K,name,score(t),*t,flush=True)
for D in [32,64,128,256,512,1024]:
    for c in [.5,.75,1,1.5,2,3]:design(D,c)
