"""Riesecuzione dei report del tester con 3 scenari di slippage. Criteri: report/SLIPPAGE_RIESECUZIONE_CRITERI_2026-12-22.md
Uso: python3 -I slippage_riesecuzione.py <scratchpad> <slip_csv> <out_prefix>"""
import re, sys, os, glob, csv, hashlib, statistics as st, datetime as dt
import numpy as np, pandas as pd
SP,SLIPCSV,OUT=sys.argv[1:4]
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
def f(x):
    try: return float(x)
    except: return 0.0
# ---------- 1) stime dallo storico reale ----------
rows=list(csv.DictReader(open(SLIPCSV,encoding='latin-1'),delimiter=';'))
ent={};sl={}
for r in rows:
    if not r['simbolo']: continue
    buy=(r['tipo_deal']=='0'); px=f(r['prezzo_deal']); opx=f(r['ord_prezzo'])
    if r['entry']=='0' and r['ord_tipo'] in('4','5','6','7') and opx>0:
        ent.setdefault(r['simbolo'],[]).append((px-opx) if buy else (opx-px))
    if r['entry']=='1' and r['reason']=='4' and opx>0:
        sl.setdefault(r['simbolo'],[]).append((px-opx) if buy else (opx-px))
CLS={'XAUUSD':('oro','XAUUSD',100*0.93,0.01),'US30':('US30','US30.cash',1*0.93,0.01),'US100':('US100','US100.cash',1*0.93,0.01),
     'TSLA':('TSLA','TSLA',1*0.93,0.01),'JPY':('JPY','USDJPY',100000/170.0,0.01)}
ASSUNTI={'TSLA':(0.03,0.01),'JPY':(0.03,0.002)}   # (ingresso, SL) assunti: fill reali 1-2
stat=[];P={}
for k,(nm,sym,mul,pt) in CLS.items():
    e=ent.get(sym,[]); s=sl.get(sym,[])
    def sm(v): return (len(v),np.mean(v),np.median(v),np.percentile(v,90)) if v else (0,0,0,0)
    ne,me,de,pe=sm(e); ns,ms,ds,ps=sm(s)
    ok_e=ne>=3; ok_s=ns>=3
    if k in ASSUNTI and not (ok_e and ok_s): 
        a=ASSUNTI[k]; B=(a[0],a[1]); C=(a[0]*2,a[1]*2); fonte='ASSUNTO'
    else:
        B=(max(me,0),max(ms,0)); C=(max(pe,0),max(ps,0)); fonte='misurato'
    P[k]=dict(mul=mul,B=B,C=C)
    stat.append(dict(classe=nm,simbolo=sym,ingr_n=ne,ingr_media=round(me,3),ingr_mediana=round(de,3),ingr_p90=round(pe,3),sl_n=ns,sl_media=round(ms,3),sl_mediana=round(ds,3),sl_p90=round(ps,3),
        punti_ingr_B=round(B[0]/pt),punti_sl_B=round(B[1]/pt),punti_ingr_C=round(C[0]/pt),punti_sl_C=round(C[1]/pt),fonte=fonte))
pd.DataFrame(stat).to_csv(OUT+'_STIME.csv',index=False,sep=';')
print(pd.DataFrame(stat).to_string())
def cls(sym):
    s=sym.upper()
    if s.startswith('XAUUSD'): return 'XAUUSD'
    if s in('US30F_T','U30USD_T') or s.startswith('US30'): return 'US30'
    if s.startswith('NASUSD') or s.startswith('US100'): return 'US100'
    if s.startswith('TSLA'): return 'TSLA'
    if s=='USDJPY': return 'JPY'
    return None
# ---------- 2) parser report ----------
deal=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>(\d+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>[\d. -]+</td><td>([^<]*)</td>')
orde=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>[A-Za-z0-9_.]+</td><td>(buy stop|sell stop)</td><td colspan="2">([\d.]+) / ([\d.]+)</td><td>([\d.]+)</td>')
def trades(t):
    ordp={oid:(ty,float(px)) for ts,oid,ty,v,v2,px in orde.findall(t)}
    opens={'buy':[],'sell':[]}; out=[]
    for ts,ty,io,vol,price,oid,c,sw,p,cm in deal.findall(t):
        ts=dt.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S')
        if io=='in':
            s=None
            if oid in ordp: s=(float(price)-ordp[oid][1])*(1 if ordp[oid][0].startswith('buy') else -1)
            opens[ty].append((ts,float(vol),num(c),s))
        else:
            k='sell' if ty=='buy' else 'buy'
            if not opens[k]: continue
            e,v0,c0,s=opens[k].pop(0)
            out.append((e,ts,v0,c0+num(c)+num(sw)+num(p),cm.strip().lower().startswith('sl'),s))
    return out
def hdr(t):
    s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(k,pat=r'([^|]*)'):
        m=re.search(re.escape(k)+r'\|'+pat+r'\|',s); return m.group(1) if m else ''
    return dict(expert=g('Expert:'),sym=g('Simbolo:'),per=g('Periodo:'),dep=g('Deposito Iniziale:'),mag=(re.search(r'(?:EA_MagicNumber|Magic[A-Za-z]*)=(\d+)',s) or [0,''])[1],
                com=(re.search(r'EA_Comment=([^|]*)',s) or [0,''])[1],qual=g('Qualità dello Storico:'),val=g('Valuta:'),pf=g('Fattore di Profitto:'))
def metr(net,dep):
    net=np.array(net); n=len(net)
    if n==0: return None
    w=net[net>0].sum(); l=-net[net<0].sum(); pf=w/l if l>0 else np.inf
    c=np.cumsum(net); pk=np.maximum.accumulate(np.r_[0,c])[1:]; dd=(pk-c).max()
    return dict(pf=pf,net=net.sum(),dd_abs=dd,dd_pct=100*dd/dep,wr=100*(net>0).mean(),n=n,rf=(net.sum()/dd if dd>0 else np.inf))
VF={}
_rows=list(csv.DictReader(open('/home/user/GITHUB/report/SLIPPAGE_ORO_PREZZI_BASSI_PROXY_2026-12-21.csv')))
_ref=[float(r['rng_p90']) for r in _rows if r['yr']=='2027'][0]
for r in _rows:
    if r['yr']!='2027': VF[int(r['yr'])]=float(r['rng_p90'])/_ref
seen=set(); R=[]
files=sorted(glob.glob(SP+'/**/*.htm',recursive=True))
for fp in files:
    b=open(fp,'rb').read(); h=hashlib.md5(b).hexdigest()
    if h in seen: continue
    seen.add(h)
    try: t=b.decode('utf-16')
    except: continue
    H=hdr(t); k=cls(H['sym'])
    if not k: continue
    tr=trades(t)
    if len(tr)<5: continue
    try: dep=num(H['dep'])
    except: continue
    m=re.search(r'UBSR(\d+[A-Z]?)_([A-Za-z0-9]+)_M\d_\d+_(\d{4})',fp)
    rid,job,yr=(m.group(1),m.group(2),m.group(3)) if m else ('','','')
    pm=P[k]; res={}
    for sc,key in (('A',None),('B','B'),('C','C'),('Bv','B')):
        nets=[]
        for e,x,lot,net,isl,ts in tr:
            cost=0.0
            if key:
                se,sx=pm[key]
                if sc=='Bv' and k=='XAUUSD': fv=VF.get(e.year,1.0); se*=fv; sx*=fv
                tsl=max(ts,0.0) if ts is not None else 0.0
                cost+=max(se-tsl,0.0)*lot*pm['mul']
                if isl: cost+=sx*lot*pm['mul']
            nets.append(net-cost)
        res[sc]=metr(nets,dep)
    R.append(dict(file=os.path.relpath(fp,SP),round=rid,job=job,anno=yr,ea=H['com'] or H['expert'],expert=H['expert'],magic=H['mag'],simbolo=H['sym'],periodo=H['per'],deposito=dep,valuta=H['val'],qualita=H['qual'],classe=CLS[k][0],res=res,pf_tester=H['pf']))
print('report unici modellabili:',len(R))
# ---------- 3) uscita ----------
long=[];wide=[]
def verdict(r):
    A,B,C=r['res']['A'],r['res']['B'],r['res']['C']
    if B['pf']<1.10 or B['net']<=0: return 'DEGRADA'
    if B['pf']>=1.15 and C['pf']>=1.10 and C['pf']>=0.80*A['pf'] and C['dd_pct']<=1.5*A['dd_pct']+1e-9 and C['net']>0: return 'ROBUSTO'
    return 'SENSIBILE'
NOMI=('Golden','YenZoe','DowCla','NasLory','ScalpTommy','StefyGold','ArtuGolden','ArtùGolden','ZoeGoldie','GoldHarbor','MaxGold','ClauOro','ZoeNikkey','Kira','Artù','Jack','LoryXau','EmilyXau','GinoLeo','ReapKira','TommyPhantom','MaxBot','DowNostro','HangsanJPY','Nas100L','Claudio','GoldenZoe','GoldenArtu','Gold Ichi','Ichi','ClauBigben','DayGoldie','Euro','YenStefy','JP225C15','Zoe')
for r in R:
    A=r['res']['A']; nostro=any(r['ea'].startswith(n) for n in NOMI)
    v=verdict(r)
    for sc in 'ABC':
        m=r['res'][sc]
        long.append(dict(EA=r['ea'],set_job=f"R{r['round']}_{r['job']}",anno_o_finestra=r['periodo'],simbolo=r['simbolo'],scenario={'A':'A ottimistico','B':'B realistico','C':'C stress'}[sc],
            PF=round(m['pf'],3),Net_Profit=round(m['net'],0),Max_DD_pct=round(m['dd_pct'],2),Win_Rate=round(m['wr'],1),N_trade=m['n'],Recovery_Factor=round(m['rf'],2),
            delta_PF_pct=round(100*(m['pf']/A['pf']-1),1) if A['pf'] else 0,delta_Net_pct=round(100*(m['net']/A['net']-1),1) if A['net'] else 0,
            nostro=int(nostro),verdetto=v,file=r['file']))
    B,C=r['res']['B'],r['res']['C']
    wide.append(dict(EA=r['ea'],set_job=f"R{r['round']}_{r['job']}",periodo=r['periodo'],simbolo=r['simbolo'],n=A['n'],PF_A=round(A['pf'],2),PF_B=round(B['pf'],2),PF_C=round(C['pf'],2),
        dPF_B=round(100*(B['pf']/A['pf']-1),1),dPF_C=round(100*(C['pf']/A['pf']-1),1),Net_A=round(A['net']),Net_B=round(B['net']),Net_C=round(C['net']),
        PF_Bv=round(r['res']['Bv']['pf'],2),Net_Bv=round(r['res']['Bv']['net']),DD_A=round(A['dd_pct'],2),DD_B=round(B['dd_pct'],2),DD_C=round(C['dd_pct'],2),WR_A=round(A['wr'],1),RF_A=round(A['rf'],2),RF_C=round(C['rf'],2),nostro=int(nostro),verdetto=v,qualita=r['qualita']))
pd.DataFrame(long).to_csv(OUT+'_LUNGO.csv',index=False,sep=';')
W=pd.DataFrame(wide); W.to_csv(OUT+'_LARGO.csv',index=False,sep=';')
print(W.groupby(['nostro','verdetto']).size())
