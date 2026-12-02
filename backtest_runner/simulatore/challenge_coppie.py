"""Challenge 80k: tutte le coppie di 7 EA. Estende challenge_5ea.py con due serie Daytrade Pro (R11). Criteri: report/CHALLENGE_COPPIE_CRITERI_2026-12-02.md"""
import re,glob,itertools,sys
SRC5=open("/home/user/GITHUB/backtest_runner/simulatore/challenge_5ea.py").read()
head=SRC5.split("T_END=pd.Timestamp('2026-11-13')")[0]
exec(head)
mid=SRC5.split("T_END=pd.Timestamp('2026-11-13')")[1].split("starts=list(")[0]
# estensione: due serie extra
mid=mid.replace("def phase(start,target,rz,ra,rg,kd=0.0,kj=0.0):","def phase(start,target,rz,ra,rg,kd=0.0,kj=0.0,k1=0.0,k2=0.0):")
mid=mid.replace("|set(k for k in JACKD if k>=s0)","|set(k for k in JACKD if k>=s0)|set(k for k in X1 if k>=s0)|set(k for k in X2 if k>=s0)")
mid=mid.replace("wp=kd*dp+kj*jp; wn=kd*dn+kj*jn","x1p,x1n=X1.get(d,(0.0,0.0)); x2p,x2n=X2.get(d,(0.0,0.0)); wp=kd*dp+kj*jp+k1*x1p+k2*x2p; wn=kd*dn+kj*jn+k1*x1n+k2*x2n")
def dtp(pat):
    D={}
    for a,b_,p in jt_deals(glob.glob(pat,recursive=True)[0]):
        dd=np.datetime64(pd.Timestamp(b_).normalize()); x=D.setdefault(dd,[0.0,0.0]); x[0]+=p; x[1]+=min(p,0.0)
    return D
def jt_deals(h): return jdeals(h)
X1=dtp('/tmp/claude-0/r11/UBSR11_QEJ2B_*/**/report/*.htm'); X2=dtp('/tmp/claude-0/r11/UBSR11_QUJ3B_*/**/report/*.htm')
T_END=pd.Timestamp('2026-11-13'); exec("T_END=pd.Timestamp('2026-11-13')\n"+mid)
starts=list(pd.date_range('2025-01-01',T_END-pd.Timedelta(days=150),freq='7D'))
def one(par):
    rz,ra,rg,kd,kj,k1,k2=par
    tot=[];fail=0;inc=0;mxd=0.0;mdd=0.0
    for st in starts:
        o1,d1,m1,dd1=phase(str(st.date()),0.10,rz,ra,rg,kd,kj,k1,k2); mxd=max(mxd,m1); mdd=max(mdd,dd1)
        if o1 in('daily','total'): fail+=1; continue
        if o1!='pass': inc+=1; continue
        d1n=pd.Timestamp(d1)+pd.Timedelta(days=1)
        o2,d2,m2,dd2=phase(str(d1n.date()),0.05,rz,ra,rg,kd,kj,k1,k2); mxd=max(mxd,m2); mdd=max(mdd,dd2)
        if o2 in('daily','total'): fail+=1; continue
        if o2!='pass': inc+=1; continue
        tot.append((pd.Timestamp(d2)-st).days)
    return dict(par=par,ok=len(tot),fail=fail,inc=inc,n=len(starts),med=float(np.median(tot)) if tot else np.nan,p75=float(np.percentile(tot,75)) if tot else np.nan,worst_day=round(mxd*100,2),dd=round(mdd*100,2))
LV={'Zoe':(0,[0.5,0.9,1.3]),'Artu':(1,[0.5,0.9]),'GBPUSD_H':(2,[0.45,0.9]),'Dow_g':(3,[7.75,15.5]),'GoldJack':(4,[4.0,9.0,13.0]),'DTP_EURUSD':(5,[1,2,4]),'DTP_USDJPY':(6,[1,2,4])}
names=list(LV); rows=[]
for a,b in itertools.combinations(names,2):
    best=None;allc=[]
    for va in LV[a][1]:
        for vb in LV[b][1]:
            par=[0]*7; par[LV[a][0]]=va; par[LV[b][0]]=vb
            r=one(tuple(par)); r.update(coppia=a+' + '+b,taglia_a=va,taglia_b=vb); allc.append(r)
    ok=[r for r in allc if r['fail']==0 and r['worst_day']<=3.5 and r['ok']>0]
    pick=min(ok,key=lambda r:(r['med'],r['p75'])) if ok else None
    rows.append(dict(coppia=a+' + '+b,scelta=pick,n_combo=len(allc),n_ok=len(ok),migliore_lordo=min([r for r in allc if r['ok']>0],key=lambda r:r['med']) if any(r['ok']>0 for r in allc) else None))
    print(rows[-1]['coppia'],'->',pick and (pick['taglia_a'],pick['taglia_b'],pick['med'],pick['ok'],pick['n'],pick['worst_day']),flush=True)
import json; json.dump(rows,open('/tmp/claude-0/coppie.json','w'),default=str)
# secondo passaggio: partenze 2025-01..2025-06 (almeno 16 mesi di dati dopo la partenza) per ridurre il bias di censura
starts_all=starts; starts=starts_all[:26]
for r in rows:
    if r['scelta']:
        p=r['scelta']['par']; q=one(tuple(p)); r['early']=q
    else: r['early']=None
starts=starts_all
json.dump(rows,open('/tmp/claude-0/coppie.json','w'),default=str)
print('FINE')
