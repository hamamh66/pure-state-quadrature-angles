"""Exact bin boundary primitives, dimensionless quadrature with vacuum variance 1/2."""
from math import *
import csv
def boundary(n,x):
    h=[exp(-x*x/2)/pi**.25]
    for i in range(n):
        h.append((sqrt(2)*x*h[-1]-(sqrt(i)*h[-2] if i else 0))/sqrt(i+1))
    d=[erf(x)/2]
    for j in range(1,n+1):d.append(d[-1]-h[j]*h[j-1]/sqrt(2*j))
    return d, -h[0]*h[n-1]/sqrt(2*n)
# Two orthogonal sign pairs, real and imaginary, supported on levels 0 and 7.
menus={a[3]:list(map(float,a[5:])) for a in map(str.split,open('menus.txt')) if a[:3]==['32','0.75','7'] and a[3] in ('grid','selected')}
assert len(menus)==2
n=7
edges=[boundary(n,i*.05) for i in range(-300,301)]
with open('phase_check.csv','w') as f:
    w=csv.writer(f);w.writerow('eta degrees pair menu B b'.split())
    for eta in [.7,.8,.9,.95]:
        weights=[comb(n,k)*eta**k*(1-eta)**(n-k) for k in range(n+1)]
        mass=[]
        for (a,r),(b,s) in zip(edges,edges[1:]):
            y=(b[0]-a[0]+fsum(p*(v-u) for u,v,p in zip(a,b,weights)))/2
            if y>1e-14:mass.append((y,s-r))
        assert abs(fsum(y for y,z in mass)-1)<1e-11
        for deg in [.5,1,2,3]:
            R=eta**n*exp(-(n*radians(deg))**2)
            for pair,trig in [('real',cos),('imaginary',sin)]:
                results=[]
                for name,angles in menus.items():
                    values=[]
                    for t in angles:
                        r=R*trig(n*t)**2
                        if name=='grid':r=R if pair=='real' else 0
                        H=fsum(r*z*z/(y+sqrt(max(0,y*y-r*z*z))) for y,z in mass)
                        values.append(-log1p(-H))
                    B=fsum(values)/len(values)
                    w.writerow([eta,deg,pair,name,B,max(values)])
                    results.append(B)
                assert (results[0]>results[1])==(pair=='real')
