# Easy Trend v1.01 nel tester: risultati (20/12/2026)

Zip `EASYTREND_20261220_201727` (20 corse EURUSD H1, BCM, deposito 80.000 EUR, rischio 1%). Compilazione: 0 errori, 0 avvisi. Criteri e previsioni: `EASYTREND_V101_CRITERI_2026-12-20.md`. Dati: `EASYTREND_V101_RISULTATI_DATI_2026-12-20.csv`, parser `backtest_pipeline/easytrend_parse.py`. Qualita storico 99-100% in tutte le corse (tick reali 2025-26: 100%).

## S0 (default v1.01)
| Periodo | Op | PF | Netto | DD equity | Win | Long PF | Short PF | Anni + |
|---|---|---|---|---|---|---|---|---|
| IS 2005-2014 | 147 | 1,09 | +4.920 | 10,91% | 53% | 1,02 (67) | 1,14 (80) | 6/10 |
| OOS 2015-2022 | 92 | 1,02 | +582 | 7,99% | 52% | 1,07 (53) | 0,95 (39) | 3/8 |
| HO 2023-26.11 | 40 | 1,74 | +9.039 | 5,18% | 65% | 1,89 | 1,60 | 3/4 |
| Tick 2025-26 | 28 | 2,28 | +9.257 | 3,37% | 71% | 2,25 | 2,39 | 2/2 |
| 1 minuto 2025-26 | 28 | 1,93 | +7.459 | 5,19% | 68% | 1,75 | 2,37 | 2/2 |
IS+OOS (18 anni): 239 op, PF 1,06, win 52,7%, 9/18 anni positivi. Tutti i periodi: 279 op, PF 1,14, +14.541 su 80.000 in 21 anni. Anno per anno: 2009 -3.371, 2013 -7.226, 2022 -2.368, 2012 +7.460, 2025 +5.643.

## Cancelli (soglie non abbassate)
- G0 (qualita >= 90%, n >= 100 in IS+OOS): PASSA.
- G1 (PF >= 1,20 in IS e OOS): **FALLISCE** (1,09 e 1,02).
- G2 (anni positivi >= 60%): IS 6/10 si, OOS 3/8 no (9/18 insieme).
- G3 (costi x2): ricalcolato solo con commissioni e swap raddoppiati (lo spread e nel prezzo, non misurabile dal report): IS 1,05, OOS 0,97 = **FALLISCE** in OOS.
- G4 (tick PF >= 1,15 con >= 15 op e rapporto tick/1 minuto >= 0,75): PASSA (2,28 con 28 op; 2,28/1,93 = 1,18), ma 28 operazioni in 23 mesi e un solo regime (2025-26).
- G5 (ingressi casuali): NON eseguito, G1 e fallito.
- G6 (win rate 70% del corso): **FALSIFICATO su 18 anni**: IS 53,1% [45-61], OOS 52,2% [42-62], IS+OOS 52,7%. Solo HO (65%, [50-78]) e tick (71%, [53-85]) lo contengono, con 40 e 28 operazioni. Con RR 1:1 il pareggio e circa 51-53%: vantaggio nullo.
- G7 (DD <= 8%): IS 10,91% **FALLISCE**, OOS 7,99% al limite.
- Il +198% in 2,5 anni del corso: NON riprodotto (HO +11% in 3,9 anni).

## Letture a corredo
- **Pochi segnali**: 155 segnali validati in IS (14 su 429 rotture del plot passano tutti i filtri a parte l'orario; 250 su 429 invalidate per orario 8-18 = 58%), 110 in OOS, 46 in HO. Circa 14 operazioni all'anno, contro le ~56 all'anno del corso (140 in 2,5 anni).
- **Stop larghi, tenuta lunga**: tenuta media 31 ore, massima 408; mediana 21 ore; 50 operazioni su 239 (IS+OOS) restano aperte >= 3 giorni. Primo trade: stop a 153 pip.
- **Weekend**: il 22% (IS) / 35% (OOS) / 30% (HO) delle operazioni attraversa un weekend: l'EA NON e Friday-safe senza `InpFridayClose`.
- **Long contro short**: IS short meglio (1,14 contro 1,02), OOS long meglio (1,07 contro 0,95), HO long meglio: nessuna asimmetria stabile.
- Costi: commissioni+swap pesano circa 13-22 EUR a operazione (spread escluso); PF al lordo di commissioni e swap 1,12 / 1,07 / 1,85.

## Correzione LIMIT/mercato (S1 = v1.00 contro S0)
La v1.00 mandava a LIMIT 33 ingressi su 147 in IS (30 riempiti, 3 mai riempiti) e 33 su 92 in OOS contro 3 e 6 della v1.01: tutti long (long LIMIT 47% contro short 1% in IS). Effetto sul risultato: PF 1,07 / 1,04 / 1,95 contro 1,09 / 1,02 / 1,74, operazioni 144 / 91 / 40 contro 147 / 92 / 40: **trascurabile in IS e OOS, +0,21 di PF in HO per la v1.00**. In HO anche la v1.01 manda a LIMIT 13 ingressi su 40 (spread piu largo nel 2023-26). La correzione e giusta ma non cambia il verdetto.

## Varianti (diagnosi)
| Preset | IS PF (op) | OOS PF (op) | HO PF (op) |
|---|---|---|---|
| S0 default | 1,09 (147) | 1,02 (92) | 1,74 (40) |
| S2 `PivotSource=0` (solo CCI) | 0,98 (434) | 0,88 (293) | 1,09 (159) |
| S3 divergenza scade a 60 barre | 0,96 (124) | 1,01 (71) | 1,86 (30) |
| S4 fascia 7-17 | 1,14 (157) | 0,87 (93) | 1,64 (38) |
| S5 chiusura venerdi | 1,01 (150) | 1,11 (104) | 1,53 (44) |
Nessuna variante migliora IS e OOS insieme. S2 (piu segnali) e la peggiore; S4 migliora IS e peggiora OOS (fuso/ora legale instabile). **S5**: la chiusura chiude 33 (IS), 38 (OOS), 13 (HO) operazioni, le operazioni aumentano (150/104/44) perche libera il posto, PF dentro +-0,10 in IS e OOS e -0,21 in HO; 2 sole eccezioni nel weekend: 31/10/2008 e 22-27/12/2020 (nessun tick utile prima della chiusura del mercato, la chiusura scatta alla prima barra della domenica).

## Previsioni (A3 + v1.01)
Misurate solo su EURUSD. Giuste: P1 (segnali < 100 in 21 anni 40%: ce ne sono 311), P2 (win rate 45-55% 65%), P3 (G1 passa 8%: no), P6 (long LIMIT >= 30% e short <= 10%: si nella v1.00), P9 prima parte (>= 3% weekend), P11 (DD <= 8%: no), P12 (+198% non riprodotto), P14 3a parte (weekend 0 salvo eccezioni), P15 (qualita >= 90%), P16 (IS+OOS < 150 op 45%: no, sono 239). Sbagliate: P5 (PF long < short sulla maggior parte: no), P8 (tick PF >= 1,15 con >= 15 op, 15%: si), P9 seconda parte (>= 10% weekend 20%: si, 22-35%), P13 (S1 e S0 differiscono >= 5% in operazioni 60%: no), P14 1a-2a parte (operazioni -3/-15% e PF +-0,10: operazioni +2/+13%, PF -0,21 in HO). Non misurabili: P4 (altri mercati), P7, P10. Totale: 9 giuste su 15 valutabili.

## Verdetto
**Easy Trend non e un candidato:** nessun cancello di PF passa su 18 anni (1,06), il 70% di vincenti non c'e (52,7%), il vantaggio e quasi tutto del 2012 e del 2025-26. Le varianti diagnostiche non aiutano. Altri mercati: non lanciati (soglia scritta: solo se l'EURUSD mostra qualcosa). Contatore prove Easy Trend: 6 configurazioni. Regola fissa "si puo migliorare?": triage con `ea_triage_routine` disponibile su richiesta; aspettativa mia bassa (PF 1,06 con 14 operazioni all'anno).
