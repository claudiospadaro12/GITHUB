# Pilota 1: risultati (01/12/2026) - `EAF_GoldenZoeF` (generato) contro `GoldenZoe_H4` v1.14 (a mano)

Zip `EAF_RUN_pilota1_20261201_0022.zip`, 6 passate XAUUSD H4, modello 1 minuto, deposito 80.000, BCM principale (criteri: `PILOTI_CRITERI_2026-12-01.md`).

## 1. Parita: PASSATA (previsione 75%: confermata, meglio del previsto)
| Periodo | Operazioni (a mano / Factory) | Ingressi in comune | PF tester | Netto tester |
|---|---|---|---|---|
| IS 2004-14 | 266 / 264 | 98,5% (3 solo a mano, 1 solo Factory) | 0,53 / 0,52 | -17.275 / -17.292 |
| OOS 2015-22 | 177 / 177 | 100% | 0,88 / 0,88 | -2.986 / -2.987 |
| HO 2023-26 | 101 / 101 | 100% | 1,65 / 1,65 | +6.732,58 / +6.732,58 (identico al centesimo) |
**La Factory riproduce l'EA scritto a mano** (soglia: operazioni e PF +-5%, ingressi comuni >= 90%). Le 4 operazioni diverse nell'IS sono la differenza nota di dimensionamento (saldo contro equity) e di arrotondamento del lotto.

## 2. Il verdetto del tester BCM NON e quello di ea_triage: l'ambiente conta
Nel tester BCM IS e OOS escono in perdita (PF 0,53 / 0,88) perche lo **swap del tester e la specifica di OGGI applicata a prezzi vecchi**: -98,78 USD per lotto per notte in punti fissi, quando l'oro valeva 400-1.500 USD, e nell'IS pesa -20.178 contro un lordo di +3.169 (OOS -9.531 su +6.700; HO -2.595 su +9.367).
Con lo swap sostituito da un modello 5,5% annuo del nozionale (FTMO) e senza altro cambiamento: **IS PF 1,06 / 1,04, OOS 1,23 / 1,23, HO 1,88 / 1,88** (a mano / Factory, `validator.ripesa`). Python su dati FTMO (V2 con chiusura del venerdi): IS 1,27, OOS 1,20, HO 2,17.
**Scoperta:** l'IS 2004-14 sul feed BCM e piu debole (PF 1,04-1,06) che sui dati FTMO in Python (1,27). Sensibilita alla griglia H4 in Python (V0, 4 scostamenti di 1 ora, costi FTMO): IS PF 1,19-1,35, OOS 1,36-1,59, HO 1,93-2,31: la griglia pesa (IS fino a 0,16) ma non spiega da sola 1,05; il resto sono dati/spread BCM nel 2004-14. L'OOS e l'HO (periodi recenti) concordano con Python.
**Conseguenza per il tribunale:** (1) il verdetto va dato con **costi corretti** (swap in % del nozionale, costo proporzionale) e sul feed della prop; (2) il test in MT5 serve a confermare l'implementazione (parita), il giudizio sul vantaggio resta al motore Python su dati puliti; (3) GoldenZoe sul solo IS BCM non supererebbe il cancello PF IS >= 1,25: e un avviso sulla fragilita del suo vantaggio storico, non sul codice della Factory.

## 3. Cosa resta aperto
Tribunale completo (plateau, controllo ingressi casuali) non ancora applicato; pilota 2 (IBS su NASUSD_EXT) da lanciare (`jobs/pilota2.csv`).
