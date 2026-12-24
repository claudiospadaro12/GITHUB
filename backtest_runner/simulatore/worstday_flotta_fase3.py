#!/usr/bin/env python3
"""FASE 3: giorno peggiore con FLOTTANTE al minuto, 11 gambe (LoryDaq, NasLory, DowCla, DowMax, ScalpTommy, Emily, YenZoe, Stefy, Jack, Artu + flotta come caricata), 80.000.
Criteri scritti prima in report/WORSTDAY_FLOTTA_FASE3_CRITERI_2026-12-24.md. Uso: worstday_flotta_fase3.py <scratchpad> <out.csv>"""
import sys,glob,datetime as D,numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); import validator as V
S=sys.argv[1].rstrip('/')+'/'; OUT=sys.argv[2]; CAP=80000.0
W_START=pd.Timestamp('2024-09-26')
def rd(pat,cols=None):
    M=pd.concat([pd.read_csv(f,sep=';') for f in sorted(glob.glob(pat))]); M['t']=pd.to_datetime(M.time,format='%Y.%m.%d %H:%M')
    return M.drop_duplicates('t').set_index('t').sort_index()
Mn=rd(S+'nas/ABTG_M1_NASUSD_T_*.csv'); Md=rd(S+'fl/ABTG_M1_US30F_T_202[456].csv')
Mj=rd(S+'fl/x/ABTG_M1_USDJPY_202[456].csv'); Ms=rd(S+'fl/x/ABTG_M1_TSLAD_T_202[456].csv')
def nth_sun(y,m,n):
    d=D.date(y,m,1); d+=D.timedelta(days=(6-d.weekday())%7); return d+D.timedelta(days=7*(n-1))
def usdst(d): return nth_sun(d.year,3,2)<=d<nth_sun(d.year,11,1)
g=rd(S+'oro/x/XAU_M1_202[456].csv'); g=g[g.index>=pd.Timestamp('2024-09-01')]
sh=np.array([2 if usdst(x.date()) else 1 for x in g.index]); g.index=g.index-pd.to_timedelta(sh,unit='h'); g=g[~g.index.duplicated()].sort_index()
g['spread']=30.0   # 0,30 USD assunto
Mg=g
def one(pat):
    f=sorted(glob.glob(S+pat,recursive=True)); assert f,pat; return f[0]
def pair_sorted(p,kind='pts'):
    """Come V.trades ma (1) ordina i deal per orario (in prima di out a pari orario): alcuni report del tester li elencano fuori ordine
    (es. R37 S3MB 07-08/04/2026) e (2) con piu posizioni aperte dello stesso lato e volume abbina l'uscita all'ingresso il cui profitto atteso
    (K x movimento) e piu vicino al profitto del deal di uscita (il FIFO puro scambia posizioni sovrapposte: es. R63 12/02/2025 14:30)."""
    dl=sorted(V.deals(p),key=lambda d:(d[0],0 if d[2]=='in' else 1))
    def run(K):
        ap={'buy':[],'sell':[]}; out=[]
        for ts,tp,dr,vol,px,com,sw,pr in dl:
            if dr=='in': ap[tp].append((ts,vol,px,com)); continue
            lato='sell' if tp=='buy' else 'buy'; sg=1 if lato=='buy' else -1
            c=[k for k,a in enumerate(ap[lato]) if abs(a[1]-vol)<1e-9] or list(range(len(ap[lato])))
            if not c: continue
            if len(c)>1 and K:
                def err(k):
                    a=ap[lato][k]; f=(px-a[2])*sg*a[1]*(100000.0/px if kind=='jpy' else 1.0); return abs(pr-K*f)
                k=min(c,key=err)
            else: k=c[0]
            a=ap[lato].pop(k)
            out.append(dict(apre=a[0],chiude=ts,lato='long' if lato=='buy' else 'short',vol=a[1],px_in=a[2],px_out=px,netto=pr+com+a[3]+sw,lordo=pr,comm=com+a[3],swap=sw))
        return pd.DataFrame(out)
    t=run(None); sg=np.where(t.lato=='long',1,-1)
    f=(t.px_out-t.px_in)*sg*t.vol*((100000.0/t.px_out) if kind=='jpy' else 1.0); r=(t.lordo/f).replace([np.inf,-np.inf],np.nan)
    r=r[(f.abs()>200)] if kind=='jpy' else r[(f.abs()>1)]
    K=float(r.median()) if len(r) else 1.0
    return run(K)
DIFF={}
def tr(pat,kind='pts'):
    f=one(pat); a=V.trades(f).reset_index(drop=True); b=pair_sorted(f,kind).reset_index(drop=True)
    DIFF[pat]=int(((a.apre!=b.apre)|(a.chiude!=b.chiude)).sum()) if len(a)==len(b) else -1
    return b
def tesla(e,prof):
    parts=[]
    for ver in 'SI':
        if prof=='PROP': df=tr('r67x/x/UBSR67_%sPB%s_M1_80000_2024/**/report/*.htm'%(e,ver))
        else: df=tr('r68z/UBSR68_%s%sB%s_M1_80000_2024/**/report/*.htm'%(e,{'MEDIO':'M','ALTO':'H'}[prof],ver))
        parts.append(df[[usdst(a.date())==(ver=='S') for a in df.apre]])
    return pd.concat(parts).reset_index(drop=True)
def leg(M,t,kind,spu,tol,scale=1.0):
    idx=M.index; L=M['low'].values; H=M['high'].values; C=M['close'].values; SP=M['spread'].values*spu
    sgn=np.where(t.lato=='long',1,-1)
    if kind=='jpy':
        fx=(t.px_out-t.px_in)*sgn*t.vol*100000.0/t.px_out
    else: fx=(t.px_out-t.px_in)*sgn*t.vol
    rr=(t.lordo/fx).replace([np.inf,-np.inf],np.nan); mk=rr.median()
    KF={i:(float(r) if (r==r and abs(f)>200) else float(mk)) for i,r,f in zip(t.index,rr,fx)} if kind=='jpy' else {i:(float(r) if (r==r and abs(f)>200) else float(mk)) for i,r,f in zip(t.index,rr,fx)}
    fl=np.zeros(len(idx)); real=np.zeros(len(idx)); ok=0; n=0
    for x in t.itertuples():
        sg=1 if x.lato=='long' else -1
        a=pd.Timestamp(x.apre)
        if a<idx[0] or a<W_START: continue
        e=idx.searchsorted(a.floor('min')); j=idx.searchsorted(pd.Timestamp(x.chiude).floor('min'))
        if e>=len(idx): continue
        j=min(j,len(idx)-1); k=KF[x.Index]; n+=1
        if idx[e]==a.floor('min') and L[e]-tol<=x.px_in<=H[e]+SP[e]+tol: ok+=1
        def f(price,sl): 
            return k*(price-x.px_in)*sg*x.vol*(100000.0/C[sl] if kind=='jpy' else 1.0)
        if j>e:
            fl[e]+=f((C[e] if sg>0 else C[e]+SP[e]),e)
            if j>e+1: fl[e+1:j]+=f((L[e+1:j] if sg>0 else H[e+1:j]+SP[e+1:j]),slice(e+1,j))
        real[j]+=float(x.netto)
    return pd.Series((np.cumsum(real)+fl)*scale,index=idx),ok,n
def dayloss(E,w0,w1):
    d=E.index.normalize(); base=E.groupby(d).last().shift(1).fillna(0.0)
    pl=E-base.reindex(d).values; m=pl.groupby(d).min().clip(upper=0)
    return m[w0:w1]
EMY={'PROP':0.20/0.41,'MEDIO':1.0,'ALTO':0.68/0.41}; PCODE={'PROP':'P','MEDIO':'M','ALTO':'A'}
def build(p,scal=None):
    sc=scal or {}; E={}; G0={}
    def add(nm,M,t,kind,spu,tol):
        E[nm],ok,n=leg(M,t,kind,spu,tol,sc.get(nm,1.0)); G0[nm]=(ok,n)
    add('Lory',Mn,tr('r103/UBSR103_%sFW_M1_80000_2024/**/report/*.htm'%p),'pts',0.01,0.2)
    add('Nas',Mn,tr('r33/UBSR33_%sFW_M1_80000_2024/**/report/*.htm'%p),'pts',0.01,0.2)
    add('DowCla',Md,tr('r29/UBSR29_%sF60_M1_80000_2020/**/report/*.htm'%p),'pts',0.01,0.2)
    add('DowMax',Md,tr('r95/UBSR95_%sFW2_M1_80000_2024/**/report/*.htm'%p),'pts',0.01,0.2)
    add('Tommy',Md,tr('r63/UBSR63_%sFW2_M1_80000_2024/**/report/*.htm'%p),'pts',0.01,0.2)
    add('Emily',Mg,tr('r25/x/UBSR25_T12B_M1_80000_2020/**/report/*.htm'),'pts',0.01,0.6)
    add('YenZoe',Mj,tr('r27/x/UBSR27_%sFW2_M1_80000_2020/**/report/*.htm'%p,'jpy'),'jpy',0.001,0.05)
    add('Stefy',Mg,tr('r37/x/UBSR37_S3%sB_M1_80000_2020/**/report/*.htm'%PCODE[p]),'pts',0.01,0.6)
    add('Jack',Ms,tesla('JAC',p),'pts',0.01,0.3)
    add('Artu',Ms,tesla('ART',p),'pts',0.01,0.3)
    if 'Emily' not in sc and p!='MEDIO': E['Emily']=E['Emily']*EMY[p]
    return E,G0
COMBI=[('11 gambe',['Lory','Nas','DowCla','DowMax','Tommy','Emily','YenZoe','Stefy','Jack','Artu']),
       ('5 indici (fase 2b)',['Lory','Nas','DowCla','DowMax','Tommy']),
       ('Emily+YenZoe+Stefy+Jack+Artu',['Emily','YenZoe','Stefy','Jack','Artu']),
       ('9 gambe senza Emily e Stefy',['Lory','Nas','DowCla','DowMax','Tommy','YenZoe','Jack','Artu']),
       ('flotta senza LoryDaq',['Nas','DowCla','DowMax','Tommy','Emily','YenZoe','Stefy','Jack','Artu'])]
def run(E,G0,w0,w1,tag,prof,combi=COMBI):
    u=None
    for nm in E: u=E[nm].index if u is None else u.union(E[nm].index)
    F={nm:E[nm].reindex(u).ffill().fillna(0) for nm in E}
    D_={nm:dayloss(F[nm],w0,w1) for nm in F}; pc=lambda v:round(100*v/CAP,2); out=[]
    for cn,legs in combi:
        J=sum(F[k] for k in legs); dj=dayloss(J,w0,w1); wd=dj.idxmin()
        m2=int(((pd.concat([D_[k] for k in legs],axis=1).fillna(0)<-0.01*CAP).sum(axis=1)>=2).sum())
        row=dict(finestra=tag,profilo=prof,combinazione=cn,peggior_giorno=str(wd.date()),insieme_pct=pc(dj.min()),somma_minimi_singoli=pc(sum(D_[k].min() for k in legs)),giorni_2gambe_sotto_1pct=m2,giorni=len(dj))
        for k in legs: row[k+'_quel_giorno']=pc(D_[k].get(wd,0)); row[k+'_min']=pc(D_[k].min())
        out.append(row)
    return out
WIN=[('comune',pd.Timestamp('2024-09-26'),pd.Timestamp('2026-07-31 23:59')),('estesa',pd.Timestamp('2024-09-26'),pd.Timestamp('2026-11-13 23:59'))]
R=[]
for p in ('PROP','MEDIO','ALTO'):
    E,G0=build(p)
    if p=='MEDIO':
        print('G0:',{k:'%d/%d=%.0f%%'%(a,b,100*a/max(b,1)) for k,(a,b) in G0.items()})
    for tag,w0,w1 in WIN: R+=run(E,G0,w0,w1,tag,p)
# flotta come caricata (ipotesi): Emily x1.146, YenZoe x1.111, Stefy PROP x1.130 (profilo PROP), NasLory x1.15, resto MEDIO; no LoryDaq
Em,_=build('MEDIO',{'Emily':0.47/0.41,'YenZoe':0.10/0.09,'Nas':1.15})
Ep,_=build('PROP'); Em['Stefy']=Ep['Stefy']*(0.26/0.23)
for tag,w0,w1 in WIN: R+=run(Em,_,w0,w1,tag,'FLOTTA_CARICATA',[('flotta come caricata (senza LoryDaq)',['Nas','DowCla','DowMax','Tommy','Emily','YenZoe','Stefy','Jack','Artu'])])
R=pd.DataFrame(R); R.to_csv(OUT,index=False); pd.set_option('display.width',320); pd.set_option('display.max_columns',50)
print('pairing diverso (FIFO sul file vs ordinato per orario):',{k:v for k,v in DIFF.items() if v})
print(R[['finestra','profilo','combinazione','peggior_giorno','insieme_pct','somma_minimi_singoli','giorni_2gambe_sotto_1pct']].to_string(index=False))
print(R[(R.finestra=='comune')&(R.combinazione=='11 gambe')].dropna(axis=1).to_string(index=False))
print(R[(R.finestra=='comune')&(R.profilo=='FLOTTA_CARICATA')].dropna(axis=1).to_string(index=False))
