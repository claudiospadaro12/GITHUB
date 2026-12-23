# Hedge overlay sui trade UBS oro 2020-26 (criteri: report/ORO_LATERALE_HEDGE_CRITERI_2026-12-23.md)
import sys; sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
from oro_lat_common import *
SLIP_IN=float(sys.argv[1]) if len(sys.argv)>1 else 1.95; SLIP_OUT=0.32*(SLIP_IN/1.95); COST=0.35
T=pd.read_pickle(W+'T.pkl'); U=T[(T.tipo=='UBS')&(T.exit<='2026-11-17')].copy().reset_index(drop=True)
m1=load_m1(); idx=m1.index.values; C=m1.close.values; O=m1.open.values; H=m1.high.values; L=m1.low.values
h1=m1.resample('1h').agg({'high':'max','low':'min','close':'last'}).dropna(); pc=h1.close.shift(); tr=pd.concat([h1.high-h1.low,(h1.high-pc).abs(),(h1.low-pc).abs()],axis=1).max(axis=1); atr=tr.rolling(14).mean()
U['te']=[np.datetime64(to_ftmo(t)) for t in U.entry]; U['tx']=[np.datetime64(to_ftmo(t)) for t in U.exit]
U['i0']=np.searchsorted(idx,U.te.values); U['i1']=np.searchsorted(idx,U.tx.values)
U=U[(U.i1>U.i0)&(U.i0<len(idx)-1)].reset_index(drop=True)
U['atr']=atr.reindex(pd.to_datetime(U.te),method='ffill').shift(0).values
U['sg']=np.where(U.dir=='buy',1.0,-1.0); U['oz']=U.vol*100.0
U['is_']=U.entry<'2024-01-01'
cfgs=[('A',d) for d in (0.4,0.6)]+[('B',d) for d in (0.5,1.0)]
def sim(r,mode,d,k,ex):
    i0,i1=int(r.i0),int(r.i1); sg=r.sg; oz=r.oz; Pe=O[i0]
    thr=d*r.S if mode=='A' else d*r.atr
    if not np.isfinite(thr) or thr<=0: return None
    # barre M5 chiuse nel trade: indici con minuto%5==4
    seg=np.arange(i0,i1+1); mins=(idx[seg].astype('datetime64[m]').astype(np.int64))%5
    cand=seg[mins==4]
    adv=sg*(C[cand]-Pe)  # >0 a favore
    hit=np.where(adv<=-thr)[0]
    if len(hit)==0: return None
    j=cand[hit[0]]
    if j>=i1: return None
    Ph=C[j]
    # hedge: direzione opposta, slippage in entrata contro di noi: prezzo hedge = Ph - sg*... (vendi se long): peggio = prezzo piu basso per chi vende
    # semplificazione: l'hedge entra a Ph con costo di slippage SLIP_IN (oz) e in uscita SLIP_OUT, piu COST
    # uscita basket
    exit_i=i1; early=False
    if ex=='E2' and k>1:
        run=np.arange(j+1,i1+1)
        if len(run):
            bk=sg*(C[run]-Pe)-k*sg*(C[run]-Ph)  # per oz originale, hedge k volte
            ok=np.where(bk>=0.1*r.S)[0]
            if len(ok): exit_i=int(run[ok[0]]); early=True
    Px=C[exit_i]
    hpnl=-sg*k*(Px-Ph)-k*(SLIP_IN+SLIP_OUT+COST)   # per oz originale
    if early: onet=sg*(Px-Pe)*oz   # originale chiuso a prezzo (senza commissioni/swap)
    else: onet=None
    return hpnl*oz, onet, exit_i
def run(mode,d,k,ex):
    new=[]; tm=[]
    for r in U.itertuples():
        s=sim(r,mode,d,k,ex)
        if s is None: new.append(r.net); tm.append(r.exit); continue
        h,on,xi=s; base=r.net if on is None else on
        new.append(base+h); tm.append(r.exit if on is None else pd.Timestamp(idx[xi]))
    return np.array(new)
def stats(v,sub):
    x=sub.copy(); x['v']=v; x=x.sort_values('exit'); a=x.v.values
    dd=maxdd(a); day=x.groupby(x.exit.dt.date).v.sum().min()
    return pf(a),a.sum(),dd,day
def ctrl_tight(mode,d):   # stop stretto equivalente: SL a d*S (o d*ATR) sul massimo/minimo M1
    new=[]
    for r in U.itertuples():
        i0,i1=int(r.i0),int(r.i1); sg=r.sg; Pe=O[i0]; thr=d*r.S if mode=='A' else d*r.atr
        if not np.isfinite(thr) or thr<=0: new.append(r.net); continue
        lvl=Pe-sg*thr; seg=slice(i0,i1+1)
        crossed=np.where((L[seg]<=lvl) if sg>0 else (H[seg]>=lvl))[0]
        if len(crossed)==0: new.append(r.net)
        else: new.append(-thr*r.oz-(SLIP_OUT+COST)*r.oz*0)   # perdita dello stop stretto + slippage uscita
    return np.array(new)
base_all=[stats(U.net.values[U.is_.values],U[U.is_]),stats(U.net.values[~U.is_.values],U[~U.is_])]
print('BASE n',len(U),'IS PF %.2f net %.0f dd %.0f worstday %.0f | OOS PF %.2f net %.0f dd %.0f worstday %.0f'%(*base_all[0],*base_all[1]))
rows=[]
for mode,d in cfgs:
    for k in (1,1.5,2):
        for ex in (('E1',) if k==1 else ('E1','E2')):
            v=run(mode,d,k,ex); a=stats(v[U.is_.values],U[U.is_]); b=stats(v[~U.is_.values],U[~U.is_])
            nh=sum(1 for r in U.itertuples() if sim(r,mode,d,k,ex) is not None) if False else None
            rows.append(dict(mode=mode,d=d,k=k,ex=ex,pfIS=a[0],netIS=a[1],ddIS=a[2],wdIS=a[3],pfOOS=b[0],netOOS=b[1],ddOOS=b[2],wdOOS=b[3]))
            print('%s d=%.1f k=%.1f %s | IS PF %.2f net %6.0f dd %5.0f wd %6.0f | OOS PF %.2f net %6.0f dd %5.0f wd %6.0f'%(mode,d,k,ex,*a,*b),flush=True)
    v=ctrl_tight(mode,d); a=stats(v[U.is_.values],U[U.is_]); b=stats(v[~U.is_.values],U[~U.is_])
    rows.append(dict(mode=mode,d=d,k=0,ex='STOP',pfIS=a[0],netIS=a[1],ddIS=a[2],wdIS=a[3],pfOOS=b[0],netOOS=b[1],ddOOS=b[2],wdOOS=b[3]))
    print('%s d=%.1f STOP-STRETTO  | IS PF %.2f net %6.0f dd %5.0f wd %6.0f | OOS PF %.2f net %6.0f dd %5.0f wd %6.0f'%(mode,d,*a,*b),flush=True)
pd.DataFrame(rows).round(3).to_csv('/home/user/GITHUB/report/ORO_HEDGE_RISULTATI_slip%s_2026-12-23.csv'%('%.2f'%SLIP_IN),index=False)
