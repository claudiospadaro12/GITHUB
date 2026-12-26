import numpy as np, pandas as pd, sys
H='/tmp/claude-0/s/543974571352/scratchpad/c3/'
SC={'A':'','B':'_B','C':'_C'}
def load(win,sc):
    if win=='rally':
        Z=np.load(H+('legs.npz' if sc=='A' else 'legs_%s.npz'%sc)); smin,smax='2024-10-01','2025-10-31'
        own=lambda nm:H+('own_%s.csv'%nm if sc=='A' else 'own_%s_%s.csv'%(nm,sc))
    else:
        Z=np.load(H+'bear_%s.npz'%sc); smin,smax='2021-10-01','2022-03-31'
        own=lambda nm:H+'ownbear_%s_%s.csv'%(nm,sc)
    days=Z['days']; inv=Z['inv']; nD=len(days)
    ends=np.r_[np.flatnonzero(np.diff(inv)),len(inv)-1]; sidx=np.r_[0,ends[:-1]+1]
    def leg(key):
        S=Z[key]; cl=S[ends]; mn=np.minimum.reduceat(S,sidx); prev=np.r_[0.0,cl[:-1]]; return cl-prev, mn-prev
    def ownleg(nm):
        r=pd.read_csv(own(nm),index_col=0,parse_dates=True); pnl=np.zeros(nD); mr=np.zeros(nD)
        pos=np.searchsorted(days,r.index.values.astype('datetime64[D]'))
        for p,(a,b) in zip(pos,zip(r.pnl.values,r.minrel.values)):
            if p<nD: pnl[p]+=a; mr[p]+=b
        return pnl,mr
    return Z,days,nD,leg,ownleg,smin,smax
FLEET={ # nome: (tipo, chiave/profilo, moltiplicatore caricata, moltiplicatore base, solo rialzo)
 'Zoe':('own','Zoe05',1.15,1.0,0.5),'GoldenArtu':('own','Artu09',1.15,1.0,0.9),
 'Emily':('leg','Emily|MEDIO',1.146,1.0,0),'YenZoe':('leg','YenZoe|MEDIO',1.111,1.0,0),
 'DowCla':('leg','DowCla|MEDIO',0.75,1.0,0),'Stefy':('leg','Stefy|PROP',1.13,1.0,0),
 'NasLory':('leg','Nas|MEDIO',1.15,1.0,0),'LoryDaq':('leg','Lory|MEDIO',1.0,1.0,0),
 'ScalpTommy':('leg','Tommy|MEDIO',1.0,1.0,0),'DowMax':('leg','DowMax|MEDIO',1.0,1.0,0),
 'Jack':('leg','Jack|MEDIO',1.0,1.0,0),'ArtuTsla':('leg','Artu|MEDIO',1.0,1.0,0)}
B0=80000.0
def build(win,sc,var):
    Z,days,nD,leg,ownleg,smin,smax=load(win,sc)
    pnl=np.zeros(nD); mr=np.zeros(nD); inc=[]
    for nm,(t,k,mc,mb,_) in FLEET.items():
        m=mc if var=='caricata' else mb
        if t=='leg':
            if k not in Z.files: continue
            a,b=leg(k)
        else: a,b=ownleg(k)
        pnl+=a*m; mr+=b*m; inc.append(nm)
    return days,pnl,mr,smin,smax,inc
def run(pnl,mr,i0):
    n=len(pnl); i=i0; t=[None,None]
    for ph,tg in enumerate((10.0,5.0)):
        cum=0.0; nd=0; done=False
        while i<n:
            p=pnl[i]/B0*100; m=mr[i]/B0*100
            if cum+m<=-9.5 or m<=-4.7 and False: return 'fallita',t
            if m<=-4.7 or cum+m<=-9.5: return 'fallita',t
            cum+=p; nd+=int(abs(pnl[i])>1e-9); i+=1
            if cum>=tg and nd>=4: done=True; break
        if not done: return 'non finita',t
        t[ph]=i-1-i0 if ph==0 else i-1-i0
    return 'completata',t
rows=[]
for win in ('rally','bear'):
  for sc in 'ABC':
    for var in ('caricata','base'):
        days,pnl,mr,smin,smax,inc=build(win,sc,var)
        dts=pd.to_datetime(days); seen=set(); st=[]
        for i,d in enumerate(dts):
            if pd.Timestamp(smin)<=d<=pd.Timestamp(smax) and (d.year,d.month) not in seen: seen.add((d.year,d.month)); st.append(i)
        n={'completata':0,'fallita':0,'non finita':0}; T1=[];T2=[]; fails=[]
        for i0 in st:
            r,t=run(pnl,mr,i0); n[r]+=1
            d0=dts[i0]
            if t[0] is not None: T1.append((dts[i0+t[0]]-d0).days)
            if r=='completata': T2.append((dts[i0+t[1]]-d0).days)
        rows.append((win,sc,var,len(inc),len(st),n['completata'],n['fallita'],n['non finita'],len(T1),int(np.median(T1)) if T1 else None,int(np.median(T2)) if T2 else None,round(pnl.sum()/B0*100/((dts[-1]-dts[0]).days/365.25),1)))
o=pd.DataFrame(rows,columns=['finestra','slip','variante','gambe','partenze','complete','fallite','nonfin','fase1_ok','med_gg_F1','med_gg_tot','rend_annuo%'])
pd.set_option('display.width',200); print(o.to_string(index=False)); o.to_csv('/home/user/GITHUB/report/STIMA_FLOTTA_2STEP_DATI_2026-12-27.csv',index=False)
