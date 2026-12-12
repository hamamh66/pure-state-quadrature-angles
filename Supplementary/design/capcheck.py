"""Paired cap sensitivity. Run from this directory."""
import csv,statistics
def groups(limit):
    out={}
    with open(f'cap{limit}.csv') as stream:
        rows=list(csv.DictReader(stream))
    assert len(rows)==54
    for r in rows:
        assert r['D']=='32'
        key=(r['menu'],r['c'],r['p'])
        out.setdefault(key,[]).append(float(r['B' if r['p']=='1' else 'b']))
    assert len(out)==27 and all(len(v)==2 for v in out.values())
    return out
a,b=groups(150),groups(300)
for p in ('1','8','9'):
    ratios=[min(a[k])/min(b[k]) for k in a if k[2]==p]
    print(p,min(ratios),statistics.median(ratios),max(ratios),sum(r>1 for r in ratios))
