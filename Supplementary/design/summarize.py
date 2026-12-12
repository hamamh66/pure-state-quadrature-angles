import csv,statistics as st,math
def read(n):
    return [{k:v if k=='menu' else float(v) for k,v in a.items()} for a in csv.DictReader(open(n+'.csv'))]
def summary(a):
    a=list(a);return [len(a),min(a),st.median(a),max(a)]
f=read('fine');r=read('coarse');s=read('search')
def indices(a,keys):return sorted(set(tuple(o[k] for k in keys) for o in a))
def group(a,keys):
    for i in indices(a,keys):yield i,[o for o in a if tuple(o[k] for k in keys)==i]
def best(a,key):return min(o[key] for o in a)
if __name__=='__main__':
 for k in ['B','b']:
    print(k,summary(abs(a[k]/b[k]-1) for a,b in zip(r,f)), summary(abs(o['coarse_'+k]/o[k]-1) for o in s))
 for (m,),a in group(f,['menu']):
    print(m,summary(o['mu'] for o in a[::4]),st.median(o['scaled_gap'] for o in a))
 for (c,),a in group(f,['c']):
    print(c,[(int(o['D']),round(.8303656/best(v,'B'),1),round(.8303656/best(v,'b'),1)) for (d,),v in group([z for z in a if z['menu']=='selected'],['D']) for o in v[:1]])
 for k in ['B','b']:
    for (p,),a in group(s,['p']):
        print(k,p,summary(best([o for o in f if (o['D'],o['c'],o['menu'])==i],k)/best(v,k) for i,v in group(a,['D','c','menu'])))
    x=[best([o for o in v if o['menu']=='selected'],k)/best([o for o in v if o['menu']=='jitter'],k) for i,v in group(f,['D','c'])]
    print('selected/jitter',summary(x),sum(i>1.000001 for i in x))
    y=[best([o for o in v if o['p']==1],k)/best([o for o in v if o['p']==8],k) for i,v in group(s,['D','c','menu'])]
    print('p1/p8',summary(y),sum(i>1 for i in y))
 print('steps',summary(o['steps'] for o in s))
