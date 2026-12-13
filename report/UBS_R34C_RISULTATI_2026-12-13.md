# UBS R34C: 17 set del pacchetto TMGM gia misurati, col preset del pacchetto (13/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR34C_20261213_0932`, parser `backtest_pipeline/ubs_r34c_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R34C_2026-12-13.csv`. Criteri: `UBS_R34_CRITERI_2026-12-07.md` (P8).

## Passate
30 previste, **23 valide, 7 senza misura**: J07 e J08 (Till H2 e H3: timeframe H2/H3 non provati dalla riga, nessuna passata), J12 (BTCUSD: simbolo assente su BCM, nessuna passata), J01C (G50455 1 minuto 2020-26: KO in 13 s, report non generato; cause non lette, da rifare se serve). Quindi 14 set misurati su 17.

## Risultati (T = tick reali 2025-01..2026-11-13, C = 1 minuto 2020-01..2026-10-16, W = 1 minuto 2024-26; deposito 100.000, 0,1 lotti per l'oro)
| set | T PF / op | C (o W) PF / op | note |
|---|---|---|---|
| G50455 | 1,72 / 248 | KO | R3 tick 1,72 / 227 |
| G50561 | 1,79 / 185 | 1,94 / 834 | R3 tick 1,93 / 163 |
| G80388 | 3,01 / 215 | 2,19 / 889 | R3/R19 tick 3,33 / 195 |
| G80482 | 2,70 / 205 | 2,12 / 793 | R3/R19 tick 2,90 / 187 |
| Zairex_longterm_O | 4,60 / 203 | 3,39 / 890 | **non coincide con `MT5_longterm_O` dell'inventario** (R1b tick 1,99 / 202; R20 anni 2020-22+25 PF 1,97 / 555 op): stesse operazioni, PF doppio |
| Till h1e04 | 2,92 / 179 | 2,43 / 708 | R1b tick 2,78 / 175: coincide |
| Gold_Scalp_C | 1,73 / 524 | 3,33 / 931 | NUOVO per noi; 2025 a tick -223, 2026 +2.983; a 1 minuto 2026 = 8.309 su 12.300 (68% del netto) |
| EURUSD_a (D1) | 1,68 / 52 | 1,30 / 187 | NUOVO; 2021 -538, 2022 -202; DD 1,4% |
| hangsan_1 (USDJPY D1) | 1,54 / 127 | 1,54 / 217 | R22 W2 1,56 / 222: coincide |
| Dow g (U30USD_T) | 1,92 / 115 | W 2,13 / 129 | R13 tick 1,92 / 115: identico |
| US30_1H_Scalp_B | 1,56 / 118 | W 1,64 / 134 | NUOVO per noi; DD 0,06% a 0,1 lotti; netto +153 (tick) |
| US500_VolUS500_a | 1,29 / 68 | W 1,23 / 78 | R30 1 minuto 1,33 / 82, tick 1,24 / 71: coincide, ma < 100 op |

## Verdetti
- **P8 (>= 14 dei 17 set coincidono con le misure gia fatte: 70%): SBAGLIATA.** Dei 9 set confrontabili coincidono 5 (G50455, h1e04, hangsan_1, Dow g, VolUS500_a); non coincidono 4: G50561 (operazioni +13,5%), G80388 (PF -0,32), G80482 (PF -0,20), longterm_O (PF 3,39/4,60 contro 1,97/1,99). Gli altri 3 misurati (Gold_Scalp_C, EURUSD_a, Scalp_B) sono nuovi: nessun riferimento.
- **I G* (R3/R19) danno ~10% di operazioni in piu e PF piu basso di 0,2-0,3 rispetto alle misure di novembre/dicembre**: la finestra tick qui finisce il 13/11 (R3: 01/11) ma 12 giorni non spiegano +10%; il set del pacchetto TMGM potrebbe non essere identico a quello dell'inventario (diff dei parametri NON fatto). Vale per tutti: i risultati del pacchetto non sono intercambiabili con quelli dei file Telegram; per un set che entra in flotta si misura il FILE che si usa.
- Nessun candidato nuovo per la flotta: i set oro sono la famiglia oro H1 gia nota (corr. col resto della flotta oro); Gold_Scalp_C e fragile (2025 negativo a tick, 68% del netto a 1 minuto in un solo anno 2026) e Wim stesso lo sconsiglia in autoloader; EURUSD_a e EURUSD D1 debole (52 operazioni a tick); Scalp_B (Dow H1) e un Dow in piu: si aggiungerebbe a DowCla, da valutare solo se Claudio vuole un secondo Dow (correlazione non misurata).
- Limiti: T contaminato dalla scelta di malek per i set del pacchetto; 1 minuto gonfia i set H1 veloci; weekend/chiusura venerdi non esaminati (nessun set ha la chiusura del venerdi).

Previsioni: P8 sbagliata. Nessuna soglia cambiata.
