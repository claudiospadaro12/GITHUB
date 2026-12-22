# Parser R96: python3 -I backtest_pipeline/ubs_r96_parse.py <cartella_estratta/> (slash finale) [prefisso, default UBSR96], da /home/user/GITHUB
# Per ogni set: PF, operazioni, netto, DD equity, lotto mediano; poi il PORTAFOGLIO = somma dei profitti giornalieri dei set (ognuno col proprio deposito 10000: i lotti dipendono dal saldo
# come se fosse un conto unico a 10000, ma senza composizione fra set). DD del portafoglio sul chiuso (curva giornaliera dei soli profitti realizzati).
import glob,re,sys,collections,statistics,datetime as D
import pandas as pd
B=sys.argv[1]; PRE=sys.argv[2] if len(sys.argv)>2 else 'UBSR96'
J=pd.read_csv('report/UBS_NOTTE/JOBS_R96.csv',sep=';',keep_default_na=False)
DEP=10000.0
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[]; allday=collections.defaultdict(float); grpday=collections.defaultdict(lambda: collections.defaultdict(float)); miss=[]
GR=lambda s: 'oro' if s=='XAUUSD' else ('forex' if s in ('EURUSD','GBPUSD','CHFJPY') else 'indici')
for _,r in J.iterrows():
    hh=glob.glob(B+PRE+'_%s_*/*/report/*.htm'%r.job)
    if not hh: miss.append(r.job); continue
    t=open(hh[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    ddraw=g('Equità Drawdown Massima'); dd_usd=num(ddraw.split('(')[0]); dd_pct=num(ddraw.split('(')[1].rstrip(')'))
    day=collections.defaultdict(float); lots=[]; nout=0; netd=0.0
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); v=num(c)+num(sw)+num(p); day[ts[:10]]+=v
        if io=='in': lots.append(float(vol))
        else: nout+=1
    for d_,v in day.items(): allday[d_]+=v; grpday[GR(r.simbolo)][d_]+=v
    net=num(g('Profitto Totale Netto'))
    rows.append(dict(job=r.job,sim=r.simbolo,tf=r.tf,gr=GR(r.simbolo),pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=net,ret_pct=net/DEP*100,dd_pct=dd_pct,
      qual=float(re.search(r'(\d+)',g('Qualità dello Storico')).group(1)),lot_med=statistics.median(lots) if lots else 0.0,lot_max=max(lots) if lots else 0.0,worst_day_pct=(min(day.values())/DEP*100 if day else 0.0)))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R96_2026-12-23.csv',sep=';',index=False)
pd.set_option('display.width',250)
print(R.round(2).to_string(index=False)); print('mancanti:',miss)
def curva(dd):
    cum=0.0; peak=0.0; mdd=0.0; ser=[]
    for d_ in sorted(dd):
        cum+=dd[d_]; peak=max(peak,cum); mdd=min(mdd,cum-peak); ser.append((d_,cum))
    return cum,mdd,ser
if rows:
    cum,mdd,ser=curva(allday); wd=min(allday.values()); wdd=min(allday,key=allday.get)
    print('\nPORTAFOGLIO (%d set validi su 37): netto %.0f = %+.1f%% di %.0f ; DD sul chiuso %.0f = %.1f%% ; peggior giorno %.0f = %.1f%% (%s)'%(len(R),cum,cum/DEP*100,DEP,-mdd,-mdd/DEP*100,wd,wd/DEP*100,wdd))
    for gname,dd in grpday.items():
        c_,m_,_=curva(dd); print('  gruppo %-6s netto %+.0f (%+.1f%%)  DD chiuso %.1f%%  set %d'%(gname,c_,c_/DEP*100,-m_/DEP*100,(R.gr==gname).sum()))
    mm=collections.defaultdict(float)
    for d_,v in allday.items(): mm[d_[:7]]+=v
    print('  mensile:',{k:round(v/DEP*100,1) for k,v in sorted(mm.items())})
    print('  set in perdita: %d  senza operazioni: %d  lotto mediano dei set: %.2f'%((R.net<0).sum(),(R.op==0).sum(),R.lot_med.median()))
    print('  quota netto dei 5 migliori set: %.0f%%'%(100*R.net.nlargest(5).sum()/max(R.net.sum(),1e-9)))
