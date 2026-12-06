#!/usr/bin/env python3
"""Challenge 80k Fase 1 con SOLO gamba/e Golden (serie giornaliere al minuto). Uso: sim_x.py <pkl> <ds> <starts:A|B> <out.csv> [PROP|MEDIO|ALTO]. Regole: perdita giornaliera 5% da equity di fine giorno precedente, totale 10% da 80000, obiettivo +10% con posizioni chiuse."""
import sys,pickle,itertools,numpy as np,pandas as pd
pk,ds,win,out=sys.argv[1:5]; PROF=sys.argv[5] if len(sys.argv)>5 else 'MEDIO'; S=pickle.load(open(pk,'rb')); S.update(pickle.load(open('/tmp/claude-0/yenzoe_series_A.pkl','rb'))); B0=80000.0; START=77755.5
NAMES=['GoldenCla','GoldenMax','GoldenTommy','GoldenLory','GoldenNiky','GoldenEmily']
starts=[str(x.date()) for x in pd.date_range('2013-01-01','2015-06-01',freq='MS')] if win=='A' else [str(x.date()) for x in pd.date_range('2020-01-01','2025-06-01',freq='MS')]+[str(x.date()) for x in pd.date_range('2025-01-01','2025-06-30',freq='W-MON')]
def run(names):
    XD={}
    for nm in names:
        for dy,v in S[(ds,nm,PROF)].items(): XD.setdefault(dy,[]).append((nm,)+v)
    days=sorted(XD); ok=fd=ft=op=0; tot=[]; wd=0.0
    for st in starts:
        s0=np.datetime64(st,'D'); Bc=START; eq_prev=START; xo=set(); res='open'; w=0.0
        for dy in [d for d in days if d>=s0]:
            xm=xe=xp=0.0
            for (nm,em,fe,rl,o) in XD[dy]:
                xm+=em; xe+=fe; xp+=rl
                (xo.add(nm) if o else xo.discard(nm))
            emin=Bc+xm; w=max(w,(eq_prev-emin)/B0)
            if eq_prev-emin>=0.05*B0: res='daily'; break
            if emin<=B0*0.90: res='total'; break
            Bc+=xp; eq_prev=Bc+xe
            if Bc>=B0*1.10 and not xo: res='pass'; tot.append((pd.Timestamp(dy)-pd.Timestamp(st)).days); break
        wd=max(wd,w)
        if res=='pass': ok+=1
        elif res=='daily': fd+=1
        elif res=='total': ft+=1
        else: op+=1
    n=len(starts); return dict(x='+'.join(a.replace('Golden','') for a in names),n=n,passa=round(100*ok/n),fall=round(100*(fd+ft)/n),nonfin=round(100*op/n),med=float(np.median(tot)) if tot else float('nan'),worst_day=round(100*wd,1))
def runp(items):
    # items: lista (nome, profilo)
    XDl={}
    for nm,pr in items:
        for dy,v in S[(ds,nm,pr)].items(): XDl.setdefault(dy,[]).append((nm+pr,)+v)
    return XDl
def run2(items):
    global S_
    import types
    XD=runp(items); days=sorted(XD); ok=fd=ft=op=0; tot=[]; wd=0.0
    for st in starts:
        s0=np.datetime64(st,'D'); Bc=START; eq_prev=START; xo=set(); res='open'; w=0.0
        for dy in [d for d in days if d>=s0]:
            xm=xe=xp=0.0
            for (nm,em,fe,rl,o) in XD[dy]:
                xm+=em; xe+=fe; xp+=rl
                (xo.add(nm) if o else xo.discard(nm))
            emin=Bc+xm; w=max(w,(eq_prev-emin)/B0)
            if eq_prev-emin>=0.05*B0: res='daily'; break
            if emin<=B0*0.90: res='total'; break
            Bc+=xp; eq_prev=Bc+xe
            if Bc>=B0*1.10 and not xo: res='pass'; tot.append((pd.Timestamp(dy)-pd.Timestamp(st)).days); break
        wd=max(wd,w)
        if res=='pass': ok+=1
        elif res=='daily': fd+=1
        elif res=='total': ft+=1
        else: op+=1
    n=len(starts); return dict(x='+'.join(a+b for a,b in items),n=n,passa=round(100*ok/n),fall=round(100*(fd+ft)/n),nonfin=round(100*op/n),med=float(np.median(tot)) if tot else float('nan'),worst_day=round(100*wd,2))
M='MEDIO'; rows=[]
for p in ('PROP','MEDIO','ALTO'): rows.append(run2([('YenZoe',p)]))
for g in ('GoldenMax','GoldenTommy','GoldenEmily'):
    rows.append(run2([(g,M)]))
    for p in ('PROP','MEDIO','ALTO'): rows.append(run2([(g,M),('YenZoe',p)]))
pd.DataFrame(rows).to_csv(out,index=False); print(pd.DataFrame(rows).to_string(index=False))
