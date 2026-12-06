# UBS R28 - YenZoe versione FTMO (chiusura del venerdi 19:30 e 21:30 BCM): RISULTATO (06/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR28_20261206_1738`, 4/4 passate valide (1 minuto, deposito 80.000, USDJPY D1, YenZoe MEDIO 0,09 lotti, magic 983012; qualita storico 99-100%). Parser `ubs_r28_parse.py`, analisi `ubs_r28_analisi.py`, dati `UBS_NOTTE/RISULTATI_R28_2026-12-06.csv` e `ANALISI_R28_2026-12-06.csv`. Criteri e previsioni scritti prima: `UBS_R28_CRITERI_2026-12-06.md`.

| job | FridayEnd BCM | W | PF | op | netto | DD su 80k | peggior giorno | weekend |
|---|---|---|---|---|---|---|---|---|
| (R27 riferimento) | 20:30 | W1 / W2 | 1,83 / 2,10 | 124 / 131 | +18.871 / +23.410 | 8,15% / 4,74% | -1,41% | 0 |
| F19 | 19:30 (= FTMO 21:30 estate USA) | 2013-19 | 1,84 | 122 | +18.957 | 8,15% | -1,41% | 1 (24/12/2015) |
| F19 | 19:30 | 2020-26 | 2,16 | 129 | +23.937 | 4,74% | -1,08% | 1 (domenica sera 2021-09-26) |
| F21 | 21:30 (file `FTMO/` letto cosi com'e) | 2013-19 | 1,76 | 124 | +17.826 | 8,15% | -1,41% | 1 (24/12/2015) |
| F21 | 21:30 | 2020-26 | 2,16 | 131 | +24.448 | 3,56% | -1,37% | 1 (domenica sera 2021-09-26) |

## Cancelli (tutti passati)
1. PF >= 1,20 in ogni finestra e operazioni >= 90% di MEDIO_H (117 / 120): **SI** (PF 1,76-2,16; 122-131 op).
2. Posizioni nel weekend: **0 fuori dai due casi gia noti di R27** (vigilia di Natale 2015 = giorno di festa che il guardiano copre; ingresso della domenica sera 2021 = apertura del mercato, non attraversa nulla): **SI**.
3. DD su 80.000 fra 0,5x e 1,6x dell'obiettivo 6%: 1,36x / 0,79x / 0,59x: **SI**.
4. Qualita >= 90%: **SI** (99-100%).

## Previsioni (4 su 5 giuste)
P1 tutti i cancelli: GIUSTA. P2 PF entro +-0,15 da R27: GIUSTA (W1 1,84 / 1,76 in 1,68-1,98; W2 2,16 in 1,95-2,25). P3 operazioni entro +-4: GIUSTA (122-131). **P4 netto entro +-5%: SBAGLIATA di poco** (F21 W1 -5,5%: 17.826 contro 18.871; gli altri +0,4% / +2,2% / +4,4%). P5 0 weekend fuori dalle feste: GIUSTA in F19 e in F21 (la previsione piu prudente per F21 non si e verificata: nessuna differenza fra 19:30, 20:30 e 21:30).

## Lettura
- **La chiusura del venerdi dell'EA e robusta all'orario**: PF e operazioni cambiano di poco fra 19:30, 20:30 e 21:30 BCM e non compaiono posizioni nel weekend; YenZoe chiude praticamente tutto prima di sera. Il file `FTMO/` (21:30) e quindi usabile con qualunque offset FTMO-BCM (1 h o 2 h) senza rischio di residui di venerdi su questi dati.
- I 4 residui storici che rimangono sono festivi/aperture (24/12/2015) e vanno al guardiano dei festivi (v1.01, 24/12 e 31/12 coperti nell'ambito TUTTI).
- Differenze di PF fra le tre ore (W2 2,10 / 2,16 / 2,16) sono rumore a 129-131 operazioni: non si sceglie un'ora sul PF.

## Limiti (invariati)
Orari equivalenti sul feed BCM, NON il feed FTMO (Free Trial scaduto): non prova licenza UBS sul terminale FTMO, simbolo/tick size USDJPY FTMO, orologio FTMO reale. 1 minuto (sul D1 il tick/1 minuto e ~0,95, R7). Set community non fuori campione, PF in calo verso il presente. Nessun consiglio su taglie.
