# Parser R80: python3 -I backtest_pipeline/ubs_r80_parse.py <cartella_R80/> <cartella_R78/>  (slash finale), da /home/user/GITHUB
# Legge i 18 job R80 (UBSR80_*) e i controlli C0*/B20* di R78 (UBSR78_*). Calcola PF/op/netto/DD equity, peggior giorno,
# e per anno solare (W1+W2 uniti) netto e DD sui soli profitti chiusi (curva delle uscite).
import glob,re,sys,collections,datetime as D
import pandas as pd
B80=sys.argv[1]; B78=sys.argv[2]
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def leggi(base,pref,job):
    h=glob.glob(base+'%s_%s_*/*/report/*.htm'%(pref,job))[0]
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    ddraw=g('Equità Drawdown Massima'); dd_usd=num(ddraw.split('(')[0])
    day=collections.defaultdict(float); outs=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); v=num(c)+num(sw)+num(p); day[ts[:10]]+=v
        if io=='out': outs.append((ts,v))
    return dict(pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),dd=dd_usd,
                wd=min(day.values())/80000*100,outs=outs)
def anni(outs):
    r={}
    for y in sorted({o[0][:4] for o in outs}):
        cum=0.0;pk=0.0;mdd=0.0
        for ts,v in outs:
            if ts[:4]!=y: continue
            cum+=v;pk=max(pk,cum);mdd=max(mdd,pk-cum)
        r[y]=(cum,mdd)
    return r
def ratio(n,d): return n/d if d>1e-9 else (float('inf') if n>0 else float('nan'))
J=pd.read_csv('report/UBS_NOTTE/JOBS_R80.csv',sep=';',keep_default_na=False)
res={}
for _,r in J.iterrows(): res[r.job]=leggi(B80,'UBSR80',r.job)
c0={w:leggi(B78,'UBSR78','C0'+w) for w in ('W1','W2','T')}
b20_78={w:leggi(B78,'UBSR78','B20'+w) for w in ('W1','W2','T')}
# G0: B20 di R80 contro B20 di R78
print('G0 (B20 R80 contro B20 R78): op, PF, netto')
g0=True
for w in ('W1','W2','T'):
    a=res['B20'+w]; b=b20_78[w]; ok=abs(a['op']-b['op'])<=0.02*b['op'] and abs(a['pf']-b['pf'])<=0.03 and abs(a['net']-b['net'])<=0.03*abs(b['net'])
    g0&=ok; print(w,a['op'],b['op'],a['pf'],b['pf'],round(a['net']),round(b['net']),'OK' if ok else 'KO')
print('G0',g0)
yc0=anni(c0['W1']['outs']+c0['W2']['outs'])
rows=[]; passa_A=[]; passa_B=[]
for tag in ('B175','B20','B225','B25','B30','B40'):
    A=True; Bs=True; line=[tag]
    for w in ('W1','W2','T'):
        x=res[tag+w]; c=c0[w]
        nd=ratio(x['net'],x['dd']); nd0=ratio(c['net'],c['dd'])
        a_ok = x['pf']>=c['pf']-0.05 and nd>=1.10*nd0 and x['net']>=0.75*c['net'] and x['wd']>=c['wd']-1e-9
        if w=='W2': b_ok = x['pf']>=c['pf']-0.05
        else: b_ok = x['pf']>=c['pf']+0.10 and x['net']>=0.90*c['net']
        b_ok = b_ok and x['dd']<=1.1*c['dd'] and x['wd']>=c['wd']-1e-9
        A&=a_ok; Bs&=b_ok
        line.append('%s PF %.2f op %d net%% %.0f DD %.0f n/DD %.2f(c0 %.2f) wd %.2f %s%s'%(w,x['pf'],x['op'],100*x['net']/c['net'],x['dd'],nd,nd0,x['wd'],'A' if a_ok else '-','B' if b_ok else '-'))
    print(' | '.join(line)); (passa_A if A else []).append(tag) if A else None; (passa_B if Bs else []).append(tag) if Bs else None
    # per anno
    y=anni(res[tag+'W1']['outs']+res[tag+'W2']['outs']); mig=0; det=[]
    for yy in sorted(yc0):
        r0=ratio(*yc0[yy]); r1=ratio(*y.get(yy,(0,0)))
        ok = (r1>r0) if r0==r0 and r1==r1 else False; mig+=ok; det.append('%s %.2f>%.2f%s'%(yy,r1,r0,'*' if ok else ''))
    print('   anni migliorati %d/%d: %s'%(mig,len(yc0),'; '.join(det)))
print('Gate A (3 finestre): ',passa_A); print('Gate B stretto (R78): ',passa_B)
print('plateau: %d dei 5 valori nuovi (esclusa 2000) passano A'%len([t for t in passa_A if t!='B20']))
