"""Correlazione di hangsan_JPYc (USDJPY D1, set community 9637059; V0 controllo + varianti R22d) con la flotta.
Profitti a chiusura per mese e per settimana. Tre finestre: H 2005-2012 (1 minuto), L 2013-2026 (1 minuto), T 2025-01..2026-10 (tick reali).
Serie: hangsan (deals dei report R22d, USD a 0,1 lotti), GoldenZoe_Ven e ClauBigben/GBPUSD_H (R dal simulatore Factory), GoldichiClau/Ichimoku v3.10 (R dal tester BCM, pkl),
6 Golden MEDIO weekend (R24, EUR; finestre 2013-15 e 2020-26), GoldenArtu / GoldJack / Dow a-b-g / Daytrade R11 (tester a tick 2025-26).
Dove una serie non e' attiva il periodo e' NaN (non zero); la correlazione e' sui periodi in cui entrambe sono attive. Soglia |rho| <= 0,5."""
import re,glob,sys,json,numpy as np,pandas as pd
def num(x): return float(x.replace(' ','').replace('\xa0',''))
def deals(h):
    b=open(h,'rb').read(); t=b.decode('utf-16' if b[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8','replace')
    rows=[re.findall(r'<td[^>]*>([^<]*)</td>',r) for r in re.findall(r'<tr[^>]*>(?:<td[^>]*>[^<]*</td>)+</tr>',t)]
    dd=[r for r in rows if len(r)>=12 and re.match(r'\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d',r[0]) and r[3] in('buy','sell')]
    out=[]; ap={'buy':[],'sell':[]}
    for r in dd:
        ts=pd.Timestamp(r[0].replace('.','-',2))
        if r[4]=='in': ap[r[3]].append(ts)
        else:
            lato='sell' if r[3]=='buy' else 'buy'
            if ap[lato]: out.append((ts,num(r[10])+num(r[8])+num(r[9])))
    return out
S={}; WIN={}   # nome -> serie (indice tempo di chiusura), nome -> lista di finestre attive (da,a)
def add(nome,lst,wins):
    d=pd.DataFrame(lst,columns=['t','p']); S[nome]=d.set_index('t').p.sort_index(); WIN[nome]=wins
Z='/tmp/claude-0/r22dx/UBSR22D_%s_*'
def rep(job):
    g=glob.glob((Z%job)+'/**/report/*.htm',recursive=True); return g[0] if g else None
HW={'H':('2005-01-01','2012-12-31'),'W1':('2013-01-01','2019-12-31'),'W2':('2020-01-01','2026-10-31'),'T':('2025-01-01','2026-10-31')}
for v in range(7):
    for w in ('H','W1','W2','T'):
        j='V%d%s'%(v,w); h=rep(j)
        if h: add('hang_V%d_%s'%(v,w),deals(h),[HW[w]])
# unisco H+W1+W2 (1 minuto) per variante
for v in range(7):
    parts=[k for k in ('H','W1','W2') if 'hang_V%d_%s'%(v,k) in S]
    S['hang_V%d'%v]=pd.concat([S['hang_V%d_%s'%(v,k)] for k in parts]).sort_index(); WIN['hang_V%d'%v]=[HW[k] for k in parts]
# flotta Python
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); import fastsim as F
for nome,spec in (('Zoe_Ven','EAF_GoldenZoeF'),('GBPUSD_H','EAF_RSIPB_GBPUSD_H')):
    s=json.load(open('/home/user/GITHUB/ea_factory/specs/%s.json'%spec)); dd_,mm_=F.carica_mercato(s['market']); G=F.simula(s,dd_,mm_)
    add(nome,list(zip(G.t_out,G.R)),[('2004-07-01','2026-10-31')])
T=pd.read_pickle('/tmp/claude-0/ichi_tester_trades.pkl'); add('Ichimoku',list(zip(T.ts_close,T.Rn)),[('2004-07-01','2026-10-31')])
for prof in ('MEDIO',):
    for ds,wins in (('weekend',None),):
        pass
for f,wins in (('/tmp/claude-0/gold6_series3.pkl',[('2020-01-01','2026-10-31')]),('/tmp/claude-0/gold6_series3_A.pkl',[('2013-01-01','2015-12-31')])):
    G6=pd.read_pickle(f)
    for (ds,key,prof),dd in G6.items():
        if ds!='weekend' or prof!='MEDIO': continue
        nm=key; lst=[(pd.Timestamp(d),v[2]) for d,v in dd.items()]
        if nm in S:
            S[nm]=pd.concat([S[nm],pd.DataFrame(lst,columns=['t','p']).set_index('t').p]).sort_index(); WIN[nm]=WIN[nm]+wins
        else: add(nm,lst,wins)
# tester a tick 2025-26
W25=[('2025-01-01','2026-10-31')]
add('GoldenArtu',deals('/tmp/claude-0/artu/GOLDENARTU_TICK_20261201_131027.htm'),W25)
g=glob.glob('/tmp/r4/UBSR4_RO04B_*/**/report/*.htm',recursive=True); add('GoldJack',deals(g[0]),W25)
for n in 'abg':
    g=glob.glob('/tmp/claude-0/ct4/UBSCT4_CLV_US30_%s_M4_100000_2025/**/report/*.htm'%n,recursive=True); add('Dow_'+n,deals(g[0]),W25)
for j in sorted(glob.glob('/tmp/claude-0/r11/UBSR11_*')):
    k=j.split('_')[1]; add('DTP_'+('EURUSD' if k[1]=='E' else 'USDJPY')+'_V'+k[3],deals(glob.glob(j+'/**/report/*.htm',recursive=True)[0]),W25)
def per(s,wins,fr):
    out=[]
    for da,a in wins:
        x=s[(s.index>=da)&(s.index<=a+' 23:59')]
        idx=pd.period_range(da,a,freq='M' if fr=='ME' else 'W')
        y=x.groupby(x.index.to_period('M' if fr=='ME' else 'W')).sum().reindex(idx).fillna(0)
        out.append(y)
    return pd.concat(out).groupby(level=0).sum()
def fz(r,n):
    if n<8 or abs(r)>=0.9999: return (np.nan,np.nan)
    z=np.arctanh(r); se=1/np.sqrt(n-3); return (np.tanh(z-1.96*se),np.tanh(z+1.96*se))
FLOT=['Zoe_Ven','GBPUSD_H','Ichimoku','GoldenArtu','GoldJack','Dow_a','Dow_b','Dow_g','DTP_EURUSD_V2','DTP_USDJPY_V3','GoldenEmily','GoldenNiky','GoldenLory','GoldenMax','GoldenCla','GoldenTommy']
FLOT=[f for f in FLOT if f in S]
rows=[]; md=['# Correlazione di hangsan_JPYc (USDJPY D1) con la flotta (06/12/2026)','','Script `backtest_runner/simulatore/corr_hangsan_flotta.py`; dati `report/CORR_HANGSAN_FLOTTA_2026-12-06.csv`. Profitti a chiusura per mese e per settimana; periodi NaN dove una delle due serie non e attiva. Soglia |rho| <= 0,5. Intervallo al 95% con Fisher (i periodi non sono tutti indipendenti: e un\'indicazione).','']
HV=['hang_V0','hang_V1','hang_V3','hang_V6']
for fr,fn in (('ME','mensile'),('W','settimanale')):
    for fin,(da,a) in (('H 2005-12',('2005-01-01','2012-12-31')),('L 2013-26',('2013-01-01','2026-10-31')),('T 2025-26',('2025-01-01','2026-10-31'))):
        for h in HV+(['hang_V2','hang_V4','hang_V5'] if fin!='H 2005-12' else ['hang_V2','hang_V4']):
            hs=h+'_T' if fin=='T 2025-26' else h
            if hs not in S: continue
            sh=per(S[hs],[w for w in WIN[hs] if w[0]<=a and w[1]>=da] and [(max(w[0],da),min(w[1],a)) for w in WIN[hs] if w[0]<=a and w[1]>=da],fr)
            _unused=per(S[hs],[w for w in WIN[h] if w[0]<=a and w[1]>=da] and [(max(w[0],da),min(w[1],a)) for w in WIN[h] if w[0]<=a and w[1]>=da],fr)
            for f in FLOT:
                if fin!='T 2025-26' and f in ('GoldenArtu','GoldJack','Dow_a','Dow_b','Dow_g','DTP_EURUSD_V2','DTP_USDJPY_V3'): continue
                ws=[(max(w[0],da),min(w[1],a)) for w in WIN[f] if w[0]<=a and w[1]>=da]
                if not ws: continue
                sf=per(S[f],ws,fr); idx=sh.index.intersection(sf.index)
                if len(idx)<8: continue
                x=sh.loc[idx]; y=sf.loc[idx]
                if x.std()==0 or y.std()==0: continue
                r=float(np.corrcoef(x,y)[0,1]); lo,hi=fz(r,len(idx))
                rows.append(dict(freq=fn,finestra=fin,hang=h,flotta=f,n=len(idx),rho=round(r,3),lo=round(lo,2),hi=round(hi,2),op_hang=int(((S[hs].index>=da)&(S[hs].index<=a+' 23:59')).sum())))
R=pd.DataFrame(rows); R.to_csv('/home/user/GITHUB/report/CORR_HANGSAN_FLOTTA_2026-12-06.csv',sep=';',index=False)
for fn in ('mensile','settimanale'):
    md.append('## %s'%fn.capitalize())
    for fin in ('H 2005-12','L 2013-26','T 2025-26'):
        q=R[(R.freq==fn)&(R.finestra==fin)]
        if q.empty: continue
        md.append('### Finestra %s'%fin)
        md.append('| flotta | n | V0 | V1 | V3 | V6 |'); md.append('|---|---|---|---|---|---|')
        for f in FLOT:
            qq=q[q.flotta==f]
            if qq.empty: continue
            c=lambda h: ('%.2f'%qq[qq.hang==h].rho.iloc[0]) if (qq.hang==h).any() else 'n.d.'
            md.append('| %s | %d | %s | %s | %s | %s |'%(f,int(qq.n.iloc[0]),c('hang_V0'),c('hang_V1'),c('hang_V3'),c('hang_V6')))
        mx=q[q.hang.isin(HV)].rho.abs().max(); md.append('Massimo |rho| (V0, V1, V3, V6): **%.2f**'%mx); md.append('')
md.append('## Fra le varianti hangsan (2005-2026, 1 minuto)')
for fr,fn in (('ME','mensile'),('W','settimanale')):
    D=pd.DataFrame({h:per(S[h],WIN[h],fr) for h in ['hang_V0','hang_V1','hang_V3','hang_V6']}).dropna()
    C=D.corr().round(2); md.append('%s (n=%d): '%(fn,len(D))+'; '.join('%s-%s %.2f'%(a[5:],b[5:],C.loc[a,b]) for i,a in enumerate(C.index) for b in C.columns[i+1:]))
md.append('')
open('/home/user/GITHUB/report/CORR_HANGSAN_FLOTTA_2026-12-06.md','w').write('\n'.join(md)); print('\n'.join(md))
print({k:len(v) for k,v in S.items() if k.startswith('hang_V0') or not k.startswith('hang')})
