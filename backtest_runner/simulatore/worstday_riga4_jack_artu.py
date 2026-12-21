#!/usr/bin/env python3
"""Giorno peggiore (chiuso) di Emily M + YenZoe M + DowCla M (riga 4, gambe UBS) con Jack e Artu Tesla MEDIO.
Uso: python3 -I worstday_riga4_jack_artu.py"""
import sys,glob,re,collections,datetime as D
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); import validator as V
CAP=80000.0
def rep(pat):
    g=glob.glob(pat,recursive=True); assert len(g)==1,(pat,g); return g[0]
def daily(df):
    d=collections.defaultdict(float)
    for r in df.itertuples(): d[r.chiude.date()]+=r.netto
    return d
S={}
S['Emily M']=daily(V.trades(rep('/tmp/claude-0/ct/z/UBSR25/UBSR25_T12B_*/**/report/*.htm')))
S['YenZoe M']=daily(V.trades(rep('/tmp/claude-0/ct/z/UBSR27/UBSR27_MEDIOFW2_*/**/report/*.htm')))
S['DowCla M']=daily(V.trades(rep('/tmp/claude-0/c1/r29/UBSR29_MEDIOF60_M1_*/**/report/*.htm')))
# Tesla R68 MEDIO per stagione di ingresso (S con ora legale USA, I con solare)
def nth_sun(y,m,n):
    d=D.date(y,m,1); d+=D.timedelta(days=(6-d.weekday())%7); return d+D.timedelta(days=7*(n-1))
def dst(d): return nth_sun(d.year,3,2)<=d<nth_sun(d.year,11,1)
def tesla(e):
    d=collections.defaultdict(float)
    for fin in ('A','B'):
        for ver in 'SI':
            df=V.trades(rep('/tmp/claude-0/r68/z/UBSR68_%sM%s%s_M1_*/**/report/*.htm'%(e,fin,ver)))
            for r in df.itertuples():
                if dst(r.apre.date())==(ver=='S'): d[r.chiude.date()]+=r.netto
    return d
S['Jack M']=tesla('JAC'); S['Artu M']=tesla('ART')
lo,hi=D.date(2021,1,1),D.date(2026,11,13)
def clip(d): return {k:v for k,v in d.items() if lo<=k<=hi}
S={k:clip(v) for k,v in S.items()}
def rapporto(nomi,etichetta):
    days=sorted(set().union(*[set(S[n]) for n in nomi]))
    c={k:sum(S[n].get(k,0) for n in nomi) for k in days}
    w=min(c.items(),key=lambda kv:kv[1])
    n1=sum(1 for v in c.values() if v<-0.01*CAP); n2=sum(1 for v in c.values() if v<-0.02*CAP)
    det=', '.join('%s %.2f%%'%(n,100*S[n].get(w[0],0)/CAP) for n in nomi)
    print('%-34s peggior giorno %.2f%% (%s) [%s] | giorni < -1%%: %d, < -2%%: %d | giorni con chiusure %d'%(etichetta,100*w[1]/CAP,w[0],det,n1,n2,len(days)))
    return w[1]/CAP*100,c
base=['Emily M','YenZoe M','DowCla M']
for n in base+['Jack M','Artu M']:
    d=S[n]; w=min(d.items(),key=lambda kv:kv[1]); print('%-10s peggior giorno chiuso %.2f%% (%s), operazioni-giorno %d'%(n,100*w[1]/CAP,w[0],len(d)))
print('---')
w3,c3=rapporto(base,'gambe UBS riga 4 (3)')
wJ,_=rapporto(base+['Jack M'],'+ Jack')
wA,_=rapporto(base+['Artu M'],'+ Artu')
w5,c5=rapporto(base+['Jack M','Artu M'],'+ Jack + Artu')
# coincidenza forzata (somma dei peggiori singoli)
pj=sum(min(S[n].values())/CAP*100 for n in base+['Jack M','Artu M'])
print('somma dei peggiori singoli (5 gambe, coincidenza forzata): %.2f%%'%pj)
pb=sum(min(S[n].values())/CAP*100 for n in base)
print('somma dei peggiori singoli (3 gambe UBS): %.2f%%'%pb)
OWN=2.05
print('limite superiore con le 4 gambe nostre (+%.2f%%): 3 gambe %.2f%% | 5 gambe storico %.2f%% | 5 gambe forzato %.2f%%'%(OWN,-w3+OWN,-w5+OWN,-pj+OWN))
# sovrapposizione giorni con chiusure di >=3 delle 5 gambe
days=sorted(set().union(*[set(S[n]) for n in base+['Jack M','Artu M']]))
k3=sum(1 for k in days if sum(1 for n in base+['Jack M','Artu M'] if k in S[n])>=3)
print('giorni con chiusure di >=3 gambe su 5: %d su %d (%.1f%%)'%(k3,len(days),100*k3/len(days)))
# giorni in perdita contemporanea di >=3 gambe
kl=sum(1 for k in days if sum(1 for n in base+['Jack M','Artu M'] if S[n].get(k,0)<0)>=3)
print('giorni con >=3 gambe in perdita lo stesso giorno: %d'%kl)
# i 5 giorni peggiori delle 5 gambe
for k,v in sorted(c5.items(),key=lambda kv:kv[1])[:5]: print(k,'%.2f%%'%(100*v/CAP),{n:round(100*S[n].get(k,0)/CAP,2) for n in base+['Jack M','Artu M'] if k in S[n]})
