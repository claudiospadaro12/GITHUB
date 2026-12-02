"""Confronto: 10 set del bundle community oro H1 (R3, tick 2025-26) contro i nostri EA, challenge 80k a PARITA' di budget di drawdown (5% = 4.000 EUR di DD massimo sul saldo chiuso nella finestra 2025-01..2026-11-01). Criteri: report/CONFRONTO_BUNDLE_ORO_CRITERI_2026-12-02.md"""
import glob,sys,json
SRC5=open("/home/user/GITHUB/backtest_runner/simulatore/challenge_5ea.py").read()
exec(SRC5.split("T_END=pd.Timestamp('2026-11-13')")[0])
W0=np.datetime64('2025-01-01'); W1=np.datetime64('2026-11-01')
names={'RC01B':'G50449','RC02B':'G50455','RC03B':'G50482','RC04B':'G50561','RC05B':'G50601','RC06B':'G80381','RC07B':'G80388','RC08B':'G80449','RC09B':'G80480','RC10B':'G80482'}
S={}; META={}
def add(d,key,day,v):
    day=np.datetime64(day,'D')
    if W0<=day<=W1: d[key]=d.get(key,{}); d[key][day]=d[key].get(day,0.0)+v
comm={}
for job,nm in names.items():
    h=glob.glob(f'/tmp/claude-0/r3x/UBSR3_{job}_*/*/report/*.htm')[0]
    tr=jdeals(h); META[nm]=dict(n=len(tr))
    for a,b,p in tr: add(comm,nm,pd.Timestamp(b).normalize(),p)
S.update(comm)
# nostri
for k,(p,n) in {}.items(): pass
dow={}; jack={}
for d,(p,n) in DOWD.items(): add(dow,'Dow g (Wim)',d,p)
for d,(p,n) in JACKD.items(): add(jack,'GoldJack (Wim)',d,p)
S.update(dow); S.update(jack)
art={}
for d,(R,f) in A.items(): add(art,'GoldenArtu',d,R)
S.update(art)
gb={}
for d,l in GD.items():
    for (k,fm,fe,R,ex) in l:
        if ex: add(gb,'GBPUSD_H',d,R)
S.update(gb)
zo={}
for t in chain(pd.Timestamp('2025-01-01')):
    if t['texit']<=pd.Timestamp('2026-11-01'): add(zo,'GoldenZoe',np.datetime64(pd.Timestamp(t['texit']).normalize(),'D'),t['freal']/t['risk'])
S.update(zo)
alldays=pd.date_range('2025-01-01','2026-11-01',freq='D')
def vec(d): return np.array([d.get(np.datetime64(x,'D'),0.0) for x in alldays])
V={k:vec(v) for k,v in S.items()}
def maxdd(x):
    c=np.cumsum(x); pk=np.maximum.accumulate(np.concatenate([[0],c]))[1:]; return float((pk-c).max())
# aggregati (pesi uguali sulle unita gia' normalizzate)
BUD=4000.0
def scaled(x): 
    dd=maxdd(x); return x*(BUD/dd) if dd>0 else x
N={k:scaled(v) for k,v in V.items()}
bundle=sum(N[n] for n in names.values()); N['BUNDLE oro (10 set insieme)']=scaled(bundle)
n3=N['GoldenZoe']+N['GoldenArtu']+N['GBPUSD_H']; N['Nostri 3 (Zoe+Artu+GBPUSD_H)']=scaled(n3)
n5=n3+N['Dow g (Wim)']+N['GoldJack (Wim)']; N['Nostri 5 (con Dow g e GoldJack)']=scaled(n5)
B0=80000.0
def run(x,i0):
    bal=B0; ph=1; tgt=0.10
    for i in range(i0,len(x)):
        p=x[i]
        if p<=-0.05*B0: return 'fail',None
        bal+=p
        if bal<=B0*0.90: return 'fail',None
        if bal>=B0*(1+tgt):
            if ph==1: ph=2; tgt=0.05; bal=B0
            else: return 'ok',i-i0
    return 'inc',None
rows=[]
starts=[i for i,x in enumerate(alldays) if x.weekday()==0 and pd.Timestamp('2025-01-01')<=x<=pd.Timestamp('2025-06-30')]
for k,x in N.items():
    res=[run(x,i) for i in starts]
    ok=[d for r,d in res if r=='ok']; fail=sum(r=='fail' for r,d in res); inc=sum(r=='inc' for r,d in res)
    pnl=V.get(k,x)
    rows.append(dict(set=k,netto_scalato=round(float(x.sum()),0),dd_raw_unita=round(maxdd(pnl),2),completate=len(ok),fallite=fail,incomplete=inc,n_partenze=len(starts),giorni_mediana=(float(np.median(ok)) if ok else None)))
df=pd.DataFrame(rows); df.to_csv('/home/user/GITHUB/report/CONFRONTO_BUNDLE_ORO_2026-12-02.csv',index=False)
pd.set_option('display.width',250); print(df.to_string(index=False))
print(META)
