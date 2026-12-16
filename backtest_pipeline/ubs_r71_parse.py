# Parser R71: python3 -I backtest_pipeline/ubs_r71_parse.py <cartella_estratta/> (slash finale), dalla radice del repo
import glob,re,sys,collections,statistics as st,datetime as D
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R71.csv',sep=';')
R66=pd.read_csv('report/UBS_NOTTE/CANCELLI_R66_2026-12-15.csv',sep=';'); LEV=pd.read_csv('report/UBS_NOTTE/LEVE_R71.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%','')) if x.strip() else float('nan')
P=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def pf(v):
    g=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return g/l if l>0 else float('inf')
def nth_sun(y,m,n):
    d=D.date(y,m,1); d+=D.timedelta(days=(6-d.weekday())%7); return d+D.timedelta(days=7*(n-1))
def dst(d):  # ora legale USA alla data (seconda domenica di marzo - prima domenica di novembre)
    return nth_sun(d.year,3,2)<=d<nth_sun(d.year,11,1)
runs={}; trades={}
for _,r in J.iterrows():
    g_=glob.glob(B+'UBSR71_%s_*/*/report/*.htm'%r.job)
    if not g_: runs[r.job]=None; continue
    t=open(g_[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(key):
        m=re.search(re.escape(key)+r'[^|]*\|([^|]*)\|',s); return m.group(1) if m else ''
    dealsec=t[t.find('<b>Affare</b>'):]
    ins=collections.deque(); tl=[]
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>',dealsec,re.S):
        c=[x.strip() for x in re.findall(r'<td[^>]*>(.*?)</td>',m.group(1),re.S)]
        if len(c)<13 or c[2]!='TSLAD_T': continue
        ts,deal,sym,ty,io,vol,price,order,com,swp,pr,bal,cm=c[:13]
        if io=='in': ins.append((P(ts),ty,float(vol),num(price)))
        else:
            opp='buy' if ty=='sell' else 'sell'
            for j,x in enumerate(ins):
                if x[1]==opp: a=x; del ins[j]; break
            else: continue
            tl.append(dict(o=a[0],c=P(ts),v=a[2],net=num(com)+num(swp)+num(pr),side=('short' if a[1]=='sell' else 'long'),sw=num(swp)))
    trades[r.job]=tl; q=re.search(r'(\d+)',g('Qualità dello Storico'))
    runs[r.job]=dict(pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),qual=float(q.group(1)) if q else -1,open_left=len(ins))

print('valide',sum(v is not None for v in runs.values()),'/',len(runs))
def stats(tl):
    if not tl: return dict(op=0,pf=float('nan'),net=0,same=float('nan'))
    v=[x['net'] for x in tl]; on=sum(1 for x in tl if x['o'].date()!=x['c'].date())
    return dict(op=len(tl),pf=pf(v),net=sum(v),same=100*(1-on/len(tl)))
def sel(k):  # k = A01, B00...: S se ingresso in ora legale USA, altrimenti I
    tl=[]
    for ver in 'SI':
        for x in trades.get(k+ver,[]):
            if (ver=='S')==dst(x['o'].date()): tl.append(x)
    return sorted(tl,key=lambda x:x['o'])
ref={'A':R66[R66.set=='BKA'].iloc[0],'B':R66[R66.set=='BKB'].iloc[0]}
out=[]
for fam,nome in (('A','BKA'),('B','BKB')):
    c=stats(sel(fam+'00')); r=ref[fam]
    print(nome,'controllo: op',c['op'],'PF',round(c['pf'],3),'| R66 op',r.opA,'PF',r.pfA,'| stesso giorno %.1f'%c['same'], '| qualita',[runs[fam+'00'+v]['qual'] if runs[fam+'00'+v] else None for v in 'SI'])
    for i in range(1,11):
        k='%s%02d'%(fam,i); s_=stats(sel(k)); L=LEV[LEV.leva==k].iloc[0]
        out.append(dict(set=nome,leva=k,parametro=L.parametro,delta=L.delta,valore=L.valore,op=s_['op'],pf=round(s_['pf'],3),net=round(s_['net']),stesso_giorno=round(s_['same'],1),
            dpf=round(s_['pf']-c['pf'],3),ritenzione_op=round(s_['op']/c['op'],2) if c['op'] else None))
O=pd.DataFrame(out)
O['candidata']=(O.dpf>=0.10)&(O.ritenzione_op>=0.70)&(O.op>=40)
O['dannosa']=O.dpf<=-0.10
O['op<70%']=O.ritenzione_op<0.70
pd.set_option('display.width',250); print(O.to_string(index=False))
# sospetto rumore: entrambe le direzioni migliorano >= 0,10
for nome in ('BKA','BKB'):
    d=O[O.set==nome]
    for p in d.parametro.unique():
        q=d[d.parametro==p]
        if (q.dpf>=0.10).all(): print('SOSPETTO RUMORE (entrambe le direzioni >= +0,10):',nome,p)
print('\ncandidate:',list(O[O.candidata].leva),'| dannose:',list(O[O.dannosa].leva))
print('BKA candidate',int(O[(O.set=="BKA")].candidata.sum()),'BKB candidate',int(O[(O.set=="BKB")].candidata.sum()),'totale',int(O.candidata.sum()),'dannose',int(O.dannosa.sum()),'op<70%',int(O['op<70%'].sum()))
for nome in ('BKA','BKB'):
    d=O[O.set==nome]
    print(nome,'Exit_limit dPF',list(d[d.parametro=='Exit_limit'].dpf),'| PF min/max',d.pf.min(),d.pf.max())
rows=[]
for j,rv in runs.items():
    rows.append(dict(job=j,ok=int(rv is not None),pf=rv and round(rv['pf'],2),op=rv and rv['op'],net=rv and round(rv['net']),qual=rv and rv['qual']))
pd.DataFrame(rows).to_csv('report/UBS_NOTTE/RISULTATI_R71_2026-12-16.csv',sep=';',index=False); O.to_csv('report/UBS_NOTTE/LEVE_R71_RISULTATI_2026-12-16.csv',sep=';',index=False)
print('qualita minima',min(v['qual'] for v in runs.values() if v))
