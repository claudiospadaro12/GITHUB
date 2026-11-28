import sys,os,datetime as dt
import numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
from universal_scalper_all import load_m1,resample,prep
from tre_leve import entries_breakout
d=load_m1(['/tmp/claude-0/dati_ftmo*/ABTG_M1_XAUUSD_*.csv'],';')
r=resample(d,'4h'); O,H,L,C,atr,sig,ha,ks=prep(r); idx4=r.index; n=len(C)
e55=np.where(entries_breakout(C,H,L,55)==1,1,0)
D_START=pd.Timestamp('2014-12-01')
m=d.loc[d.index>=D_START]; mi=m.index.values; lo=m['low'].values; cl=m['close'].values; op=m['open'].values
mday=mi.astype('datetime64[D]')
SW=0.055/360.0
trades={}   # i_signal -> dict
def build(i):
    ent=O[i+1]; risk=3*atr[i]
    if risk<=0 or np.isnan(atr[i]): return None
    stop=ent-risk; ext=ent; start=i+1; j=None; px=None
    for k in range(start,n):
        if L[k]<=stop: px=min(O[k],stop); j=k; break
        ext=max(ext,H[k]); stop=max(stop,ext-3*atr[k])
    if j is None: return None
    ts=idx4[start]; te=idx4[j]
    if ts<D_START: return None
    a=np.searchsorted(mi,np.datetime64(ts)); b=np.searchsorted(mi,np.datetime64(te)); end=min(b+240,len(m)); k=b
    while k<end and lo[k]>px+1e-9 and not (op[k]<=px): k+=1
    k=min(k,len(m)-1)
    if k<=a: return None
    dd_=(mi[a:k+1]-mi[a]).astype('timedelta64[s]').astype(float)/86400.0
    swap=ent*SW*dd_
    fl_lo=(lo[a:k+1]-ent)-0.35-swap; fl_cl=(cl[a:k+1]-ent)-0.35-swap
    freal=(px-ent)-0.35-swap[-1]; fl_lo[-1]=freal; fl_cl[-1]=freal
    days=mday[a:k+1]; ud,first=np.unique(days,return_index=True)
    rows=[]
    for q,u in enumerate(ud):
        s=first[q]; e_=(first[q+1] if q+1<len(ud) else len(days))
        rows.append((u,fl_lo[s:e_].min(),fl_cl[e_-1]))
    return dict(i=i,j=j,risk=risk,rows=rows,freal=freal,tentry=pd.Timestamp(ts),texit=pd.Timestamp(mi[k]))
sigs=[i for i in range(120,n-1) if e55[i]==1 and idx4[i+1]>=D_START]
for i in sigs:
    t=build(i)
    if t: trades[i]=t
sig_arr=np.array(sorted(trades))
print('segnali',len(sig_arr),flush=True)
def nextsig(minidx):
    p=np.searchsorted(sig_arr,minidx); return sig_arr[p] if p<len(sig_arr) else None
B0=80000.0
def run(start,risk,target):
    B=B0; i=nextsig(0)
    # primo segnale con ingresso >= start
    ts_arr=[trades[k]['tentry'] for k in sig_arr]
    p=0
    while p<len(sig_arr) and trades[sig_arr[p]]['tentry']<start: p+=1
    while p<len(sig_arr):
        t=trades[sig_arr[p]]; oz=B*risk/100.0/t['risk']; eq_prev=B
        for (u,fmin,fend) in t['rows']:
            emin=B+oz*fmin
            if (eq_prev-emin)/B0>=0.05: return ('daily',pd.Timestamp(u))
            if emin<=B0*0.90: return ('total',pd.Timestamp(u))
            eq_prev=B+oz*fend
        B+=oz*t['freal']
        if B>=B0*(1+target): return ('pass',t['texit'])
        # prossimo segnale con indice >= j
        jn=t['j']; q=np.searchsorted(sig_arr,jn)
        p=q
    return ('open',None)

import re,glob
# ---- trade Dow Raptor (tester a tick, 0,1 lotti): CT4 g (2025-01-01 -> 2026-11-13) + hold-out g (2024-09-26 -> 2024-12-31)
def parse(f):
    b=open(f,'rb').read(); t=b.decode('utf-16' if b[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8','replace')
    t=re.sub(r'<[^>]*>','|',t); t=re.sub(r'\s*\|[\s|]*','|',t)
    j=t.find('|Affari|'); s=t[j:].split('|'); out=[]; k=0
    # righe: Ora|Affare|Simbolo|Tipo|Direzione|Volume|Prezzo|Ordine|Commissioni|Swap|Profitto|Bilancio|Commento
    ent={}
    for q in range(len(s)-12):
        if re.match(r'\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d$',s[q]) and s[q+2].startswith('U30USD') and s[q+4] in ('in','out'):
            tt=pd.Timestamp(s[q].replace('.','-',2))
            if s[q+4]=='in': ent=tt
            else:
                pr=float(s[q+10].replace(' ','')); sw=float(s[q+9].replace(' ','')); cm=float(s[q+8].replace(' ',''))
                out.append((ent,tt,pr+sw+cm))
    return out
files=[glob.glob('/tmp/claude-0/ct4/UBSCT4_CLV_US30_g_M4_100000_2025/*/report/*.htm')[0],glob.glob('/tmp/claude-0/ho/x/UBSHO_CLV_US30_g_M4_100000_2024/*/report/*.htm')[0]]
dow=sorted(sum([parse(f) for f in files],[]),key=lambda x:x[1])
print('Dow trade',len(dow),'netto a 0,1 lotti',round(sum(x[2] for x in dow),2),'primo',dow[0][0],'ultimo',dow[-1][1],flush=True)
DOWD={}
for a,b_,p in dow:
    dd=np.datetime64(b_.normalize()); x=DOWD.setdefault(dd,[0.0,0.0]); x[0]+=p; x[1]+=min(p,0.0)
W0=np.datetime64('2024-09-26'); T_END=pd.Timestamp('2026-11-13')
# correlazione giornaliera Dow (0,1 lotti) vs oro a rischio 1% fra W0 e T_END
def gold_chain(start,risk=1.0):
    p=0
    while p<len(sig_arr) and trades[sig_arr[p]]['tentry']<start: p+=1
    ch=[]
    while p<len(sig_arr):
        t=trades[sig_arr[p]]; ch.append(t); p=np.searchsorted(sig_arr,t['j'])
    return ch
def run2(start,rg,kd,target):
    ch=[t for t in gold_chain(start) if t['texit']<=T_END+pd.Timedelta(days=1)]
    gd={}
    for ti,t in enumerate(ch):
        for ri,row in enumerate(t['rows']): gd[row[0]]=(ti,ri)
    days=sorted(set(gd)|set(k for k in DOWD if k>=np.datetime64(start.normalize())))
    days=[x for x in days if np.datetime64(x)<=np.datetime64(T_END)]
    Bc=B0; eq_prev=B0; oz=0.0
    for dday in days:
        dday=np.datetime64(dday)
        emin_g=Bc; gend=Bc; exit_after=None
        if dday in gd:
            ti,ri=gd[dday]; t=ch[ti]; u,fmin,fend=t['rows'][ri]
            if ri==0: oz=Bc*rg/100.0/t['risk']
            emin_g=Bc+oz*fmin; gend=Bc+oz*fend
            if ri==len(t['rows'])-1: exit_after=oz*t['freal']
        dp,dn=DOWD.get(dday,(0.0,0.0))
        emin=emin_g+kd*dn
        if (eq_prev-emin)/B0>=0.05: return ('daily',dday)
        if emin<=B0*0.90: return ('total',dday)
        if exit_after is not None: Bc+=exit_after; gend=Bc
        Bc+=kd*dp
        eq_prev=(gend if exit_after is None else Bc)+(0 if exit_after is not None else kd*dp)
        if exit_after is None: eq_prev=gend+kd*dp
        if Bc>=B0*(1+target) : return ('pass',dday)
    return ('open',None)

# ---------- GoldJack (set n. 4, 0,1 StartLots): operazioni dai report R4 (2025-26 tick) e R5 (hold-out 2023-24, 1 minuto) ----------
import glob as _g
sys.path.insert(0,'/home/user/GITHUB/backtest_pipeline')
def _num(x): return float(x.replace(' ','').replace('\xa0',''))
def jdeals(h):
    t=open(h,'rb').read().decode('utf-16'); rows=[re.findall(r'<td[^>]*>([^<]*)</td>',r) for r in re.findall(r'<tr[^>]*>(?:<td[^>]*>[^<]*</td>)+</tr>',t)]
    dd=[r for r in rows if len(r)>=12 and re.match(r'\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d',r[0]) and r[3] in('buy','sell')]
    out=[]; ap={'buy':[],'sell':[]}
    for r in dd:
        ts=pd.Timestamp(r[0].replace('.','-',2))
        if r[4]=='in': ap[r[3]].append(ts)
        else:
            lato='sell' if r[3]=='buy' else 'buy'
            if ap[lato]: out.append((ap[lato].pop(0),ts,_num(r[10])+_num(r[8])+_num(r[9])))
    return out
jt=jdeals(_g.glob('/tmp/r5b/UBSR5_RP00H_*/*/report/*.htm')[0])+jdeals(_g.glob('/tmp/r4/UBSR4_RO04B_*/*/report/*.htm')[0])
jt=sorted([x for x in jt if x[1]>=pd.Timestamp('2024-09-26')],key=lambda x:x[1])
JACKD={}
for a,b_,p in jt:
    dd=np.datetime64(b_.normalize()); x=JACKD.setdefault(dd,[0.0,0.0]); x[0]+=p; x[1]+=min(p,0.0)
print('GoldJack trade',len(jt),'netto a 0,1 StartLots',round(sum(x[2] for x in jt),1),'ultimo',jt[-1][1],flush=True)
def run3(start,rg,kd,kj,target):
    ch=[t for t in gold_chain(start) if t['texit']<=T_END+pd.Timedelta(days=1)]
    gd={}
    for ti,t in enumerate(ch):
        for ri,row in enumerate(t['rows']): gd[row[0]]=(ti,ri)
    s0=np.datetime64(start.normalize())
    days=sorted(set(gd)|set(k for k in DOWD if k>=s0)|set(k for k in JACKD if k>=s0))
    days=[x for x in days if np.datetime64(x)<=np.datetime64(T_END)]
    Bc=B0; eq_prev=B0; oz=0.0
    for dday in days:
        dday=np.datetime64(dday); emin_g=Bc; gend=Bc; exit_after=None
        if dday in gd:
            ti,ri=gd[dday]; t=ch[ti]; u,fmin,fend=t['rows'][ri]
            if ri==0: oz=Bc*rg/100.0/t['risk']
            emin_g=Bc+oz*fmin; gend=Bc+oz*fend
            if ri==len(t['rows'])-1: exit_after=oz*t['freal']
        dp,dn=DOWD.get(dday,(0.0,0.0)); jp,jn=JACKD.get(dday,(0.0,0.0))
        emin=emin_g+kd*dn+kj*jn
        if (eq_prev-emin)/B0>=0.05: return ('daily',dday)
        if emin<=B0*0.90: return ('total',dday)
        add=kd*dp+kj*jp
        if exit_after is not None: Bc+=exit_after+add; eq_prev=Bc
        else: eq_prev=gend+add; Bc+=add
        if Bc>=B0*(1+target): return ('pass',dday)
    return ('open',None)
KD={'PROP':2400/155.0,'MEDIO':4800/155.0,'ALTO':8000/155.0}; RG={'PROP':0.5,'MEDIO':0.9,'ALTO':1.3}; KJ={'PROP':4.0,'MEDIO':9.0,'ALTO':13.0}
starts=pd.date_range('2024-09-26',T_END-pd.Timedelta(days=150),freq='7D'); print('partenze',len(starts),flush=True)
def stats(res,start_list):
    ok=[(pd.Timestamp(r[1])-s).days for r,s in zip(res,start_list) if r[0]=='pass']
    n=len(res); f_d=sum(r[0]=='daily' for r in res); f_t=sum(r[0]=='total' for r in res)
    return '%3.0f%% passate (%d/%d) | giorni: mediana %s, 10%%-90%% %s | fallite giornaliera %d, totale %d | non concluse %d'%(100*len(ok)/n,len(ok),n,
        ('%d'%np.median(ok)) if ok else '-',('%d-%d'%(np.percentile(ok,10),np.percentile(ok,90))) if len(ok)>2 else '-',f_d,f_t,n-len(ok)-f_d-f_t)

def seq(s,rg,kd,kj):
    r1=run3(s,rg,kd,kj,0.10)
    if r1[0]!='pass': return (('F1_'+r1[0]),None,None)
    d1=pd.Timestamp(r1[1]); s2=d1+pd.Timedelta(days=1)
    r2=run3(s2,rg,kd,kj,0.05)
    if r2[0]!='pass': return (('F2_'+r2[0]),(d1-s).days,None)
    return ('ok',(d1-s).days,(pd.Timestamp(r2[1])-s).days)
def riepilogo(nome,res,sub=None):
    n=len(res); ok=[r for r in res if r[0]=='ok']; tot=[r[2] for r in ok]; f1=[r[1] for r in ok]
    cnt={}
    for r in res: cnt[r[0]]=cnt.get(r[0],0)+1
    print('%-44s n=%2d | completate %2d (%3.0f%%) | giorni totali: mediana %s, 10-90%% %s, min %s max %s | Fase 1 mediana %s | esiti %s'%(nome,n,len(ok),100*len(ok)/n,
      ('%d'%np.median(tot)) if tot else '-',('%d-%d'%(np.percentile(tot,10),np.percentile(tot,90))) if len(tot)>2 else '-',min(tot) if tot else '-',max(tot) if tot else '-',('%d'%np.median(f1)) if f1 else '-',cnt),flush=True)
COMBO=[('PROP  oro+Dow+GoldJack',RG['PROP'],KD['PROP'],KJ['PROP']),('PROP  oro+Dow',RG['PROP'],KD['PROP'],0.0),
('MEDIO oro+Dow+GoldJack',RG['MEDIO'],KD['MEDIO'],KJ['MEDIO']),('MEDIO oro+Dow',RG['MEDIO'],KD['MEDIO'],0.0),
('ALTO  oro+Dow+GoldJack',RG['ALTO'],KD['ALTO'],KJ['ALTO']),('ALTO  oro+Dow',RG['ALTO'],KD['ALTO'],0.0),
('MIX oroALTO+DowMEDIO+JackALTO',RG['ALTO'],KD['MEDIO'],KJ['ALTO']),('MIX oroALTO+DowMEDIO+JackMEDIO',RG['ALTO'],KD['MEDIO'],KJ['MEDIO']),
('MIX oroMEDIO+DowMEDIO+JackALTO',RG['MEDIO'],KD['MEDIO'],KJ['ALTO'])]
print('\n##### TUTTE LE 90 PARTENZE (le partenze tardive hanno meno tempo: troncate dal 13/11/2026)')
for nome,rg,kd,kj in COMBO: riepilogo(nome,[seq(s,rg,kd,kj) for s in starts])
early=[s for s in starts if s<=pd.Timestamp('2025-03-31')]
print('\n##### SOLO PARTENZE FINO AL 31/03/2025 (almeno 590 giorni di dati: %d partenze)'%len(early))
for nome,rg,kd,kj in COMBO: riepilogo(nome,[seq(s,rg,kd,kj) for s in early])
