# UBS R85 - RISULTATO: Luna AI Pro e Stability Pro con lotto ridotto e chiusura del venerdi (21/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR85_20261221_1248` (il primo invio era troncato a 5 MB; il secondo, 16 MB, completo: 94/94 passate valide, qualita 100% tick reali). Parser `backtest_pipeline/ubs_r85_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R85_2026-12-21.csv`. Criteri e previsioni scritti prima: `UBS_R85_CRITERI_2026-12-21.md`. EA di Wim (scatola nera), emulazioni dichiarate: lotto ridotto = deposito 32.000/20.000; chiusura del venerdi = 46 segmenti settimanali (chiusura forzata a fine segmento, EA senza memoria fra settimane, deposito fisso).

## Stability Pro low (griglia AUDCAD/AUDNZD/NZDCAD, EURUSD M5)
| Passata | Op | PF | Netto | DD equity | DD / 80.000 |
|---|---|---|---|---|---|
| SX32 (lotto ~0,4x, continua 2025-26) | 871 | 1,59 | +9.095 | 6.481 | **8,10%** |
| SX20 (lotto ~0,25x) | 871 | 1,59 | +5.597 | 3.972 | 4,96% |
| Settimanale (46 segmenti, deposito 32.000) | 439 | **1,02** | **+181** | combinato prudente 2.460 | 3,07% |
- **G1 (lotto): PF 1,59 e 871 op ok, rapporto DD SX32/SLT (R84) 0,40 ok (proporzionalita confermata), ma DD 8,10% di 80.000 contro il tetto 8%: NON PASSA per 0,10 punti** (soglia non cambiata). SX20 sotto il 5%.
- **G3 (chiusura venerdi): NON PASSA.** Netto 181 contro il controllo SX32 del 2026 (+4.613 per data dei deal, commissioni incluse): 3,9%, soglia 70%; PF 1,02 sotto 1,15; 16 settimane su 46 negative (29 positive); peggior settimana -649 (-0,81%), peggior giorno -683: il rischio e basso ma il vantaggio sparisce. Una griglia chiusa ogni venerdi non recupera: il guadagno viene dal tenere le posizioni.

## Luna AI Pro (set 4%DD, GMT_Offset 1, deposito 80.000, settimanale)
- 46 segmenti, 395 operazioni, **PF 2,20, netto +8.336** (solo 2026), 7 settimane negative, peggior settimana -965 (-1,21%), peggior giorno -1.096 (-1,4%), DD combinato prudente 2.506 (3,13%). 0 posizioni nel weekend per costruzione.
- **G2 PASSA** (controllo LT1 dal report R84 rimandato da Claudio, deal del 2026 commissioni incluse: +9.321, 396 op, PF 2,67; 2025: +4.084): settimanale +8.336 = **89%** del controllo (soglia 70%), PF 2,20 contro 2,67, 395 operazioni contro 396. Differenza 10,6% (P8: < 15%, avvenuta).
- Letture: con la chiusura del venerdi Luna resta redditizia nel 2026 (emulazione), ma R84 aveva gia mostrato dipendenza forte dall'orario (offset 0 e 2 in perdita) e tick/1 minuto 0,57: non cambia il verdetto di R84 (non promossa). Nessuna chiusura del venerdi reale: i set non hanno l'input; servirebbe un EA di guardia.

## Previsioni (8 su 8 valutabili: 7 giuste)
P1 giusta (DD 8,10%, previsto 6-10%), P2 giusta (0,40), P3 giusta (netto 3,9% < 70%, previsto 40%: non avvenuto), P4 sbagliata (PF 1,02, previsto >= 1,15 al 55%), P5 giusta (Luna 89% del controllo, previsto >= 70% al 65%), P6 giusta (Luna PF 2,20), P7 giusta (peggior settimana -0,81%, previsto <= -3% al 30%: non avvenuto), P8 giusta (differenza 10,6% < 15%, previsto 50%, avvenuto). Contatore prove campagna +94.

## Limiti
Emulazioni, non dal vivo; chiusura all'ultimo prezzo del venerdi (~23:00 server) e non alle 20:30; nessuna memoria fra settimane (Luna perde la riduzione performance-based); un solo anno (2026), oro e forex con trend particolari; Stability resta una griglia (Upcomers vieta grid, altri prop da chiedere); PF per settimana sommando lordi dei segmenti. Nessuna promozione; decide Claudio.
