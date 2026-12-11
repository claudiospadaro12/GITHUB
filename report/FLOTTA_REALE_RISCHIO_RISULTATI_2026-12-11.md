# Flotta reale FTMO 80k: rischio piu alto e ritirata, risultati (11/12/2026)

Criteri e previsioni scritti prima: `FLOTTA_REALE_RISCHIO_CRITERI_2026-12-11.md`; script `backtest_runner/simulatore/challenge_flotta_reale.py`; dati `FLOTTA_REALE_RISCHIO_DATI_2026-12-11.csv`. Partenza 77.452, Guardian 4,7% (chiusura esatta) / 9,5% totale, StefyGold PROP a 0,23 lotti.

| Flotta | K | Ritirata | Passate | Fallite (stop 10%) | Mediana gg | p75 gg | Giorno peggiore % | Chiusure Guardian |
|---|---|---|---|---|---|---|---|---|
| A con NasLory | 1.0 | nessuna | 39/39 | 0 | 71.0 | 124.5 | 3.2 | 0 |
| A con NasLory | 1.0 | R76 | 39/39 | 0 | 71.0 | 129.0 | 3.2 | 0 |
| A con NasLory | 1.0 | R75 | 39/39 | 0 | 71.0 | 124.5 | 3.2 | 0 |
| A con NasLory | 1.15 | nessuna | 39/39 | 0 | 64.0 | 112.5 | 3.7 | 0 |
| A con NasLory | 1.15 | R76 | 39/39 | 0 | 64.0 | 121.5 | 3.7 | 0 |
| A con NasLory | 1.15 | R75 | 39/39 | 0 | 64.0 | 112.5 | 3.7 | 0 |
| A con NasLory | 1.25 | nessuna | 39/39 | 0 | 64.0 | 112.5 | 4.0 | 0 |
| A con NasLory | 1.25 | R76 | 39/39 | 0 | 64.0 | 112.5 | 4.0 | 0 |
| A con NasLory | 1.25 | R75 | 39/39 | 0 | 64.0 | 112.5 | 4.0 | 0 |
| A con NasLory | 1.5 | nessuna | 38/39 | 1 | 53.0 | 101.8 | 4.8 | 5 |
| A con NasLory | 1.5 | R76 | 39/39 | 0 | 53.0 | 108.5 | 4.8 | 5 |
| A con NasLory | 1.5 | R75 | 39/39 | 0 | 53.0 | 108.5 | 4.8 | 5 |
| B senza NasLory | 1.0 | nessuna | 91/92 | 1 | 158.0 | 229.5 | 4.0 | 0 |
| B senza NasLory | 1.0 | R76 | 92/92 | 0 | 160.5 | 242.0 | 4.0 | 0 |
| B senza NasLory | 1.0 | R75 | 92/92 | 0 | 160.0 | 242.0 | 4.0 | 0 |
| B senza NasLory | 1.15 | nessuna | 89/92 | 3 | 137.0 | 191.0 | 4.6 | 0 |
| B senza NasLory | 1.15 | R76 | 92/92 | 0 | 140.5 | 200.0 | 4.6 | 0 |
| B senza NasLory | 1.15 | R75 | 92/92 | 0 | 139.5 | 200.0 | 4.6 | 0 |
| B senza NasLory | 1.25 | nessuna | 82/92 | 10 | 127.0 | 172.2 | 5.0 | 10 |
| B senza NasLory | 1.25 | R76 | 89/92 | 3 | 133.0 | 188.0 | 5.0 | 11 |
| B senza NasLory | 1.25 | R75 | 88/92 | 4 | 130.5 | 186.5 | 5.0 | 10 |
| B senza NasLory | 1.5 | nessuna | 77/92 | 15 | 112.0 | 139.0 | 6.0 | 32 |
| B senza NasLory | 1.5 | R76 | 85/92 | 7 | 121.0 | 174.0 | 6.0 | 40 |
| B senza NasLory | 1.5 | R75 | 83/92 | 9 | 116.0 | 156.5 | 6.0 | 37 |

## Previsioni
P1 giusta (A, K=1: 39/39, 0 fallite); P2 SBAGLIATA (71 -> 64 giorni = -9,9% contro >= 10%); P3 giusta (B, K=1,5: 15/92 = 16% fallite); P4 giusta (R76 le porta da 15 a 7, -53%); P5 giusta (R76 a K=1 allunga solo +1,6%, non >= 10%); P6 non valutabile alla lettera (chiusure del Guardian 32-40 su 92 partenze con K=1,5, ma non contate per partenza distinta); P7 giusta (71 contro 158 giorni, ma finestre diverse). **4 su 6 valutabili.**

## Letture e limiti
- Giorno peggiore (somma dei minimi intragiornalieri, prima del Guardian): B 4,0% (K=1) / 4,6% / 5,0% / 6,0%: da K=1,25 in su dipende dal Guardian che chiude in tempo (oltre il 5% FTMO senza di lui).
- Con ritirata R76 a K=1,15: 92/92 passate, mediana 140,5 giorni contro 160,5 (K=1 con R76) e 158 (K=1 senza); nessuna chiusura del Guardian.
- La ritirata e istantanea nel simulatore (inizio giorno): nella pratica va fatta a mano su 9 EA a conto piatto (senza posizioni ne pendenti).
- Flotta A = 39 partenze non indipendenti (oro e Nasdaq in rialzo); flotta B senza NasLory. Una finestra per flotta, nessun consiglio su taglie.
