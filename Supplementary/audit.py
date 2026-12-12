"""Run from Supplementary after compiling verify.cpp. Python standard library only."""
import ast,json,struct,zipfile,subprocess,sys,csv,statistics
from math import log,sqrt
R=[o for i in (2,5,6) for o in json.load(open(f'e{i}_results.json')) if o['D']>=24 and o['r'] in (2,3,4) and not(o['menu']=='two' and o['K']==6)]
assert len(R)==80
def fit(train,test):
    def x(o):return [1,o['D']*o['s'],log(o['D']),log(o['N'])]
    A=[[sum(x(o)[i]*x(o)[j] for o in train) for j in range(4)] for i in range(3)]
    for i in range(3):
        A[i]=[v/A[i][i] for v in A[i]]
        for j in range(3):
            if j!=i:A[j]=[v-A[j][i]*w for v,w in zip(A[j],A[i])]
    b=[a[-1] for a in A]
    e=[x(o)[3]-sum(v*w for v,w in zip(x(o),b)) for o in test]
    print(len(test),b,sqrt(statistics.mean(v*v for v in e)),max(map(abs,e)))
fit(R,R)
for m in ['jit','jit2','golden','two']:
    print(m);fit([o for o in R if o['menu']!=m],[o for o in R if o['menu']==m])
fit([o for o in R if o['D']<=72],[o for o in R if o['D']>72])
def vec(z,k):
    a=z.read(k+'.npy')
    assert a[:8]==b'\x93NUMPY\x01\x00'
    p=10+int.from_bytes(a[8:10],'little')
    h=ast.literal_eval(a[10:p].decode())
    assert h['descr']==('<f8' if k=='th' else '<c16')
    return struct.unpack('<'+'d'*((len(a)-p)//8),a[p:])
S=[o for o in R if o['menu']!='two']
from pathlib import Path
required=[Path('pairs')/f"{o['D']}_{o['r']}_{o['menu']}.npz" for o in S]
assert len(set(required))==len(S)==63
missing=[str(p) for p in required if not p.is_file()]
if missing: raise FileNotFoundError('Missing vector archives: '+', '.join(missing))
print('Verified presence of all 63 required vector archives')
lines=[]
for o in S:
    D,r,m,K=[o[k] for k in ('D','r','menu','K')]
    with zipfile.ZipFile(f'pairs/{D}_{r}_{m}.npz') as z:
        u,v,t=[vec(z,k) for k in ('u','v','th')]
    assert len(u)==len(v)==2*D and len(t)==K
    a,b=([complex(*q) for q in zip(w[::2],w[1::2])] for w in (u,v))
    assert max(abs(sum(x.conjugate()*y for x,y in zip(c,d))-int(c is d)) for c in (a,b) for d in (a,b))<1e-11
    lines.append(' '.join(map(str,[D,K,*u,*v,*t])))
out=subprocess.check_output([sys.argv[1]],input='\n'.join(lines)+'\n',text=True).splitlines()
assert len(out)==len(S)
rows=[]
for o,line in zip(S,out):
    B,M=map(float,line.split())
    rows.append([o['D'],o['K'],o['menu'],o['B'],B,M,abs(B/o['B']-1),M/B])
with open('allocation.csv','w') as f:
    w=csv.writer(f);w.writerow('D K menu stored_B fine_B best_B relative_change best_to_mean'.split());w.writerows(rows)
for a in list(zip(*rows))[-2:]:print(len(a),min(a),statistics.median(a),max(a))
