"""Curva equity (profitti chiusi, fine giornata) delle 7 gambe misurate a tick, lotti K115, slippage x0,78. Uso: python3 -I curva_portafoglio.py <scratchpad> <out_png> <out_csv>"""
import sys, numpy as np, pandas as pd
src=open('/home/user/GITHUB/backtest_runner/simulatore/montecarlo_tick.py').read()
exec(src.split("rng=np.random.default_rng")[0].replace("sys.argv[2]","'/dev/null'") if False else src.split("rng=np.random.default_rng")[0],globals())
OUTP,OUTC=sys.argv[3],sys.argv[4]
legs=build('tick'); W,per=weekly(legs,0.78)
# per-leg daily
days=pd.date_range('2025-01-01',periods=W.size)
tot=pd.Series(W.flatten(),index=days)*1.15
tot=tot[tot.index<=pd.Timestamp('2026-11-13')]
perleg={}
for nm,df,(se,sx,mul),ext,f,istick in legs:
    ts=float(df.tslip.dropna().mean()) if istick and len(df.tslip.dropna()) else 0.0
    eff=max(0.78*se-ts,0.0); cost=eff*df.lot*mul+np.where(df.sl,0.78*sx*df.lot*mul,0.0)+0.78*ext*df.lot
    p=((df.net*f)-cost*f)*1.15
    s=pd.Series(p.values,index=pd.to_datetime(df.close.dt.date)).groupby(level=0).sum().reindex(days,fill_value=0.0)
    perleg[nm]=s[s.index<=pd.Timestamp('2026-11-13')]
D=pd.DataFrame(perleg); D['TOTALE']=D.sum(axis=1)
D.cumsum().round(0).to_csv(OUTC)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(2,1,figsize=(11,8),gridspec_kw={'height_ratios':[3,2]})
eq=80000+D['TOTALE'].cumsum(); ax[0].plot(eq.index,eq.values,color='#1f4e9c',lw=2); ax[0].fill_between(eq.index,eq.cummax().values,eq.values,color='#d9534f',alpha=.25)
ax[0].axhline(80000,color='#888',lw=.8,ls='--'); ax[0].set_title('Portafoglio a 7 gambe (lotti K115, slippage x0,78, profitti chiusi, base 80.000)'); ax[0].set_ylabel('saldo'); ax[0].grid(alpha=.2)
dd=(eq-eq.cummax()); ax[0].text(0.01,0.95,'DD max %.0f (%.1f%%)  netto %+.0f'%(dd.min(),100*dd.min()/80000,eq.iloc[-1]-80000),transform=ax[0].transAxes,va='top')
for c in D.columns[:-1]: ax[1].plot(D.index,D[c].cumsum(),lw=1.2,label=c)
ax[1].legend(ncol=4,fontsize=8); ax[1].set_title('Per gamba (profitto cumulato)'); ax[1].grid(alpha=.2)
plt.tight_layout(); plt.savefig(OUTP,dpi=110)
print(round(eq.iloc[-1]-80000),round(dd.min()),round(100*dd.min()/80000,2)); print(D.sum().round(0).to_dict())
mm=D['TOTALE'].resample('ME').sum().round(0); print(mm.to_string())
