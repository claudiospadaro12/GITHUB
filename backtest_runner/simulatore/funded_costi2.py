"""Prova di sensibilita COSTI DOPPI sul conto finanziato (primo ordine, NON una nuova simulazione). 
Gambe X (Golden, YenZoe, DowCla): costi extra = commissioni + swap MISURATI nei report del tester + spread ASSUNTO (oro 0,30 USD, USDJPY 0,015, Dow 1,8 pt),
raddoppiati = si sottrae una seconda volta; scalati col rapporto di lotti del profilo. Gambe 'base' (4 EA attuali): netto x0,5 (da PF costi x2 dei test Factory)."""
import json,csv,pandas as pd
R='report/'; res=json.load(open('/tmp/claude-0/costi_legs.json'))
SP={'GoldenCla':0.30,'GoldenMax':0.30,'GoldenTommy':0.30,'GoldenLory':0.30,'GoldenNiky':0.30,'GoldenEmily':0.30,'HangsanJPY':0.015,'DowNostro':1.8}
# lotti per profilo (rapporti): Golden da csv v2, Yen 0,04/0,09/0,15, Dow 2,5/4/5
lv={}
for row in csv.DictReader(open(R+'UBS_NOTTE/R20_SET_NOSTRI_V2_PROFILI_2026-12-05.csv'),delimiter=';'):
    n,_,rest=row['set'].partition('_'); 
    for sfx in ('PROP','MEDIO','ALTO'):
        if row['set'].split('_')[-2]==sfx: lv.setdefault(row['set'].split('_')[0],{})[sfx]=float(row['lotti_v2'])
MAP={'K035':'GoldenCla','K033':'GoldenMax','K064':'GoldenTommy','K030':'GoldenLory','K015':'GoldenNiky','K014':'GoldenEmily'}
# il csv usa nomi tipo GoldK014_TillH1 -> mappa su K0xx
G={}
for row in csv.DictReader(open(R+'UBS_NOTTE/R20_SET_NOSTRI_V2_PROFILI_2026-12-05.csv'),delimiter=';'):
    k=row['set'].split('_')[0].replace('Gold',''); 
    for sfx in ('PROP','MEDIO','ALTO'):
        if '_'+sfx+'_' in row['set']: G.setdefault(MAP[k],{})[sfx]=float(row['lotti_v2'])
RATIO={n:{p:G[n][p]/G[n]['MEDIO'] for p in G[n]} for n in G}
RATIO['YenZoe']={'PROP':0.04/0.09,'MEDIO':1.0,'ALTO':0.15/0.09}; RATIO['DowCla']={'PROP':2.5/4,'MEDIO':1.0,'ALTO':5/4}
KEY={'GoldenCla':'GoldenCla MEDIO','GoldenMax':'GoldenMax MEDIO','GoldenTommy':'GoldenTommy MEDIO','GoldenLory':'GoldenLory MEDIO','GoldenNiky':'GoldenNiky MEDIO','GoldenEmily':'GoldenEmily MEDIO','YenZoe':'HangsanJPY MEDIO','DowCla':'DowNostro MEDIO'}
SPK={'GoldenCla':0.30,'GoldenMax':0.30,'GoldenTommy':0.30,'GoldenLory':0.30,'GoldenNiky':0.30,'GoldenEmily':0.30,'YenZoe':0.015,'DowCla':1.8}
SP0={'GoldenCla':0.35,'GoldenMax':0.35,'GoldenTommy':0.35,'GoldenLory':0.35,'GoldenNiky':0.35,'GoldenEmily':0.35,'YenZoe':0.015,'DowCla':1.8}
def extra_yr(leg,prof):
    r=res[KEY[leg]]; spread=r['spread_cost']*SPK[leg]/SP0[leg]
    tot=abs(r['com'])+abs(min(r['swap'],0))+spread
    return tot/r['yrs']*RATIO[leg][prof]       # EUR/anno a 80k (lotti fissi del tester)
NM={'Max':'GoldenMax','Emily':'GoldenEmily','Lory':'GoldenLory','Niky':'GoldenNiky','Yen':'YenZoe','Dow':'DowCla'}
r=pd.read_csv(R+'FUNDED_ANNUO_RIEPILOGO_2026-12-07.csv')
base={m:r[(r.combo=='base')&(r.mult_base==m)].iloc[0] for m in (0.5,1.0,1.5)}
BF=0.5
out=[]
for x in r.itertuples():
    legs=[NM[t] for t in x.combo.split('+') if t in NM]
    dx=sum(extra_yr(l,x.profilo_gambe) for l in legs)/80000*100          # % annuo di 80k
    hasb='base' in x.combo.split('+'); m=x.mult_base if hasb else 0
    def bsub(col): return (1-BF)*getattr(base[m],col) if hasb else 0.0
    # colonne: med, med_2020-21, med_2024-25 (nomi con trattino)
    d=x._asdict()
    new=x.med-dx-bsub('med'); p=d['_11']-dx-bsub('_11') if False else None
    out.append(dict(combo=x.combo,profilo=x.profilo_gambe,mult=x.mult_base,med=x.med,extraX=dx,extraBase=bsub('med'),med_costi2=new,wd=x.wd,guard=x.guard))
o=pd.DataFrame(out); o.to_csv(R+'FUNDED_COSTI2_DATI_2026-12-07.csv',index=False); 
print(o.sort_values('med',ascending=False).head(14).round(1).to_string())
print(o[o.combo=='base'].round(1).to_string())
for l in ['GoldenEmily','GoldenMax','YenZoe','DowCla']: print(l,{p:round(extra_yr(l,p)) for p in ('PROP','MEDIO','ALTO')},'EUR/anno a 80k')
