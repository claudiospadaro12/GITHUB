"""[5 EA: + GoldJack e Dow g di Wim, finestra 2024-09-26..2026-11-13] Challenge FTMO 2-step 80.000 con i NOSTRI 3 EA: GoldenZoe (v1.14 chiusura venerdi V2), GoldenArtu (P3), GBPUSD RSI pullback H (EAF_RSIPB_GBPUSD_H).
Fase 1 +10%, Fase 2 +5%, giornaliero 5%, totale 10% statico, sizing % sul saldo chiuso. Partenze mensili 2014-12..2024-09. Flottante: Zoe/Artu da M1; GBPUSD stimato (perdita: -R finale su tutti i giorni; vincita: 0)."""
import os,sys,json,itertools
os.environ['FRI']='2'
import numpy as np,pandas as pd
src=open('/home/user/GITHUB/backtest_runner/simulatore/gz_artu_dd_flottante.py').read().split("out=['# DD flottante")[0]
exec(src)
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); import fastsim as F
s=json.load(open('/home/user/GITHUB/ea_factory/specs/EAF_RSIPB_GBPUSD_H.json')); s.setdefault('shield',{})['friday_close_hr']=int(os.environ.get('GBP_FRI','-1')); dd_,mm_=F.carica_mercato(s['market']); G=F.simula(s,dd_,mm_)
G=G[(G.t_out>='2014-12-01')&(G.t_out<='2026-11-13')]
print('GBPUSD_H operazioni',len(G),flush=True)
GD={}  # giorno -> lista (id, fmin, fend, R, is_exit)
for k,t in enumerate(G.itertuples()):
    days=pd.bdate_range(t.t_in.normalize(),t.t_out.normalize())
    for q,u in enumerate(days):
        ex=(q==len(days)-1); f=min(t.R,0.0)
        GD.setdefault(np.datetime64(u,'D'),[]).append((k,f,f,t.R,ex))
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

T_END=pd.Timestamp('2026-11-13')
B0=80000.0; LIM_D=0.05; LIM_T=0.10; CAP=900
def phase(start,target,rz,ra,rg,kd=0.0,kj=0.0):
    ch=[t for t in chain(pd.Timestamp(start)) if t['texit']<=pd.Timestamp('2026-11-13')]
    gd={}
    for ti,t in enumerate(ch):
        for ri,row in enumerate(t['rows']): gd[np.datetime64(row[0],'D')]=(ti,ri)
    s0=np.datetime64(start,'D'); keys=set(gd)|set(d for d in A if d>=s0)|set(d for d in GD if d>=s0)|set(k for k in DOWD if k>=s0)|set(k for k in JACKD if k>=s0)
    days=sorted(d for d in keys if d>=s0 and d<=np.datetime64(T_END))
    Bc=B0; eq_prev=B0; oz=0.0; carry=0.0; open_=False; gsz={}; mx=0.0; mdd=0.0; peak=B0
    for n_,d in enumerate(days):
        if n_>CAP: return 'timeout',d,mx,mdd
        zmin=zend=0.0; zex=None
        if d in gd:
            ti,ri=gd[d]; t=ch[ti]; _,fmin,fend=t['rows'][ri]
            if ri==0 and rz>0: oz=Bc*rz/100.0/t['risk']
            zmin=oz*fmin if rz>0 else 0; zend=oz*fend if rz>0 else 0; open_=True
            if ri==len(t['rows'])-1: zex=oz*t['freal'] if rz>0 else 0.0
        elif open_: zmin=zend=carry
        amin=ap=0.0
        if ra>0 and d in A:
            rk=Bc*ra/100.0; R,f=A[d]; amin=rk*f; ap=rk*R
        gmin=gend=gp=0.0
        if rg>0 and d in GD:
            for (k,fm,fe,R,ex) in GD[d]:
                if k not in gsz: gsz[k]=Bc*rg/100.0
                gmin+=gsz[k]*fm; gend+=gsz[k]*fe
                if ex: gp+=gsz[k]*R; gend-=gsz[k]*fe; del gsz[k]
        dp,dn=DOWD.get(d,(0.0,0.0)); jp,jn=JACKD.get(d,(0.0,0.0)); wp=kd*dp+kj*jp; wn=kd*dn+kj*jn
        emin=Bc+zmin+amin+gmin+wn
        loss=eq_prev-emin; mx=max(mx,loss/B0)
        if loss>=LIM_D*B0: return 'daily',d,mx,mdd
        if emin<=B0*(1-LIM_T): return 'total',d,mx,mdd
        if zex is not None: Bc+=zex; zend=0.0; open_=False
        Bc+=ap+gp+wp; carry=zend
        eq_end=Bc+(zend if open_ else 0.0)+gend; peak=max(peak,eq_end); mdd=max(mdd,(peak-emin)/B0)
        eq_prev=eq_end
        if Bc>=B0*(1+target) and not open_ and not gsz: return 'pass',d,mx,mdd
    return 'open',None,mx,mdd

starts=list(pd.date_range('2024-09-26',T_END-pd.Timedelta(days=150),freq='7D'))
import sys as _s
def one(rz,ra,rg,kd,kj):
    tot=[];fail=0;inc=0
    for st in starts:
        o1,d1,m1,dd1=phase(str(st.date()),0.10,rz,ra,rg,kd,kj)
        if o1 in('daily','total'): fail+=1; continue
        if o1!='pass': inc+=1; continue
        d1n=pd.Timestamp(d1)+pd.Timedelta(days=1)
        o2,d2,m2,dd2=phase(str(d1n.date()),0.05,rz,ra,rg,kd,kj)
        if o2 in('daily','total'): fail+=1; continue
        if o2!='pass': inc+=1; continue
        tot.append((pd.Timestamp(d2)-st).days)
    n=len(starts)
    return dict(zoe=rz,artu=ra,gbp=rg,dow_lotti=round(kd*0.1,2),jack_lotti=round(kj*0.1,2),ok=len(tot),fail=fail,inc=inc,n=n,med=float(np.median(tot)) if tot else np.nan,p75=float(np.percentile(tot,75)) if tot else np.nan)
if __name__=='__main__':
    res=[]
    for rz,ra,rg,kd,kj in itertools.product((0.5,0.9,1.3),(0,0.5,0.9),(0,0.9),(0,15.5,31.0),(0,4.0,9.0,13.0)):
        res.append(one(rz,ra,rg,kd,kj)); print(res[-1],flush=True)
    pd.DataFrame(res).to_csv('/home/user/GITHUB/report/CHALLENGE_5EA_80K_2026-12-01.csv',index=False)
