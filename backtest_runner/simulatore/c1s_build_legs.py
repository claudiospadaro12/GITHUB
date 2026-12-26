import sys,numpy as np,pandas as pd
SP='/tmp/claude-0/s/543974571352/scratchpad'
sys.argv=['x',SP,'/dev/null']
src=open('/home/user/GITHUB/backtest_runner/simulatore/worstday_flotta_fase3.py').read().split('COMBI=[')[0]
sys.path.insert(0,'/tmp/claude-0/stubs')
exec(src)
Ps={}
u=None
for p in ('PROP','MEDIO','ALTO'):
    E,G0=build(p); Ps[p]=E
    print(p,{k:'%d/%d'%v for k,v in G0.items()},flush=True)
    for nm in E: u=E[nm].index if u is None else u.union(E[nm].index)
# FTMO clock = BCM + 1h (winter) / +2h (US DST)
off=np.array([2 if usdst(x.date()) else 1 for x in u]); ft=u+pd.to_timedelta(off,unit='h')
lo=pd.Timestamp('2024-09-26'); hi=pd.Timestamp('2026-11-01')
m=(ft>=lo)&(ft<hi); u=u[m]; ft=ft[m]
day=ft.normalize(); di=np.unique(day,return_inverse=True)
days=di[0]; inv=di[1]
out={'days':days.astype('datetime64[D]'),'inv':inv}
for p in Ps:
    for nm,s in Ps[p].items():
        out['%s|%s'%(nm,p)]=s.reindex(u,method=None).ffill().fillna(0).values.astype('float64')
np.savez('/tmp/claude-0/s/543974571352/scratchpad/c3/legs.npz',**out)
print('ok',len(u),len(days))
