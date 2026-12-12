from summarize import *
import cmath,random
from math import *
rng=random.Random(412)
def loss(x,t):
    d=len(x)
    return [[sum(sqrt(comb(i+k,k)*comb(j+k,k))*t**((i+j)/2)*(1-t)**k*x[i+k][j+k] for k in range(d-max(i,j))) for j in range(d)] for i in range(d)]
def norm(x):return sqrt(sum(abs(z)**2 for row in x for z in row))
def diff(x,y):return norm([[a-b for a,b in zip(p,q)] for p,q in zip(x,y)])
errs=[]
for d in [4,8,12,16]:
    for t in [.7,.8,.9,.95,1]:
        x=[[complex(rng.random(),rng.random()) for i in range(d)] for j in range(d)]
        y=loss(x,t)
        errs.append(diff(loss(y,1/t),x)/norm(x))
        assert norm(y)>=norm(x)*t**(d-1)*exp(-(d-1)*(1-t))-1e-11
assert max(errs)<1e-9
print('Inverse test',max(errs))
assert len(s)==162 and len(r)==len(f)==864 and len(read('noise'))==600
assert all(0<o['B']<=o['b']+1e-12 for o in f+s)
# Direct midpoint quadrature for five bin widths, independently of boundary primitives.
for w in [.01,.025,.05,.1,.2]:
    n=63;t=.95
    weights=[comb(n,k)*t**k*(1-t)**(n-k) for k in range(n+1)]
    R=t**n*exp(-(n*radians(1))**2)
    H=0
    for j in range(ceil(9/w)):
        y=z=0;M=ceil(w/.0004)
        for l in range(M):
            x=(j+(l+.5)/M)*w
            u=exp(-x*x/2)/pi**.25;v=0;rho=u*u
            for k in range(n+1):
                rho+=weights[k]*u*u
                if k<n:v,u=u,(sqrt(2)*x*u-sqrt(k)*v)/sqrt(k+1)
            y+=rho/2;z+=u*exp(-x*x/2)/pi**.25
        H+=2*w/M*(y-sqrt(max(0,y*y-R*z*z)))
    ref=next(o['B'] for o in read('noise') if o['D']==64 and o['degrees']==1 and o['eta']==.95 and o['width']==w)
    err=abs(-log1p(-H)/ref-1);print('Bin check',w,err);assert err<1e-5
