# Parser R66: python3 -I backtest_pipeline/ubs_r66_parse.py <cartella_estratta/> (slash finale), dalla radice del repo
import glob,re,sys,collections,statistics as st,datetime as D
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R66.csv',sep=';')
R65=pd.read_csv('report/UBS_NOTTE/RISULTATI_R65_2026-12-15.csv',sep=';')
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
    g_=glob.glob(B+'UBSR66_%s_*/*/report/*.htm'%r.job)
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
    if not tl: return dict(op=0,pf=float('nan'),net=0,same=float('nan'),on=0,wk=0,yrs={})
    v=[x['net'] for x in tl]; yr=collections.defaultdict(float)
    for x in tl: yr[x['c'].year]+=x['net']
    on=sum(1 for x in tl if x['o'].date()!=x['c'].date())
    wk=0
    for x in tl:
        d=x['o'].date(); e=x['c'].date(); y=False
        while d<=e:
            if d.weekday()==5: y=True;break
            d+=D.timedelta(days=1)
        wk+=y
    return dict(op=len(tl),pf=pf(v),net=sum(v),on=on,same=100*(1-on/len(tl)),wk=wk,yrs={y:round(p) for y,p in sorted(yr.items())})
EX=0.13*99/1.093
# diagnostica per versione (tutte le operazioni, senza selezione stagionale)
print('\n--- per passata (versione S = chiude 20:50 BCM, I = 21:50 BCM) ---')
rows=[]
for j,rv in runs.items():
    if rv is None: rows.append(dict(job=j,ok=0)); continue
    s_=stats(trades[j]); rows.append(dict(job=j,ok=1,pf=round(rv['pf'],2),op=rv['op'],net=round(rv['net']),qual=rv['qual'],notte_pct=round(100-s_['same'],1) if s_['op'] else None,weekend=s_['wk'],aperte_a_fine=rv['open_left']))
PR=pd.DataFrame(rows); pd.set_option('display.width',250); print(PR.to_string(index=False))
# selezione per stagione
sel={}; selall={}
for k in J.job.str[:3].unique():
    for w in 'AB':
        tl=[]
        for ver in 'SI':
            for x in trades.get(k+w+ver,[]):
                if (ver=='S')==dst(x['o'].date()): tl.append(x)
        sel[k+w]=sorted(tl,key=lambda x:x['o'])
print('\n--- selezione per stagione (S con ingresso in ora legale USA, I altrimenti) ---')
out=[]; setyrs={}
for k in J.job.str[:3].unique():
    a=stats(sel[k+'A']); b=stats(sel[k+'B']); yy={}
    for s_ in (a,b):
        for y,p in s_['yrs'].items(): yy[y]=yy.get(y,0)+p
    yy={y:p for y,p in yy.items() if 2021<=y<=2026}; setyrs[k]=yy
    ypos=sum(p>0 for p in yy.values())
    r65A=R65[R65.job==k+'A'].iloc[0]; r65B=R65[R65.job==k+'B'].iloc[0]
    G0=a['op']>=40 and b['op']>=40; same=(a['op']*a['same']+b['op']*b['same'])/max(a['op']+b['op'],1) if (a['op']+b['op']) else float('nan')
    G1=same>=99; G2=a['pf']>=1.20; G3=b['pf']>=1.20; G4=ypos>=5
    out.append(dict(set=k,pfA=round(a['pf'],2),pfB=round(b['pf'],2),opA=a['op'],opB=b['op'],netA=round(a['net']),netB=round(b['net']),pfA65=r65A.pf,pfB65=r65B.pf,opA65=r65A.op,opB65=r65B.op,
        ret_op=round((a['op']+b['op'])/(r65A.op+r65B.op),2),stesso_giorno=round(same,1),wk=a['wk']+b['wk'],ypos=f'{ypos}/{len(yy)}',G0=G0,G1=G1,G2=G2,G3=G3,G4=G4,PASSA=G0 and G1 and G2 and G3 and G4))
O=pd.DataFrame(out); print(O.to_string(index=False)); print('\nPASSANO:',list(O[O.PASSA].set))
for k in setyrs: print(k,setyrs[k])
PR.to_csv('report/UBS_NOTTE/RISULTATI_R66_2026-12-15.csv',sep=';',index=False); O.to_csv('report/UBS_NOTTE/CANCELLI_R66_2026-12-15.csv',sep=';',index=False)
# costi x2 sui set selezionati
print('\n--- costi x2 (altri %.1f EUR a operazione) ---'%EX)
cx=[]
for k in O.set:
    d={}
    for w in 'AB':
        v=[x['net']-EX for x in sel[k+w]]; d[w]=round(pf(v),2) if v else None
    cx.append(dict(set=k,pfA_x2=d['A'],pfB_x2=d['B']))
print(pd.DataFrame(cx).to_string(index=False))
# correlazione mensile
mp={}
for k in O.set:
    ser=collections.defaultdict(float)
    for w in 'AB':
        for x in sel[k+w]: ser[(x['c'].year,x['c'].month)]+=x['net']
    mp[k]=pd.Series(ser)
M=pd.DataFrame(mp).fillna(0); C=M.corr().round(2); print('\ncorrelazione mensile (profitti chiusi, selezione per stagione):'); print(C.to_string())
print('media correlazione fra set:',round((C.values.sum()-len(C))/(len(C)*(len(C)-1)),2))
# quota notturna e weekend per versione sbagliata (informativo)
print('\n--- versione "sbagliata" per stagione (informativo): operazioni notturne ---')
for k in O.set:
    for w in 'AB':
        wr=[x for ver in 'SI' for x in trades.get(k+w+ver,[]) if (ver=='S')!=dst(x['o'].date())]
        s_=stats(wr)
        if s_['op']: print(k+w,'ops',s_['op'],'notturne %',round(100-s_['same'],1),'PF',round(s_['pf'],2))
