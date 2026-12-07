"""Correlazione di nas100_H1_L (USTEC H1, set di Wim; controllo V0 e varianti V1-V6 di R31) con la flotta. Profitti a chiusura per mese e settimana.
Finestra W: 2024-09-26..2026-11-13 (1 minuto) e T: 2025-01..2026-11 (tick reali) per nas100; flotta: Zoe_Ven, GBPUSD_H (R, simulatore Factory), Ichimoku (R, tester),
GoldenArtu/GoldJack/Dow g (tester a tick 2025-26), Daytrade R11, 6 Golden MEDIO weekend (R24, 2020-26), YenZoe e DowCla MEDIO safe (R27/R29, 2020-26). Serie non attive = NaN.
Uso: python3 -I corr_nas100l_flotta.py <cartella r31>"""
import re,glob,sys,json,numpy as np,pandas as pd
B=sys.argv[1]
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
S={}; WIN={}
def add(nome,lst,wins):
    d=pd.DataFrame(lst,columns=['t','p']); S[nome]=d.set_index('t').p.sort_index(); WIN[nome]=wins
for v in range(7):
    for w,win in (('W',('2024-09-26','2026-11-13')),('T',('2025-01-01','2026-11-13'))):
        g=glob.glob(B+'UBSR31_N%d%s_*/*/report/*.htm'%(v,w)); add('nas_V%d_%s'%(v,w),deals(g[0]),[win])
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); import fastsim as F
for nome,spec in (('Zoe_Ven','EAF_GoldenZoeF'),('GBPUSD_H','EAF_RSIPB_GBPUSD_H')):
    s=json.load(open('/home/user/GITHUB/ea_factory/specs/%s.json'%spec)); dd_,mm_=F.carica_mercato(s['market']); G=F.simula(s,dd_,mm_)
    add(nome,list(zip(G.t_out,G.R)),[('2004-07-01','2026-10-31')])
T=pd.read_pickle('/tmp/claude-0/ichi_tester_trades.pkl'); add('Ichimoku',list(zip(T.ts_close,T.Rn)),[('2004-07-01','2026-10-31')])
G6=pd.read_pickle('/tmp/claude-0/gold6_series3.pkl')
for (ds,key,prof),dd in G6.items():
    if ds=='weekend' and prof=='MEDIO': add(key,[(pd.Timestamp(d),v[2]) for d,v in dd.items()],[('2020-01-01','2026-10-31')])
for f,nm in (('yenzoe_series','YenZoe'),('dow_series','DowCla')):
    o=pd.read_pickle('/tmp/claude-0/%s.pkl'%f)
    for (ds,key,prof),dd in o.items():
        if ds=='safe' and prof=='MEDIO': add(nm,[(pd.Timestamp(d),v[2]) for d,v in dd.items()],[('2020-01-01','2026-10-31')])
W25=[('2025-01-01','2026-10-31')]
add('GoldenArtu',deals('/tmp/claude-0/artu/GOLDENARTU_TICK_20261201_131027.htm'),W25)
g=glob.glob('/tmp/r4/UBSR4_RO04B_*/**/report/*.htm',recursive=True); add('GoldJack',deals(g[0]),W25)
for n in 'g':
    g=glob.glob('/tmp/claude-0/ct4/UBSCT4_CLV_US30_%s_M4_100000_2025/**/report/*.htm'%n,recursive=True); add('Dow_'+n,deals(g[0]),W25)
for j in sorted(glob.glob('/tmp/claude-0/r11/UBSR11_*')):
    k=j.split('_')[1]
    if k in ('QEJ2B','QEJ3B') or True: add('DTP_'+('EURUSD' if k[1]=='E' else 'USDJPY')+'_V'+k[3],deals(glob.glob(j+'/**/report/*.htm',recursive=True)[0]),W25)
def per(s,wins,fr):
    out=[]
    for da,a in wins:
        x=s[(s.index>=da)&(s.index<=a+' 23:59')]; idx=pd.period_range(da,a,freq='M' if fr=='ME' else 'W')
        out.append(x.groupby(x.index.to_period('M' if fr=='ME' else 'W')).sum().reindex(idx).fillna(0))
    return pd.concat(out).groupby(level=0).sum()
def fz(r,n):
    if n<8 or abs(r)>=0.9999: return (np.nan,np.nan)
    z=np.arctanh(r); se=1/np.sqrt(n-3); return (np.tanh(z-1.96*se),np.tanh(z+1.96*se))
FLOT=[f for f in ['Zoe_Ven','GBPUSD_H','Ichimoku','GoldenArtu','GoldJack','Dow_g','DTP_EURUSD_V2','DTP_USDJPY_V3','GoldenEmily','GoldenNiky','GoldenLory','GoldenMax','GoldenCla','GoldenTommy','YenZoe','DowCla'] if f in S]
rows=[]
for fr,fn in (('ME','mensile'),('W','settimanale')):
    for fin in ('W','T'):
        for v in range(7):
            h='nas_V%d_%s'%(v,fin); sh=per(S[h],WIN[h],fr); da,a=WIN[h][0]
            for f in FLOT:
                ws=[(max(w[0],da),min(w[1],a)) for w in WIN[f] if w[0]<=a and w[1]>=da]
                if not ws: continue
                sf=per(S[f],ws,fr); idx=sh.index.intersection(sf.index)
                if len(idx)<8: continue
                x=sh.loc[idx]; y=sf.loc[idx]
                if x.std()==0 or y.std()==0: continue
                r=float(np.corrcoef(x,y)[0,1]); lo,hi=fz(r,len(idx))
                rows.append(dict(freq=fn,fin=fin,v='V%d'%v,flotta=f,n=len(idx),rho=round(r,3),lo=round(lo,2),hi=round(hi,2)))
R=pd.DataFrame(rows); R.to_csv('/home/user/GITHUB/report/CORR_NAS100L_FLOTTA_2026-12-07.csv',sep=';',index=False)
md=['# Correlazione di nas100_H1_L (USTEC H1) con la flotta (07/12/2026)','','Script `backtest_runner/simulatore/corr_nas100l_flotta.py`, dati `CORR_NAS100L_FLOTTA_2026-12-07.csv`. Profitti a chiusura (controllo V0 e varianti V1-V6 di R31, 0,1 lotti), finestre W = 1 minuto 26/09/2024-13/11/2026 e T = tick 2025-26; correlazione sui periodi in cui entrambe le serie sono attive. Soglia |rho| <= 0,5.','']
for fn in ('mensile','settimanale'):
    for fin in ('W','T'):
        q=R[(R.freq==fn)&(R.fin==fin)]
        if q.empty: continue
        md.append('## %s, finestra %s'%(fn.capitalize(),fin)); md.append('| flotta | n | V0 | V2 | V4 | V6 | min..max (V0-V6) |'); md.append('|---|---|---|---|---|---|---|')
        for f in FLOT:
            qq=q[q.flotta==f]
            if qq.empty: continue
            c=lambda h: ('%.2f'%qq[qq.v==h].rho.iloc[0]) if (qq.v==h).any() else 'n.d.'
            md.append('| %s | %d | %s | %s | %s | %s | %.2f..%.2f |'%(f,int(qq.n.iloc[0]),c('V0'),c('V2'),c('V4'),c('V6'),qq.rho.min(),qq.rho.max()))
        md.append('Massimo |rho| (tutte le varianti): **%.2f**'%q.rho.abs().max()); md.append('')
D=pd.DataFrame({'V%d'%v:per(S['nas_V%d_W'%v],WIN['nas_V%d_W'%v],'ME') for v in range(7)}); C=D.corr().round(2)
md.append('## Fra le varianti nas100 (mensile, W, n=%d)'%len(D)); md.append('minimo %.2f, mediana %.2f'%(C.values[np.triu_indices(7,1)].min(),np.median(C.values[np.triu_indices(7,1)])))
open('/home/user/GITHUB/report/CORR_NAS100L_FLOTTA_2026-12-07.md','w').write('\n'.join(md)); print('\n'.join(md))
