# Confronto 18 ingressi della collega con V6 (Midas M3). Criteri: report/MIDA_VIOLETTA_18_CONFRONTO_CRITERI_2026-12-23.md
import re,sys,numpy as np,pandas as pd
src=open('/home/user/GITHUB/backtest_runner/simulatore/mida_collega_v6.py').read()
src=src[:src.index("PER={")]
ns={'__name__':'v6'}; exec(compile(src,'v6','exec'),ns)
g=lambda k: ns[k]
out=[]
def P(s): out.append(s); print(s,flush=True)
c=pd.read_csv('/root/.claude/uploads/c2d73886-9ef2-5105-8937-d770bc36d6df/83980813-MIDAS_Asia_M3_18_ingressi.csv')
c['t']=pd.to_datetime(c.ingresso_server)
# 1) orologio: prezzo d'ingresso contro close M1 FTMO a offset 1h / 2h
m1=g('m1').set_index('time')
P('## 1) Orologio del suo server (prezzo d ingresso contro chiusura M1 FTMO)')
ok=0; rows=[]
for _,r in c.iterrows():
    t=r.t.floor('min'); sh=2 if (pd.Timestamp('2026-03-29')<=t<pd.Timestamp('2026-11-01')) else 1
    best=None
    for dm in range(-2,3):
        tt=t+pd.Timedelta(hours=sh,minutes=dm)
        if tt in m1.index:
            x=m1.loc[tt]; v=min(abs(x.close-r.prezzo),abs(x.open-r.prezzo))
            best=v if best is None else min(best,v)
    o2 = best is not None and best<=1.0; ok+=o2; rows.append((r.ingresso_server,sh,best))
for a,b,v in rows: P(f'  {a} offset FTMO-suo {b}h  scarto prezzo {v if v is None else round(v,2)}')
P(f'  entro 1,0 USD: {ok}/18  (offset 2h in ora legale USA = suo server UTC+1; 1h in ora solare)')
# 2) finestra in UTC reale
c['utc']=c.t-pd.Timedelta(hours=1)
P('\n## 2) Finestra reale dei suoi ingressi (UTC = suo server - 1h)')
mins=(c.utc.dt.hour*60+c.utc.dt.minute)
P(f'  ingressi UTC min {mins.min()//60:02d}:{mins.min()%60:02d}  max {mins.max()//60:02d}:{mins.max()%60:02d}; fuori da 00:00-04:00 UTC: {int((mins>=240).sum())}/18; dentro 02:00-06:00 UTC: {int(((mins>=120)&(mins<360)).sum())}/18')
# 3) segnali V6 con due finestre
c3=g('c3'); u3=g('u3'); n3=g('n3')
def hit_list(variant,lo,hi):
    ns['inwin']=(u3>=lo)&(u3<hi)
    sg=ns['signals'](variant)
    tt=g('tt'); i1=g('i1')
    times={}
    for k,d in sg:
        j0=int(i1[k]); times.setdefault(pd.Timestamp(tt[j0]),set()).add(d)
    return sg,times
def ftmo_time(t):
    sh=2 if (pd.Timestamp('2026-03-29')<=t<pd.Timestamp('2026-11-01')) else 1
    return t.floor('min')+pd.Timedelta(hours=sh)
P('\n## 3) Quanti dei suoi 18 ingressi riproduce V6 (stesso minuto +-0, stessa direzione)')
res={}
for var in ['V6a','V6b']:
    for lab,(lo,hi) in {'finestra assunta 00:00-04:00 UTC':(0,237),'finestra dedotta 02:00-06:00 UTC':(120,357)}.items():
        sg,times=hit_list(var,lo,hi)
        n=0; miss=[]
        for _,r in c.iterrows():
            ft=ftmo_time(r.t); d=1 if r.direzione=='buy' else -1
            if d in times.get(ft,set()): n+=1
            else: miss.append(r.ingresso_server)
        nin=sum(1 for k,d in sg if pd.Timestamp(g('tt')[int(g('i1')[k])])>=pd.Timestamp('2026-04-20') and pd.Timestamp(g('tt')[int(g('i1')[k])])<=pd.Timestamp('2026-11-12'))
        res[(var,lab)]=(n,miss)
        P(f'  {var} {lab}: riprodotti {n}/18 ; segnali V6 grezzi nel suo periodo (20/04-12/11): {nin}')
# 4) diagnosi filtri sui suoi ingressi (V6a, finestra dedotta)
P('\n## 4) Stato dei filtri di V6a alla barra del suo ingresso (ciclo = segno; 1 = a favore, 0 = contro)')
cl=g('c3'); st=g('st'); su=g('su'); cy3=g('cy3');cy15=g('cy15');cy60=g('cy60'); e9,e21,e50,e200,C3=g('e9'),g('e21'),g('e50'),g('e200'),g('C3'); slope=g('slope50'); flip=g('flip'); sgn=g('sgn'); recent=g('recent')
cnt={}
for _,r in c.iterrows():
    ft=ftmo_time(r.t); d=1 if r.direzione=='buy' else -1
    k=np.nonzero(cl==np.datetime64(ft,'m'))[0]
    if len(k)==0: P(f'  {r.ingresso_server}: barra non trovata'); continue
    k=int(k[0]); s_=dict(
        flipSAR=int(flip[k] and su[k]==d), SAR=int(su[k]==d), ST=int(st[k]==d), c3=int(sgn(cy3)[k]==d), c15=int(sgn(cy15)[k]==d), c60=int(sgn(cy60)[k]==d),
        rec=int(recent(d,2)[k]),
        ema=int((e9[k]>e21[k]>e50[k] and slope[k]>0) if d==1 else (e9[k]<e21[k]<e50[k] and slope[k]<0)),
        e200=int(C3[k]>e200[k] if d==1 else C3[k]<e200[k]))
    bad=[a for a,b in s_.items() if b==0]
    for a in bad: cnt[a]=cnt.get(a,0)+1
    P(f'  {r.ingresso_server} {r.direzione:4s} '+' '.join(f'{a}={b}' for a,b in s_.items())+f'  -> filtri non soddisfatti: {",".join(bad) if bad else "nessuno"}')
P('  conteggio filtri non soddisfatti sui 18: '+str(dict(sorted(cnt.items(),key=lambda x:-x[1]))))
# 5) PF di V6a con finestra dedotta nel suo periodo
P('\n## 5) V6a con la finestra dedotta (02:00-06:00 UTC), nel periodo 2026-04..11 e su tutto lo storico')
ns['inwin']=(u3>=120)&(u3<357)
sg=ns['signals']('V6a'); t,sk=ns['run'](sg); tg,_=ns['run'](sg,cost=0.0)
st_=ns['stats']
P('  periodo suo 2026-04-20..2026-11-12: NETTO '+str(st_(t,t0='2026-04-20',t1='2026-11-12'))+' | LORDO '+str(st_(tg,t0='2026-04-20',t1='2026-11-12')))
for k_,(a,b) in {'IS 2017.07-22':(2017,2022),'OOS 2023-24':(2023,2024),'HO 2025-26':(2025,2026)}.items(): P(f'  {k_}: NETTO {st_(t,a,b)} | LORDO PF {st_(tg,a,b).get("pf")}')
P('  per anno PF: '+' '.join(f'{y}:{st_(t,y,y).get("pf")}({st_(t,y,y).get("n")})' for y in range(2017,2027)))
open('/home/user/GITHUB/report/MIDA_VIOLETTA_18_CONFRONTO_RISULTATI_2026-12-23.txt','w').write('\n'.join(out))
# 6) esiti: R suo contro R di V6a sugli ingressi riprodotti (finestra dedotta)
P('\n## 6) Esiti sugli ingressi riprodotti (R = netto / (lotti*100*distanza SL))')
c['R']=c.netto_USD/(c.lotti*100*c.distanza_SL_USD_oz)
gp=c.netto_USD[c.netto_USD>0].sum(); gl=-c.netto_USD[c.netto_USD<0].sum()
P(f'  suo: 18 operazioni, netto {c.netto_USD.sum():.2f} USD, PF {gp/gl:.2f}, vincenti {(c.netto_USD>0).sum()}, sumR {c.R.sum():.2f}, R medio {c.R.mean():.3f}, costo medio {(-c.commissioni_e_swap_USD/(c.lotti*100)).mean():.3f} USD/oz a giro')
tt_=t.set_index('t_in')
rows=[]
for _,r in c.iterrows():
    ft=ftmo_time(r.t); d=1 if r.direzione=='buy' else -1
    m=t[(t.t_in==np.datetime64(ft,'m'))&(t.d==d)]
    if len(m): rows.append((r.ingresso_server,round(r.R,2),round(float(m.r.iloc[0]),2)))
P('  ingresso | R suo | R V6a (costo 0,35): '+'; '.join(f'{a[5:16]} {x} / {y}' for a,x,y in rows))
if rows:
    a=np.array([x for _,x,_ in rows]); b=np.array([y for _,_,y in rows])
    P(f'  riprodotti anche come operazione: {len(rows)}  sumR suo {a.sum():.2f}  sumR V6a {b.sum():.2f}  stesso segno {int((np.sign(a)==np.sign(b)).sum())}/{len(rows)}')
open('/home/user/GITHUB/report/MIDA_VIOLETTA_18_CONFRONTO_RISULTATI_2026-12-23.txt','w').write('\n'.join(out))
