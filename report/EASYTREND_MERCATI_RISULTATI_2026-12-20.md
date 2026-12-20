# Easy Trend v1.01 su 4 mercati nuovi + ipotesi L (ore server 9-10): risultati (20/12/2026)

Zip `ETMERC_20261220_203444` (12 corse, EA v1.01 S0 default, H1, 1 minuto, deposito 80.000 EUR, rischio 1%). Criteri e previsioni scritti prima: `EASYTREND_TRIAGE_E_MERCATI_CRITERI_2026-12-20.md`. Script: `backtest_pipeline/easytrend_mercati_analisi.py`; output `EASYTREND_MERCATI_RISULTATI_2026-12-20.txt`; trade `EASYTREND_MERCATI_TRADES_2026-12-20.csv`.

## Esito: IPOTESI L NON CONFERMATA, Easy Trend CHIUSO
- **C0:** GBPUSD e USDJPY qualita 99-100%; EURGBP e EURCAD "n/a" nel report (cross sintetici, 24k-62k barre, storico EURCAD dal 06/2007): alla lettera NON superano C0 (solo 2 mercati validi, C2 impossibile). Si riporta comunque tutto.
- **C1: 0 mercati su 4** (tutti i periodi). Le sole ore 9-10: GBPUSD PF 1,10 (64 op), USDJPY 0,91 (66), EURGBP 1,62 (61), EURCAD 1,02 (61). Aggregato 4 mercati: PF con tutte le ore 0,968 (1.013 op), senza 9-10 0,922 (761), solo 9-10 1,124 (252): togliere le ore 9-10 PEGGIORA (-0,046). Rango contro 2.000 coppie casuali: 2,1% (IS+OOS 18,7%). C2 fallisce.
- **Con EURUSD (5 mercati, 1.292 op):** PF 1,004; senza 9-10 0,996; solo 9-10 1,028. Il PF 0,70 delle ore 9-10 su EURUSD era rumore.

## Default (senza leva) per mercato
| Mercato | PF IS / OOS / HO | n IS+OOS | win | anni+ | x2 costi | G1 |
|---|---|---|---|---|---|---|
| GBPUSD | 1,02 / 1,64 / 0,86 | 231 | 56,3% | 9/18 | 1,12 | no |
| USDJPY | 0,96 / 0,83 / 0,83 | 264 | 48,9% | 7/18 | 0,83 | no |
| EURGBP | 0,83 / 1,16 / 1,20 | 159 | 51,6% | 8/18 | 0,94 | no |
| EURCAD | 0,88 / 0,87 / 0,60 | 176 | 48,3% | 5/16 | 0,77 | no |

Aggregato 4 mercati: IS 0,94 / OOS 1,05 / HO 0,87; IS+OOS PF 0,99 (830 op), win 51,3%. G6: il 70% del corso e falsificato in tutti e 4 (limite alto Wilson < 70%). Nessun mercato passa G1; l'unico PF alto (GBPUSD OOS 1,64, +20.405) non si ripete in IS ne in HO.

## Previsioni: 6/6 giuste
P1 leva confermata 10% (non confermata) / P2 PF 9-10 < 1,00 al 45% (era 1,124: giusta) / P3 un mercato passa G1 6% (nessuno) / P4 PF aggregato 0,95-1,12 (0,99) / P5 win 48-56% (51,3%) / P6 150-330 op per mercato (159-264).

## Limiti
Spread non isolabile dal report; indicatori ricostruiti (non verificata l'equivalenza con TradingView); EURGBP/EURCAD qualita n/a; 1 minuto, non tick; un solo set di parametri (default). Contatore prove Easy Trend 17 (invariato: le 4 prove e la leva erano gia contate).

## Conclusione
Easy Trend (EURUSD + 4 mercati, 1.292 operazioni, 21 anni) non ha vantaggio dimostrato: PF 1,00, win rate 51%, claim 70% e +198% falsificati/non riprodotti. Chiuso come EA; resta strumento didattico/discrezionale. Lista Market Watch non necessaria. Nessun v1.02.
