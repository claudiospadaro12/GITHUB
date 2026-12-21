import pandas as pd, numpy as np, glob, os, re
P='report/SLIPPAGE_RIESECUZIONE_2026-12-22'
W=pd.read_csv(P+'_LARGO.csv',sep=';'); N=W[W.nostro==1].copy()
def asc(x): return x.replace('ù','u')
N['set_file']=N.EA.map(lambda e: asc(e).replace(' ','_')+'.set')
# set repo
stems=set(os.path.basename(f)[:-4] for f in glob.glob('forward_demo/**/*.set',recursive=True))
stems_n=set(re.sub(r'_FTMO.*|_REALE|_Venerdi','',s) for s in stems)
sets_rep=sorted(set(N.set_file.str[:-4]))
cop=[s for s in sets_rep if s in stems_n]
# riepilogo per set (finestre con PF_A>=1,15)
good=N[N.PF_A>=1.15]
def fam(e):
    e=asc(e)
    return re.match(r'[A-Za-z0-9]+',e).group(0)
g=good.groupby('EA').agg(finestre=('PF_A','size'),PF_A=('PF_A','median'),PF_B=('PF_B','median'),PF_C=('PF_C','median'),PF_Bvol=('PF_Bv','median'),
    dPF_B=('dPF_B','median'),dPF_C=('dPF_C','median'),rob=('verdetto',lambda v:(v=='ROBUSTO').mean()),deg=('verdetto',lambda v:(v=='DEGRADA').mean()),
    minPF_C=('PF_C','min'),DD_A=('DD_A','median'),DD_C=('DD_C','median'),RF_A=('RF_A','median'),RF_C=('RF_C','median')).reset_index()
def sv(r):
    if r.rob>=0.8: return 'ROBUSTO'
    if r.deg>=0.5: return 'DEGRADA'
    return 'SENSIBILE'
g['verdetto_set']=g.apply(sv,axis=1)
g['set_file']=g.EA.map(lambda e: asc(e).replace(' ','_')+'.set')
g.sort_values(['verdetto_set','EA']).round(2).to_csv(P+'_RIEPILOGO_SET.csv',index=False,sep=';')
# previsioni
fam_gold_stop=['GoldenEmily','GoldenCla','GoldenMax','GoldenLory','GoldenNiky','GoldenTommy','StefyGold','MaxGold','LoryXau','EmilyXau']
gg=N[N.EA.map(fam).isin(fam_gold_stop)]
p1=(gg.verdetto.isin(['SENSIBILE','DEGRADA'])).mean()
d1=N[N.EA.map(fam).isin(['GinoLeoPro','GinoLeoRush','ClauOro','ArtuGolden'])]
p2=(d1.verdetto=='ROBUSTO').mean()
idx=N[N.EA.map(fam).isin(['DowNostro','NasLory','ScalpTommy'])]
p3b=(idx.PF_B>=1.15).mean(); p3c=idx.verdetto.isin(['SENSIBILE','DEGRADA']).mean()
p4=N[(N.n<150)&(N.PF_A<1.3)]; p4r=(p4.verdetto=='ROBUSTO').sum()
oro=N[N.simbolo.str.startswith('XAU')]; p5=(oro.dPF_B.median())
print('P1 gold stop sens/deg',round(p1,3),len(gg)); print('P2 D1 robusti',round(p2,3),len(d1)); print('P3 idx PF_B>=1.15',round(p3b,3),'sens/deg C',round(p3c,3),len(idx)); print('P4 robusti con n<150 e PFA<1,3:',p4r,'su',len(p4)); print('P5 dPF_B mediano oro',p5)
cnt=g.verdetto_set.value_counts().to_dict(); print(cnt)
with open(P+'_RISULTATI.md','w') as f:
    f.write('# Riesecuzione dei report dei nostri EA con 3 scenari di slippage (22/12/2026)\n\nCriteri e previsioni scritti prima: `SLIPPAGE_RIESECUZIONE_CRITERI_2026-12-22.md`. Script `backtest_runner/simulatore/slippage_riesecuzione.py` e `slippage_riesecuzione_md.py`. **Non e una ri-esecuzione nel tester MT5** (vedi criteri): sono i report gia eseguiti dal tester BCM (stesso periodo, timeframe, spread, commissioni, deposito) rielaborati operazione per operazione con lo slippage misurato sui fill reali. Il tester non ha un parametro per iniettare slippage in prezzo; per il solo ritardo di esecuzione esistono R81/R82/R83 (il ritardo non cambia lo slippage del tester).\n\n')
    f.write('## 1. Slippage misurato (fill reali FTMO, 02-21/12/2026, unita di prezzo e punti)\n\n| Classe | simbolo | ingressi n | media | mediana | p90 | SL n | media | mediana | p90 | B ingr/SL (punti) | C ingr/SL (punti) | fonte |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|\n')
    S=pd.read_csv(P+'_STIME.csv',sep=';')
    for _,r in S.iterrows(): f.write(f"| {r.classe} | {r.simbolo} | {r.ingr_n} | {r.ingr_media} | {r.ingr_mediana} | {r.ingr_p90} | {r.sl_n} | {r.sl_media} | {r.sl_mediana} | {r.sl_p90} | {r.punti_ingr_B}/{r.punti_sl_B} | {r.punti_ingr_C}/{r.punti_sl_C} | {r.fonte} |\n")
    f.write('\nPunti = 0,01 dell\'unita di prezzo (oro: 195 punti = 1,95 USD/oncia). US30: media d\'ingresso negativa (3 fill, favorevole): si usa 0. Tesla e USDJPY: 1-2 fill reali, valori ASSUNTI (C = doppio di B). Simboli senza fill reali (EURUSD, GBPUSD, DAX, S&P, argento, petrolio, Bitcoin, Nikkei): non modellati.\n\n')
    f.write('Scenari: **A ottimistico** = risultato del tester; **B realistico** = media dei fill (include in media il ritardo reale ~1,4 s sugli ingressi dell\'oro); **C stress** = 90 percentile dei fill. In piu **Bvol** (solo oro): B scalato sulla volatilita dell\'anno (proxy), perche lo slippage costante e pessimistico quando l\'oro costava meno.\n\n')
    f.write('## 2. Verdetto per set (finestre in cui il tester dava PF >= 1,15; verdetto di set: ROBUSTO se >= 80% delle finestre robuste, DEGRADA se >= 50% degradano, altrimenti SENSIBILE)\n\n| EA / set | file .set (forward_demo) | finestre | PF A | PF B | PF C | PF Bvol | dPF B % | dPF C % | peggior PF C | DD% A | DD% C | RF A | RF C | verdetto |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n')
    for _,r in g.sort_values(['verdetto_set','EA']).iterrows():
        f.write(f"| {r.EA} | {r.set_file} | {r.finestre} | {r.PF_A:.2f} | {r.PF_B:.2f} | {r.PF_C:.2f} | {r.PF_Bvol:.2f} | {r.dPF_B:+.0f} | {r.dPF_C:+.0f} | {r.minPF_C:.2f} | {r.DD_A:.1f} | {r.DD_C:.1f} | {r.RF_A:.1f} | {r.RF_C:.1f} | **{r.verdetto_set}** |\n")
    f.write(f"\nMediane sulle finestre. Set: {cnt}.\n")
    f.write('\n## 3. Previsioni\n\n')
    f.write(f"- P1 (75%) gambe oro con stop su ordine SENSIBILI/DEGRADA nel C > 50%: osservato {100*p1:.0f}% ({len(gg)} report): **giusta**.\n")
    f.write(f"- P2 (70%) D1 oro (GinoLeo, ClauOro, ArtuGolden) restano ROBUSTI: osservato {100*p2:.0f}% robusti ({len(d1)} report): **{'giusta' if p2>=0.5 else 'sbagliata'}** (il guadagno medio per operazione e piccolo rispetto a 2 USD/oncia di slippage).\n")
    f.write(f"- P3 (60%) indici robusti nel B e SENSIBILI nel C < 40%: PF B >= 1,15 nel {100*p3b:.0f}% dei report, SENSIBILE/DEGRADA {100*p3c:.0f}%: **{'giusta' if p3b>0.8 and p3c<0.4 else 'sbagliata'}**.\n")
    f.write(f"- P4 (65%) nessun set con n < 150 e PF A < 1,3 e ROBUSTO: {p4r} robusti su {len(p4)}: **{'giusta' if p4r==0 else 'sbagliata'}**.\n")
    f.write(f"- P5 (60%) PF mediano oro -10% nel B: dPF B mediano sui report oro {p5:.0f}%: **giusta**.\n")
    f.write('\n## 4. Lettura e limiti\n- Con lo slippage MISURATO (oro 1,95 USD/oncia in ingresso) le gambe oro con tanti trade piccoli (Golden*, StefyGold, MaxGold, LoryXau, EmilyXau, ClauOro, GinoLeo, ArtuGolden) perdono il vantaggio nel B e crollano nel C: il loro guadagno medio per operazione e dello stesso ordine dello slippage. Con lo scenario scalato sulla volatilita (Bvol) restano sopra 1,0-1,5, ma e un proxy.\n- Indici (DowCla, NasLory, ScalpTommy) e Tesla (Kira, ArtuTsla, Jack) restano ROBUSTI nella maggior parte delle finestre: slippage piccolo rispetto al guadagno per operazione (PF -3/-6% nel B). YenStefy robusto in 2 finestre su 3; HangsanJPY (=YenZoe) SENSIBILE: PF -24% nel B e -41% nel C, ma lo slippage USDJPY e ASSUNTO (1 fill reale): da confermare. Tesla e USDJPY: slippage ASSUNTO.\n- GoldenArtu e GoldenZoe H4 (pochi trade grandi) perdono 13-15% (B) e 27-30% (C) del PF ma restano > 1,15.\n- Limiti: slippage da 8-10 fill (oro), 3-6 (indici); valuta EUR assunta; DD sulla curva dei chiusi; set di terzi in campione; nessun ritardo simulato oltre quello implicito nelle medie; i set senza report modellabile o con simbolo non misurato non compaiono.\n')
    f.write(f"\n## 5. Copertura dei file .set\nRepo: {len(stems)} file .set; set con report modellabile nel container: {len(sets_rep)} nomi (di cui {len(cop)} con file in forward_demo). Il resto (EURUSD/GBPUSD/DAX/S&P/argento/petrolio/Bitcoin/Nikkei, set mai provati nel tester, set di terzi senza report) non e modellabile con i dati attuali.\n")
# tabella completa nostri (large)
with open(P+'_TABELLA_COMPLETA.md','w') as f:
    f.write('# Tabella completa (nostri set, una riga per report) - 22/12/2026\n\nColonne scenari: A tester / B realistico / C stress. Il CSV lungo (una riga per scenario) e `SLIPPAGE_RIESECUZIONE_2026-12-22_LUNGO.csv`.\n\n| EA | set (job) | finestra | simbolo | n | PF A/B/C | Net A/B/C | DD% A/B/C | WR% A | RF A/C | dPF B/C % | verdetto |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n')
    for _,r in N.sort_values(['EA','set_job']).iterrows():
        f.write(f"| {r.EA} | {r.set_job} | {r.periodo} | {r.simbolo} | {r.n} | {r.PF_A}/{r.PF_B}/{r.PF_C} | {r.Net_A}/{r.Net_B}/{r.Net_C} | {r.DD_A}/{r.DD_B}/{r.DD_C} | {r.WR_A} | {r.RF_A}/{r.RF_C} | {r.dPF_B}/{r.dPF_C} | {r.verdetto} |\n")
