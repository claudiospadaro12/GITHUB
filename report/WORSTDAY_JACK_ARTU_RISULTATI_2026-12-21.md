# Giorno peggiore insieme di JackTsla e ArtùTsla (21/12/2026)

Criteri e previsioni scritti prima: `WORSTDAY_JACK_ARTU_CRITERI_2026-12-21.md`. Script `backtest_runner/simulatore/worstday_jack_artu.py`, uscita completa in `WORSTDAY_JACK_ARTU_RISULTATI_2026-12-21.txt`. Dati: operazioni vere dei report R68 (MEDIO e ALTO, 2021-01..2026-12, 1 minuto, 80.000, versione S/I per stagione); Jack 250 operazioni, Artu 456. **Profitti chiusi, non flottante** (il tester non salva l'equity intragiornaliera e i prezzi M1 di TSLA non sono nel container).

| % di 80.000 | MEDIO | ALTO |
|---|---|---|
| Peggior giorno chiuso JackTsla | -1,59% (18/09/2024) | -2,65% |
| Peggior giorno chiuso ArtùTsla | -1,30% (18/12/2024) | -2,18% |
| **Peggior giorno insieme (storico)** | **-1,84%** (15/07/2026: Jack -1,34, Artu -0,50) | **-3,07%** |
| **Coincidenza forzata** (i due giorni peggiori nello stesso giorno) | **-2,89%** | **-4,82%** |
| Perdita singola massima per operazione (Jack + Artu) | -2,08% | -3,48% |
| Giorni con perdita chiusa > 1% (Jack / Artu / insieme) | 10 / 2 / 13 | 32 / 5 / 37 |

- **Sovrapposizione:** su 575 giorni con almeno una posizione aperta, solo 92 (16%) le hanno entrambe; 78 coppie di operazioni sovrapposte, 13 con entrambe in perdita; la peggior coppia sovrapposta perde -1,14% (MEDIO) / -1,90% (ALTO). Nei 92 giorni con chiusure di entrambi, 22 con entrambi in perdita.
- Aggiungere Artu a Jack alza il peggior giorno chiuso da -1,59% a -1,84% (MEDIO): +0,25 punti, perche i due non perdono quasi mai nello stesso giorno (correlazione mensile 0,17).

## Cancelli (invariati)
G1 giorno peggiore insieme MEDIO <= 3,5%: passato (1,84%). G2 coincidenza forzata MEDIO <= 4,7% (guardiano): passato (2,89%). ALTO forzata 4,82% supera il 4,7% (non e il caso MEDIO).

## Previsioni (4 giuste su 5)
P1 giusta (1,84% <= 3,0%, 70%), P2 giusta (1,84% < 2,89%, 75%), **P3 sbagliata** (sovrapposizione 16% contro >= 30% previsto al 55%), P4 giusta (2,89% <= 4,7%, 75%), P5 giusta (ALTO forzato 4,82% > 4,7%, 50% avvenuto).

## Limiti
Realizzato, non flottante: il minimo intraday prima della chiusura resta ignoto (stop reali sul broker, gap notturni/di apertura non simulati: i set chiudono alle 22:50 server ma il gap di apertura 16:35 puo muovere lo stop). Stessa azione: il rischio notizie sul titolo (utili, annunci) colpisce entrambi insieme e non e nei dati a 1 minuto. 1 minuto, rialzo dominante 2021-26, set di terzi in campione. **Non misurato insieme al resto della flotta** (la riga 4 aveva gia un giorno peggiore storico fino a ~4%): il margine fra la somma e il guardiano 4,7% si misura solo con le serie complete. Nessun consiglio su taglie.
