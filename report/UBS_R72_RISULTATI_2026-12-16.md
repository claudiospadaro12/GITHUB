# UBS R72: i 3 EA Tesla (MEDIO) con lo spread reale FTMO (16/12/2026)

Criteri e previsioni scritti prima: `UBS_R72_CRITERI_2026-12-16.md`. Zip `ANNO_ORO_GRADINI_UBSR72_20261216_2125`, parser `backtest_pipeline/ubs_r72_parse.py`, dati `UBS_NOTTE/RISULTATI_R72_2026-12-16.csv`. 27/27 passate valide, qualita 97%, 1 minuto, deposito 80.000. Spread proporzionale al prezzo: mediano 0,0825% (G3), 90 percentile 0,1216% (G4); R67/R68 avevano 13 punti fissi (~0,05%).

## Cancelli
- **G0** 27/27 valide, qualita 97%, operazioni >= 40: passato. **G1** i 3 controlli PROP su `TSLA13_T` = R67 al centesimo (133 op +2.285,81; 206 +5.234,88; 120 +6.908,22): passato. **G2** volume = MaxLots (136/107/154) nel 100% delle operazioni: passato.
- **G3 (spread mediano, PF >= 1,20 in A e B):** **JackTsla passa** (1,76 / 1,33); **KiraTsla NO** (A 1,186, B 1,35: manca 0,014); **ArtuTsla NO** (A 1,40, B **1,198**: manca 0,002). Soglie non toccate.
- **G4 (spread al 90 percentile):** nessuno passa: Kira 1,12 / 1,23, Artu 1,34 / 1,12, Jack 1,67 / 1,18 (B 1,180).

| EA | spread | PF A (2021-23) | PF B (2024-26) | netto A | netto B | vs R68 (13 punti) |
|---|---|---|---|---|---|---|
| KiraTsla | 0,0825% | 1,19 | 1,35 | 3.429 | 12.769 | PF 1,25 / 1,46; netto -22% / -21% |
| KiraTsla | 0,1216% | 1,12 | 1,23 | 2.296 | 8.506 | netto -48% / -47% |
| ArtuTsla | 0,0825% | 1,40 | 1,20 | 9.859 | 7.692 | PF 1,45 / 1,28; netto -10% / -27% |
| ArtuTsla | 0,1216% | 1,34 | 1,12 | 8.663 | 4.677 | netto -21% / -56% |
| JackTsla | 0,0825% | 1,76 | 1,33 | 11.757 | 7.788 | PF 1,88 / 1,55; netto -9% / -31% |
| JackTsla | 0,1216% | 1,67 | 1,18 | 10.496 | 4.713 | netto -18% / -58% |

Prezzo medio d'ingresso A 238-250 USD, B 310-333. Il PF scende in tutte le 6 finestre; il guadagno e piu sensibile nella finestra B (prezzo piu alto, quindi spread in punti piu largo: 0,0825% su 330 USD = 27 punti, il doppio dei 13 dei test).

## Previsioni (8/10 giuste)
P1 27/27: giusta. P2 G1: giusta. P3 G2: giusta. P4 PF cala ovunque: giusta. P5 Kira A < 1,20 (55%): avvenuta (1,186), giusta. **P6 Artu e Jack passano G3 (75%): sbagliata (Artu 1,198).** P7 tutti e 3 passano G3 (40%): non avvenuto, giusta. P8 tutti e 3 passano G4 (20%): non avvenuto, giusta. **P9 Jack passa G4 (75%): sbagliata (B 1,180).** P10 prezzo medio A 200-320: giusta.

## Lettura
- Con lo spread vero di sessione (mediano) regge solo JackTsla; Kira e Artu cadono per 0,014 e 0,002 sulla soglia 1,20, che e rumore statistico e non una bocciatura sostanziale, ma la regola scritta e quella e non si cambia. Il margine di sicurezza e comunque sparito: Kira e Artu a spread mediano valgono PF 1,19-1,40, a p90 1,12-1,34.
- Lo spread misurato e di UN giorno (mercoledi 16/12), solo 16:54-21:54 server; non coperti apertura 16:35-16:54, chiusura 22:00-22:50 (i set chiudono alle 22:50 server) e slippage sugli stop. Il test e a 1 minuto (non tick). Set di terzi in campione.
- Nessuna decisione presa (i Tesla non sono ancora caricati sull FTMO). Prima di caricarli: commissione su un trade chiuso, volume del primo ordine, spread nell'apertura e nelle ultime ore; decide Claudio (nessun consiglio su taglie). Se Claudio vuole, categoria "B" per Kira e Artu come decisione sua (come ClauBigben), con i cancelli scritti che restano non superati.
