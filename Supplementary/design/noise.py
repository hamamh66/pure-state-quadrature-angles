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
c0=-log(.19)/2
with open('noise.csv','w') as f:
    w=csv.writer(f);w.writerow('D eta degrees width B necessary sufficient universal_lower'.split())
    for D in [16,32,64,128]:
        n=D-1
        for width in [.01,.025,.05,.1,.2]:
            m=ceil((sqrt(2*D)+9)/width)
            edges=[([-0.5]*D,0)]+[boundary(n,i*width) for i in range(-m,m+1)]+[([0.5]*D,0)]
            for eta in [1,.95,.9,.8,.7]:
                weights=[comb(n,k)*eta**k*(1-eta)**(n-k) for k in range(D)]
                mass=[]
                for (a,r),(b,s) in zip(edges,edges[1:]):
                    y=(b[0]-a[0]+fsum(p*(v-u) for u,v,p in zip(a,b,weights)))/2
                    assert y>=-2e-14
                    mass.append((max(y,0),s-r))
                assert abs(fsum(y for y,z in mass)-1)<1e-11
                for deg in [0,.1,.5,1,2,5]:
                    R=eta**n*exp(-(n*radians(deg))**2)
                    # Rationalized Hellinger deficit retains tiny coherences.
                    H=0
                    for y,z in mass:
                        if y<1e-14:continue
                        u=R*z*z
                        assert u<=y*y+2e-14*y
                        H+=u/(y+sqrt(max(0,y*y-u)))
                    B=-log1p(-H)
                    w.writerow([D,eta,deg,width,B,c0/B,log(10)/B,c0/(-log1p(-R)) if R<1 else 0])
