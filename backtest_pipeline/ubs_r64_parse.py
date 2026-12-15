# Parser R64: python3 -I backtest_pipeline/ubs_r64_parse.py <cartella_estratta/> (slash finale), da lanciare dalla radice del repo
import glob,re,sys,collections,datetime as D
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R64.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
P=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def nth_sun(y,m,n):
    d=D.date(y,m,1); d+=D.timedelta(days=(6-d.weekday())%7); return d+D.timedelta(days=7*(n-1))
def us_summer(d):
    return nth_sun(d.year,3,2)<=d<nth_sun(d.year,11,1)
def pf(v):
    g=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return g/l if l>0 else float('inf')
rows=[]; trades={}
for _,r in J.iterrows():
    g_=glob.glob(B+'UBSR64_%s_*/*/report/*.htm'%r.job)
    base=dict(job=r.job,set=r.file.replace('.set',''),sym=r.simbolo,tf=r.tf,mod='tick' if r['mod']==4 else '1min')
    if not g_: rows.append(dict(base,ok=0)); continue
    t=open(g_[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(k):
        m=re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s); return m.group(1) if m else ''
    ddraw=g('Equità Drawdown Massima'); q=re.search(r'(\d+)',g('Qualità dello Storico'))
    yr=collections.defaultdict(float); ins=collections.defaultdict(list); nout=0; wk=0; sh=0; tl=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,swp,p=m.groups()
        if io=='in': ins[ty].append(P(ts))
        else:
            pr=num(c)+num(swp)+num(p); yr[ts[:4]]+=pr; nout+=1; tl.append((P(ts),pr))
            opp='buy' if ty=='sell' else 'sell'
            if ins[opp]:
                a=ins[opp].pop(0); b=P(ts); d=a.date(); x=False
                while d<=b.date():
                    if d.weekday()==5: x=True;break
                    d+=D.timedelta(days=1)
                wk+=x; sh+=((b-a).total_seconds()<120)
    trades[r.job]=tl; v=sorted([x[1] for x in tl],reverse=True)
    rows.append(dict(base,ok=1,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
      pf_no3=round(pf(v[3:]),2) if len(v)>3 else -1,
      ddp=num(ddraw.split('(')[1].replace(')','')) if '(' in ddraw else -1,qual=float(q.group(1)) if q else -1,
      wk=round(100*wk/max(nout,1),1),lt2=round(100*sh/max(nout,1),1),ypos=sum(v_>0 for v_ in yr.values()),ny=len(yr),yrs=dict(yr)))
R=pd.DataFrame(rows); print('valide',int(R.ok.sum()),'/',len(R))
pd.set_option('display.width',250)
print(R.drop(columns=['yrs']).round(2).to_string(index=False))
for x in R[R.ok==1].itertuples(): print(x.job,{k:round(v) for k,v in sorted(x.yrs.items())})
# USTEC_M15_e: versione giusta per stagione USA (estate USA -> S, inverno USA -> W)
for suf in ('M','T'):
    w=trades.get('UEW'+suf,[]); s_=trades.get('UES'+suf,[])
    sel=[p for d,p in w if not us_summer(d.date())]+[p for d,p in s_ if us_summer(d.date())]
    wr=[p for d,p in w if us_summer(d.date())]+[p for d,p in s_ if not us_summer(d.date())]
    print('UE giusta-stagione',suf,'n',len(sel),'PF',round(pf(sel),2),'net',round(sum(sel)),'| stagione sbagliata n',len(wr),'PF',round(pf(wr),2),'net',round(sum(wr)))
R.drop(columns=['yrs']).to_csv('report/UBS_NOTTE/RISULTATI_R64_2026-12-15.csv',sep=';',index=False)
