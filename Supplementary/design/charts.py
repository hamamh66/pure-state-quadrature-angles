"""Vector figures from the supplied CSV tables. Python standard library."""
from summarize import *
from math import *
from pathlib import Path
dir=Path('../../Figures');c0=-log(.19)/2
ink='142F45';grid='DCE4EA';pal=['006B77','CF5629','6649A6','3477B6','9C4070','627043']
ops=[]
def rgb(c):return ' '.join('%.3f'%(int(c[i:i+2],16)/255) for i in (0,2,4))
def txt(x,y,t,size=11,col=ink,b=False):
    t=str(t).replace('(','\\(').replace(')','\\)')
    ops.append(f'BT /F{1+int(b)} {size} Tf {rgb(col)} rg {x} {y} Td ({t}) Tj ET')
def line(a,b,x,y,c=grid,w=.7):
    ops.append(f'{rgb(c)} RG {w} w {a:.3f} {b:.3f} m {x:.3f} {y:.3f} l S')
def dot(x,y,c,r=2.4):
    ops.append(f'{rgb(c)} rg {x-r:.3f} {y-r:.3f} {r*2} {r*2} re f')
def save(name):
    content='\n'.join(ops);ops.clear()
    obj=['<< /Type /Catalog /Pages 2 0 R >>','<< /Type /Pages /Kids [3 0 R] /Count 1 >>','<< /Type /Page /Parent 2 0 R /MediaBox [0 0 620 258] /Resources << /Font << /F1 4 0 R /F2 5 0 R >> >> /Contents 6 0 R >>','<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>','<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>',f'<< /Length {len(content)} >>\nstream\n{content}\nendstream']
    pdf='%PDF-1.4\n';ofs=[]
    for i,o in enumerate(obj,1):ofs.append(len(pdf));pdf+=f'{i} 0 obj\n{o}\nendobj\n'
    start=len(pdf);pdf+='xref\n0 7\n0000000000 65535 f \n'+''.join(f'{v:010d} 00000 n \n' for v in ofs)+f'trailer\n<< /Root 1 0 R /Size 7 >>\nstartxref\n{start}\n%%EOF\n'
    (dir/(name+'.pdf')).write_bytes(pdf.encode('ascii'))
def panel(k,title,xlab,xs,ys,labels=None):
    x0=52+309*k;w=234
    label=('Budget ratio' if 'ratio' in title else 'Normalized gap' if 'Largest' in title else 'Peak response' if 'Maximum' in title else 'Harmonic response' if 'Harmonic' in xlab else 'log10 lower bound' if 'bound' in title else 'log10 copies')
    ops.append(f'BT /F1 10 Tf {rgb(ink)} rg 0 1 -1 0 {12+309*k} {121-2.4*len(label)} Tm ({label}) Tj ET')
    txt(x0-28,235,'AB'[k],14,pal[0],True);txt(x0,235,title,13,ink,True)
    def xy(x,y):return x0+w*(x-xs[0])/(xs[-1]-xs[0]),46+151*(y-ys[0])/(ys[-1]-ys[0])
    for y in ys:
        a,b=xy(xs[0],y);line(a,b,a+w,b);txt(a-26,b-3,'%g'%y,10)
    for i,x in enumerate(xs):
        a,b=xy(x,ys[0]);txt(a-7,b-15,labels[i] if labels else '%g'%x,10)
    txt(x0+60,9,xlab,11)
    return xy
def key(k,names):
    for i,t in enumerate(names):
        x=25+309*k+i*285/len(names);dot(x,215,pal[i],3);txt(x+6,211,t,10)
def plot(fn,data,k,mark=True):
    pts=[fn(*p) for p in data]
    for a,b in zip(pts,pts[1:]):line(*a,*b,pal[k],1.7)
    if mark:
        for a in pts:dot(*a,pal[k])
def logD(k,title,ys):
    return panel(k,title,'Hermite dimension D',list(range(5,11)),ys,[2**i for i in range(5,11)])
a=logD(0,'Ideal menu   /   log10 lower bound',[0,4,8,12,16,20,24,28,32])
key(0,['K = 4','K = 8','K = 16'])
for j,K in enumerate([4,8,16]):plot(a,[(i,max(0,-1+.178*2**i*sin(pi/(2*K))/log(10))) for i in range(5,11)],j)
a=logD(1,'Noisy output   /   log10 lower bound',[0,10,20,30,40,50,60])
key(1,['5% loss','0.5 deg','Both'])
for j,(eta,sd) in enumerate([(.95,0),(1,.5),(.95,.5)]):
    def lower(n):return max(0,log10(c0/(-log1p(-eta**n*exp(-(n*radians(sd))**2)))))
    plot(a,[(i,lower(2**i-1)) for i in range(5,11)],j)
save('frontier')
for k,name in enumerate(['grid','selected']):
    row=next(x.split() for x in open('menus.txt') if x.split()[:4]==['32','0.75','7',name])
    t=list(map(float,row[5:]));a=panel(k,['Uniform grid','Selected jitter'][k],'Harmonic order d',[1,7,14,21,28,31],[0,.25,.5,.75,1])
    txt(42+k*309,211,'Magnitude of mean phase factor',10)
    for d in range(1,32):
        y=abs(sum(complex(cos(2*d*x),sin(2*d*x)) for x in t))/7
        line(*a(d,0),*a(d,y),pal[k],1.1);dot(*a(d,y),pal[k],1.9)
save('aliases')
for k,title in enumerate(['Largest gap / mean spacing','Maximum phase factor']):
    a=panel(k,title,'Menu family',list(range(6)),[0,3,6,9] if not k else [0,.25,.5,.75,1],['Grid','Rnd','Jit','Gold','Two','Sel'])
    txt(40+309*k,211,'Range and median over 36 configurations',10)
    for j,m in enumerate(['grid','random','jitter','golden','two','selected']):
        z=[o[['scaled_gap','mu'][k]] for o in f[::4] if o['menu']==m]
        line(*a(j,min(z)),*a(j,max(z)),pal[j],2);dot(*a(j,st.median(z)),pal[j],4)
save('geometry')
for k,v in enumerate(['B','b']):
    a=logD(k,['Equal allocation','Best phase'][k]+'   /   log10 copies',[0,1,2,3,4,5,6])
    key(k,['0.5','0.75','1','1.5','2','3'])
    for j,((c,),data) in enumerate(group([o for o in f if o['menu']=='selected'],['c'])):
        plot(a,[(log2(d),log10(c0/best(u,v))) for (d,),u in group(data,['D'])],j)
save('threshold')
for k,v in enumerate(['B','b']):
    a=panel(k,['Equal allocation','Best phase'][k]+'   /   budget ratio','Configuration rank',[1,7,14,21,27],[0,15,30,45,60,75])
    key(k,['Jitter','Golden','Selected'])
    ratios=[]
    for i,u in group(s,['D','c','menu']):
        z=[o for o in f if (o['D'],o['c'],o['menu'])==i]
        ratios.append((best(z,v)/best([o for o in u if o['p']==[1,9][k]],v),i[-1]))
    for j,(r,m) in enumerate(sorted(ratios),1):
        cl=pal[['jitter','golden','selected'].index(m)];line(*a(j,0),*a(j,r),cl,1.2);dot(*a(j,r),cl,2.5)
save('allocation')
noise=read('noise')
for k in [0,1]:
    a=panel(k,['Phase jitter   /   log10 copies','Bin width   /   log10 copies'][k],['Phase error SD (degrees)','Bin width (oscillator units)'][k],[0,1,2,3,4,5] if not k else [.01,.05,.1,.15,.2],[0,5,10,15,20,25] if not k else [0,3,6,9,12])
    key(k,['1.00','0.95','0.90','0.80','0.70'])
    for j,e in enumerate([1,.95,.9,.8,.7]):
        plot(a,sorted((o['width' if k else 'degrees'],log10(o['necessary'])) for o in noise if o['D']==64 and o['eta']==e and (o['degrees']==1 if k else o['width']==.05)),j)
save('detector')
