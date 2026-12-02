"""Correlazione delle 11 varianti Daytrade Pro (R11) fra loro e con la flotta (Zoe, Artu, GBPUSD_H, GoldJack, Dow a/b/g), 2025-01..2026-10.
Profitti a chiusura per mese e settimana (EUR a 0,1 lotti per i tester; R per Zoe/GBPUSD_H dal simulatore Factory). Criteri: |rho| <= 0,5."""
import re,glob,sys,json
import numpy as np,pandas as pd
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
S={}
def add(nome,lst,da='2025-01-01',a='2026-10-31'):
    s=pd.Series({}, dtype=float)
    d=pd.DataFrame(lst,columns=['t','p']); d=d[(d.t>=da)&(d.t<=a+' 23:59')]
    S[nome]=d.set_index('t').p
for j in sorted(glob.glob('/tmp/claude-0/r11/UBSR11_*')):
    k=j.split('_')[1]; v=('E' if k[1]=='E' else 'U')+k[3]
    add('DTP_'+('EURUSD' if k[1]=='E' else 'USDJPY')+'_V'+k[3],deals(glob.glob(j+'/**/report/*.htm',recursive=True)[0]))
add('Artu',deals('/tmp/claude-0/artu/GOLDENARTU_TICK_20261201_131027.htm'))
add('GoldJack',deals(glob.glob('/tmp/r4/UBSR4_RO04B_*/**/report/*.htm',recursive=True)[0]))
for n in 'abg': add('Dow_'+n,deals(glob.glob('/tmp/claude-0/ct4/UBSCT4_CLV_US30_%s_M4_100000_2025/**/report/*.htm'%n,recursive=True)[0]))
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); import fastsim as F
for nome,spec in (('GBPUSD_H','EAF_RSIPB_GBPUSD_H'),('Zoe_Ven','EAF_GoldenZoeF')):
    s=json.load(open('/home/user/GITHUB/ea_factory/specs/%s.json'%spec)); dd_,mm_=F.carica_mercato(s['market']); G=F.simula(s,dd_,mm_)
    add(nome,list(zip(G.t_out,G.R)))
rep=['# Correlazione varianti Daytrade Pro R11 con la flotta (02/12/2026)','Script `backtest_runner/simulatore/corr_dtp_flotta.py`. Profitti a chiusura 2025-01..2026-10 (22 mesi, ~95 settimane). Soglia |rho| <= 0,5.','']
nops={k:len(v) for k,v in S.items()}
rep.append('Operazioni per serie: '+', '.join('%s %d'%(k,v) for k,v in nops.items())); rep.append('')
res={}
for nome,fr in (('mensile','ME'),('settimanale','W')):
    D=pd.DataFrame({k:v.resample(fr).sum() for k,v in S.items()}).loc['2025-01':'2026-10'].fillna(0)
    C=D.corr(); res[nome]=C
    dtp=[c for c in D if c.startswith('DTP_')]; fl=[c for c in D if not c.startswith('DTP_')]
    ee=[c for c in dtp if 'EURUSD' in c]; uu=[c for c in dtp if 'USDJPY' in c]
    def off(c,l):
        m=C.loc[l,l].values; return m[np.triu_indices(len(l),1)]
    rep.append('## %s (%d periodi)'%(nome,len(D)))
    rep.append('- Fra varianti EURUSD: media %.2f, min %.2f, max %.2f; fra USDJPY: media %.2f, min %.2f, max %.2f; EURUSD-USDJPY: media %.2f.'%(off(C,ee).mean(),off(C,ee).min(),off(C,ee).max(),off(C,uu).mean(),off(C,uu).min(),off(C,uu).max(),C.loc[ee,uu].values.mean()))
    rep.append('- Varianti vs flotta (min..max sulle varianti):'); 
    rep.append('| flotta | EURUSD V1-V6 | USDJPY V1-V5 |'); rep.append('|---|---|---|')
    for f in fl: rep.append('| %s | %.2f..%.2f | %.2f..%.2f |'%(f,C.loc[ee,f].min(),C.loc[ee,f].max(),C.loc[uu,f].min(),C.loc[uu,f].max()))
    mx=C.loc[dtp,fl].abs().values.max(); rep.append('- Massimo |rho| varianti-flotta: **%.2f**'%mx); rep.append('')
open('/home/user/GITHUB/report/UBS_DAYTRADEPRO_R11_CORRELAZIONE_2026-12-02.md','w').write('\n'.join(rep)); print('\n'.join(rep))
res['mensile'].round(2).to_csv('/home/user/GITHUB/report/UBS_DAYTRADEPRO_R11_CORR_MENSILE_2026-12-02.csv',sep=';')
