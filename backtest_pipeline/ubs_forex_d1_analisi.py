import sys,glob,re
import numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
s=open('/home/user/GITHUB/backtest_pipeline/ubs_corr_terzo_ea_goldenzoe.py').read()
exec(s[:s.index("rx=re.compile")])   # ricostruzione GoldenZoe (gz, R per operazione)
B='/tmp/claude-0/-home-user-GITHUB/c2d73886-9ef2-5105-8937-d770bc36d6df/scratchpad/r2/'
def num(x): return float(x.replace(' ','').replace('\xa0',''))
def jdeals(h):
    t=open(h,'rb').read().decode('utf-16'); rows=[re.findall(r'<td[^>]*>([^<]*)</td>',r) for r in re.findall(r'<tr[^>]*>(?:<td[^>]*>[^<]*</td>)+</tr>',t)]
    dd=[r for r in rows if len(r)>=12 and re.match(r'\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d',r[0]) and r[3] in('buy','sell')]
    out=[]; ap={'buy':[],'sell':[]}
    for r in dd:
        ts=pd.Timestamp(r[0].replace('.','-',2))
        if r[4]=='in': ap[r[3]].append(ts)
        else:
            lato='sell' if r[3]=='buy' else 'buy'
            if ap[lato]: out.append((ap[lato].pop(0),ts,num(r[10])+num(r[8])+num(r[9])))
    return out
R=pd.read_csv('/home/user/GITHUB/report/UBS_NOTTE/RISULTATI_R2_2026-11-26.csv',sep=';'); R=R[R.gruppo=='FOREX_D1'].copy()
M={}; D={}
for _,r in R.iterrows():
    g=glob.glob(B+'p?/UBSR2_%s_M1_*'%r.job)
    if not g: continue
    h=glob.glob(g[0]+'/*/report/*.htm')
    if not h: continue
    d=jdeals(h[0]); 
    if not d: continue
    D[r.job]=d; ser=pd.Series({b:p for a,b,p in d}); ser=pd.Series([p for a,b,p in d],index=pd.DatetimeIndex([b for a,b,p in d]))
    M[r.job]=ser.groupby(ser.index.to_period('M')).sum().reindex(pd.period_range('2013-01','2019-12',freq='M')).fillna(0)
print('set con deal:',len(M),'di',len(R))
X=pd.DataFrame(M); sym=dict(zip(R.job,R.simbolo))
C=X.corr().values; iu=np.triu_indices(len(X.columns),1)
print('corr mensile fra i set: media %.2f mediana %.2f max %.2f'%(C[iu].mean(),np.median(C[iu]),C[iu].max()))
bysym=X.T.groupby(pd.Series(sym)).sum().T
print('per simbolo (somma dei set):',{k:round(v,0) for k,v in bysym.sum().items()})
cs=bysym.corr(); print('corr fra simboli (mensile): media %.2f'%cs.values[np.triu_indices(len(cs),1)].mean())
print(cs.round(2).to_string())
gzm=pd.Series(gz.values,index=gz.index); gzm=gzm.groupby(gzm.index.to_period('M')).sum().reindex(X.index).fillna(0)
tot=X.sum(axis=1); print('\ncorr mensile 2013-19: somma di tutti i set forex vs GoldenZoe %.2f'%np.corrcoef(tot,gzm)[0,1])
for k in bysym.columns: print('  %s vs GoldenZoe %.2f'%(k,np.corrcoef(bysym[k],gzm)[0,1]))
# numero effettivo di strategie indipendenti (autovalori)
ev=np.linalg.eigvalsh(np.corrcoef(X.values.T)); print('\nnumero effettivo di strategie indipendenti (partecipazione): %.1f su %d set'%(ev.sum()**2/(ev**2).sum(),len(ev)))
