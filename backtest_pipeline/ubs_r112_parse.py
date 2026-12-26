# R112: python3 -I backtest_pipeline/ubs_r112_parse.py <cartella_R112_estratta> <cartella_R111_estratta> <uscita_csv>
# Confronta F (venerdi) con N (R111, stessi set senza venerdi) e H/K (hard SL) con F-k.
import glob,re,sys,csv,datetime as D,collections
B12,B11,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
num=lambda x: float(x.replace(' ','').replace('\xa0','').replace('%','') or 0)
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>([A-Za-z0-9_.]+)</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>(\d+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>([^<]*)</td>')
dt=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def pf(v):
    g=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return g/l if l else float('inf')
def pasqua(y):
    a=y%19;b=y//100;c=y%100;d=b//4;e=b%4;f=(b+8)//25;g=(b-f+1)//3;h=(19*a+b-d-g+15)%30;i=c//4;k=c%4;l=(32+2*e+2*i-h-k)%7;m=(a+11*h+22*l)//451
    mo=(h+l-7*m+114)//31; da=(h+l-7*m+114)%31+1; return D.date(y,mo,da)
def festivo(sab):
    f=sab-D.timedelta(days=1)
    if f==pasqua(f.year)-D.timedelta(days=2): return True
    n=[x for x in (D.date(f.year,11,d) for d in range(1,31)) if x.weekday()==3][3]
    if f==n+D.timedelta(days=1): return True
    return (f.month==7 and f.day in (3,4)) or (f.month==6 and f.day==19) or (f.month==12 and f.day>=23) or (f.month==1 and f.day<=3) or f==D.date(2025,1,10)
def sabati(a,b):
    d=a.date(); o=[]
    while d<b.date():
        d+=D.timedelta(1)
        if d.weekday()==5: o.append(d)
    return o
def leggi(B,pref,rx):
    J={}
    for f in sorted(glob.glob(B+'/'+pref+'_*/**/report/*.htm',recursive=True)):
        job=re.search(rx,f).group(1)
        t=open(f,'rb').read().decode('utf-16','ignore'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
        g=lambda k:(re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s) or [0,''])[1]
        opens=[];pos=[]
        for m in row.finditer(t):
            ts,did,sy,ty,io,vol,px,od,cm,sw,pr,bal,cmt=m.groups(); v=num(cm)+num(sw)+num(pr)
            if io=='in': opens.append([dt(ts),ty,float(vol),v,float(px)])
            else:
                a=opens.pop(0) if opens else [dt(ts),'?',float(vol),0.0,0.0]
                pos.append(dict(ent=a[0],ext=dt(ts),side=a[1],vol=a[2],pnl=a[3]+v,px=a[4]))
        dd=g('Equità Drawdown Massima'); ddp=re.search(r'\(([\d.]+)%\)',dd)
        J[job]=dict(pf=num(g('Fattore di Profitto')),op=int(num(g('Numero di Operazioni di Trading Totali'))),net=num(g('Profitto Totale Netto')),
            ddp=float(ddp.group(1)) if ddp else -1,q=g('Qualità dello Storico'),per=g('Periodo:'),pos=pos,left=len(opens))
    return J
F=leggi(B12,'UBSR112',r'UBSR112_([A-Z]\d\d[a-z])_')
N=leggi(B11,'UBSR111',r'UBSR111_([A-Z0-9]+[a-z])_')
print('passate R112 lette:',len(F),'| R111:',len(N))
def stat(p):
    v=[x['pnl'] for x in p]; s=sorted(v,reverse=True)
    wk=[];wf=[]
    for x in p:
        for sb in sabati(x['ent'],x['ext']): (wf if festivo(sb) else wk).append((x['ent'],x['ext']))
    return dict(op=len(v),pf=pf(v) if v else 0,net=sum(v),pf3=pf(s[3:]) if len(s)>5 else float('nan'),wk=len(wk),wkfest=len(wf),wklist=wk)
out=[]
print('\n=== G0/G1: passate F ===')
for j in sorted(F):
    if j[0]!='F': continue
    r=F[j]; st=stat(r['pos']); k='P'+j[1:]
    n=N.get(k)
    print(j,'op',r['op'],'PF',r['pf'],'net',r['net'],'DD%',r['ddp'],'q',r['q'][:4],'| mio op',st['op'],'pf',round(st['pf'],2),'| wk non festivi',st['wk'],'festivi',st['wkfest'],'| N:',(n['op'],n['pf'],n['net']) if n else None)
    out.append(dict(job=j,op=r['op'],pf=r['pf'],net=r['net'],dd=r['ddp'],q=r['q'],wk=st['wk'],wkfest=st['wkfest'],n_op=n['op'] if n else '',n_pf=n['pf'] if n else '',n_net=n['net'] if n else ''))
    for a,b in st['wklist']: print('   weekend:',a,'->',b)
print('\n=== G2/G3/G5 per set (aggregato a-d e blocchi) ===')
for s in ['19','24','35']:
    fp=[];npos=[]
    for b in 'abcd':
        fp+= F['F'+s+b]['pos']; npos+=N['P'+s+b]['pos']
    f=stat(fp); n=stat(npos)
    pfb={b:(F['F'+s+b]['pf'],N['P'+s+b]['pf'],F['F'+s+b]['op'],N['P'+s+b]['op']) for b in 'abcdk'} if 'P'+s+'k' in N else {}
    pfb['k']=(F['F'+s+'k']['pf'],N['P'+s+'k']['pf'],F['F'+s+'k']['op'],N['P'+s+'k']['op'])
    v=[x['pnl'] for x in fp]
    ex=lambda c: pf([x-c for x in v])
    g2=f['op']>=0.8*n['op'] and f['pf']>=1.15 and f['pf']>=n['pf']-0.10 and f['net']>=0.7*n['net']
    g3=sum(1 for b in 'abcd' if F['F'+s+b]['pf']>=1.15)>=3 and F['F'+s+'k']['pf']>=1.15 and all(F['F'+s+b]['pf']>=1.0 for b in 'abcdk')
    print('P'+s,'F op',f['op'],'PF',round(f['pf'],3),'net',round(f['net']),'| N op',n['op'],'PF',round(n['pf'],3),'net',round(n['net']),'| op',round(f['op']/n['op'],2),'net',round(f['net']/n['net'],2),'G2',g2,'G3',g3)
    print('   blocchi F/N PF,op:',{b:(round(x[0],2),round(x[1],2),x[2],x[3]) for b,x in pfb.items()})
    print('   G5 extra 0 /0.1225 /0.245: PF',round(f['pf'],3),round(ex(0.1225),3),round(ex(0.245),3),'| senza top3',round(f['pf3'],3))
    out.append(dict(job='AGG'+s,op=f['op'],pf=round(f['pf'],3),net=round(f['net']),n_op=n['op'],n_pf=round(n['pf'],3),n_net=round(n['net']),pf_q=round(ex(0.1225),3),pf_h=round(ex(0.245),3),g2=g2,g3=g3))
print('\n=== G4: hard SL (blocco k) rispetto a F-k ===')
for s in ['19','24','35']:
    base=F['F'+s+'k']
    for t in 'HK':
        j=t+s+'k'
        if j not in F: print(j,'MANCA'); continue
        r=F[j]
        neu=abs(r['op']-base['op'])<=0.02*base['op'] and abs(r['pf']-base['pf'])<=0.05 and abs(r['net']-base['net'])<=0.05*abs(base['net'])
        ident=r['op']==base['op'] and r['pf']==base['pf'] and r['net']==base['net']
        print(j,'op',r['op'],'PF',r['pf'],'net',r['net'],'| F-k',base['op'],base['pf'],base['net'],'| neutro',neu,'identico',ident)
        out.append(dict(job=j,op=r['op'],pf=r['pf'],net=r['net'],dd=r['ddp'],q=r['q'],g4_neutro=neu,g4_identico=ident))
keys=sorted({k for o in out for k in o})
with open(OUT,'w',newline='') as fo:
    w=csv.DictWriter(fo,fieldnames=keys,delimiter=';'); w.writeheader(); w.writerows(out)
