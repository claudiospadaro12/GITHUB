# UBS R104 - AAPP07 (Apple, AAPL H1) nel tester: risultati (24/12/2026)

**Cosa e:** primo test di un'azione diversa da Tesla. Set di Wim `AAPP07` (breakout S/R H1, Exit_stop 20000, Exit_limit 250000) cosi come consegnato, su Apple importata da Dukascopy (M1 bid, 2017-2026, sessione 09:30-15:59 New York, prezzi riportati allo split 4:1), cloni con spread proporzionale 0,05% (`AAPLS5_T`) e 0,10% (`AAPLS10_T`), 3 blocchi 2017-19 / 2020-22 / 2023-26.12.22, 1 minuto, deposito 80.000. Criteri e previsioni scritti prima: `UBS_R104_CRITERI_2026-12-24.md`. Zip `ANNO_ORO_GRADINI_UBSR104_20261224_1944`, parser `backtest_pipeline/ubs_r104_parse.py` e `ubs_r104_analisi.py`.

## Esito alla lettera dei cancelli: passano tutti, ma il test NON e valido (errore mio sull'orologio)

| Cancello | Risultato |
|---|---|
| G0 >= 100 operazioni (0,05%) | 145 -> passa |
| G1 PF >= 1,20 in ogni blocco, >= 70% anni + | 3,40 / 7,78 / 9,59; 10 anni su 10 positivi -> passa |
| G2 (0,10%) PF >= 1,15 in ogni blocco | 3,07 / 7,53 / 5,96 -> passa |
| G3 senza i 3 migliori PF >= 1,10 | 5,55 (aggregato) -> passa |
| G4 informativo: operazioni 2018-26.11 entro +-30% di 142 | 129 -> si; PF entro +-30% di 2,28 | 7,59 -> **no (3,3x)** |

Netto aggregato +2.744 su 80.000 in 9 anni (+3,4%): lotto da 36 azioni medie, nozionale ~3.000 per operazione. Qualita storico 76% nel blocco 2017-19, 96% dopo. Operazioni 145 contro 142 dichiarate da Wim.

## Perche il risultato non e credibile

1. **Orologio sbagliato (stesso errore di R30/R75, non l'avevo convertito).** Le finestre del set (16:30-22:45, `Time_Source=2` = ora del broker) sono in ora server di un broker tipo IC/FTMO (NY+7): 16:30 = 09:30 NY, 22:45 = 15:45 NY. Sul nostro clone BCM (NY+6 in ora solare USA, NY+5 in ora legale) le stesse ore cadono 1-2 ore dopo l'apertura e **dopo la chiusura** del titolo: la chiusura forzata delle posizioni (`KillOpen`) e la cancellazione dei pendenti non agiscono mai nella sessione. Il set e pensato come intraday (apre alle 09:30 NY, chiude alle 15:45 NY); il test ha girato una variante non voluta con 51/145 operazioni che attraversano la notte e 17 il fine settimana.
2. **Il 72% del netto viene da un artefatto d'apertura.** 71 operazioni su 145 entrano al primo minuto della sessione (14:30 o 15:30 ora BCM), cioe pendenti piazzati la sera prima e riempiti sul gap; **62 di queste aprono e chiudono nello stesso minuto** (poi il kill fuori finestra le chiude alla prima occasione). Entrate all'apertura: PF 656 (spread 0,05%), 165 (0,10%), +1.965 su +2.744. Un fill sul gap con chiusura nello stesso secondo, a stop level e non al prezzo d'apertura, non e eseguibile (asta d'apertura, spread, slippage).
3. **Senza le entrate all'apertura (post hoc, informativo):** 74 operazioni, PF 2,59 (0,05%) e 2,25 (0,10%), ma blocco 2017-19 PF 1,29 / 1,16 e blocco 2023-26 PF 2,02 / 1,07; senza i 3 migliori PF 0,40 / 0,34 nel 2017-19 e 0,85 / 0,44 nel 2023-26; anni 2019 e 2021 sotto 1. Con 0,2% di slippage in piu per lato il PF scende a 0,90 / 0,81.
4. Lo spread (0,05% / 0,10%) e un'ipotesi, non misurato sul feed dei prop; il PF 7,6 contro il 2,28 dichiarato da Wim e la spia di un modello ottimistico (1 minuto OHLC, stop dello 0,3-0,6% del prezzo).

## Altre misure
Vincenti 66-68%, vincita media +33 contro perdita media -10/-12; long PF 5,05 / short 8,2; durata mediana 0 ore (vincenti nello stesso minuto); 2022 (ribasso) PF 7,18 ma solo 19 operazioni, 7 dei 10 anni con meno di 20 operazioni. Operazioni per anno 2017-19: 16 / 15 / 15; 2020-22: 24 / 11 / 19; 2023-26: 7 / 15 / 10 / 13.

## Previsioni (scritte prima)
P1 G0 passa 70%: giusta. P2 PF 2018-26 in 1,6-3,0 (50%): sbagliata (7,59). P3 PF 2022 >= 1 (45%): accaduto, sbagliata. P4 G1 passa (35%): accaduto, sbagliata. P5 G2 passa (30%): accaduto, sbagliata. P6 meta delle operazioni attraversa la notte (60%): no (51 su 145), sbagliata. P7 G3 fallisce (40%): no, giusta. P8 blocco 2017-19 il piu debole (45%): accaduto, sbagliata. **2 giuste su 8.**

## Conclusione
- **AAPP07 NON e un candidato e non va in alcuna lista:** passa i cancelli alla lettera ma il test e sbagliato per costruzione (orologio) e dominato da un fill sul gap non eseguibile. Nessuna promozione, nessuna categoria B.
- **Per giudicare davvero il set serve R105** con le finestre riportate all'orologio giusto: versione A (-1 h, ora solare USA: 15:30-21:45 BCM) e versione B (-2 h, ora legale USA: 14:30-20:45), analisi per stagione come R66/R75, cosi `KillOpen` chiude alle 15:45 NY e i pendenti non restano di notte; controllo che nessuna operazione attraversi la notte. Cancelli invariati, previsioni scritte prima. Non preparata (decide Claudio).
- Lezione di processo: ogni set di terzi con finestre orarie (`UseTradingTimeZones`) va controllato contro l'orologio del clone prima di lanciare la riga; `Time_Source=2` = ora del broker di chi l'ha costruito.
- Contatore prove AAPL: 6.
