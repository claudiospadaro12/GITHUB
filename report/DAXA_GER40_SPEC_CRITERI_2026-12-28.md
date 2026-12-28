# DaxA su FTMO: cancelli sulle specifiche di GER40.cash (scritti PRIMA di leggerle, 28/12/2026)

Contesto: Claudio ha deciso di andare avanti col DAX (DAX_a di Wim, set nostri `DaxA`, categoria B per decisione sua). R122 (28/12): set e rischio a posto nel tester BCM ma 2026 gennaio-novembre PF 0,62 su 78 operazioni (segnale G6). Questo file riguarda solo la domanda "si puo caricare su FTMO senza ripetere l'errore dei contratti (DowCla, JP225)". Il giudizio sul PF 2026 non cambia: la B resta una decisione di Claudio, nessuna soglia modificata.

Riga di sola lettura: `report/RIGA_CONTROLLA_SPEC_GER40.txt` (ps1 `backtest_pipeline/righe/CONTROLLA_SPEC_GER40.ps1`; usa `ABTG_SpecSimbolo`, due passi, simbolo `GER40.cash`, fare lo script DURANTE la sessione del DAX).

## Cancelli
- **S1 contratto:** valore di 1 punto-indice per 1 lotto fra 0,8 e 1,2 EUR (come D30EUR_T del tester). Se fuori: i StartLots dei set vanno riscalati e riprovati, non caricati cosi.
- **S2 sessione:** il simbolo apre al piu tardi alle 09:00 server FTMO (= 08:00 italiane) dal lunedi al venerdi: le finestre originali del set sono 09:00-10:30 server. Se apre piu tardi il set perde l'inizio e R121-R122 non valgono.
- **S3 lotti:** volume minimo <= 1,6 e passo <= 0,1; volume massimo >= 6,6 (lotto reale dell'ALTO circa 1,25 x 5,3).
- **S4 spread:** letto in sessione e confrontato con lo spread fisso del clone `D30EUR_T`; oltre 1 punto in piu del tester il PF di R121 con 1 punto extra (1,22 su 8 anni) e il limite.
- Se S1-S3 passano, resta da fare: nome definitivo, magic 998011-13 in FestiviGuard (non nei default), prova a tick e Friday-safe (KillOpen distrugge l'edge: R122 G3b), demo forward.

## Previsioni
- P1 contratto circa 1 EUR/punto: 70%.
- P2 la sessione apre alle 09:00 server o prima: 40% (i CFD "cash" seguono spesso gli orari di borsa).
- P3 volume massimo >= 6,6: 85%.
- P4 volume minimo <= 1,6: 95%.
- P5 spread in sessione <= tester + 1 punto: 55%.

## Esito
Da compilare quando arriva `FTMO_SPEC_GER40.cash_<data>.txt`.
