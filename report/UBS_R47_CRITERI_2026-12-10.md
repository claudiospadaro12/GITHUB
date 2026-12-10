# UBS R47 - 5 set del pacchetto di Ba Sa (2o posto novembre), criteri e previsioni scritti PRIMA (10/12/2026)

**Cosa misura:** se JP225 H1 C01/C11/C15, DE40 M15 Range C03x ed EURUSD D1 C16 (set di terzi, mai misurati da noi, consegnati cosi come sono) reggono i NOSTRI cancelli sui dati BCM. BTC escluso (swap FTMO ~30%/anno). USTEC basa-7701 e oro basa-10012 sono gia nostri.

**Passate (17, deposito 80000, lotto fisso: JP225 1, DE40 1, EURUSD 0,1; il PF non dipende dal lotto):**
- JP225 (C01, C11, C15) su `225JPY` nativo: A = 1 minuto 01/01/2024-13/11/2026 (storico BCM nativo dal 26/09/2024), T = tick reali 2025-01..2026-11, X = `225JPY_EXT` 2019-2020 a 1 minuto (spread 0, orologio non diagnosticato: solo confronto RELATIVO).
- DE40 C03x su clone `D30EUR_T`: W = set originale, S = RNG_CheckHour 8->7 e RNG_CloseHour 19->18 (stessa incertezza di orologio di R30, BCM GMT+1 fisso); ognuna a 1 minuto 2024-26 (A) e tick 2025-26 (T).
- EURUSD C16 D1 su EURUSD nativo: E1 2004-2011, E2 2012-2019, E3 2020-2026.11 (1 minuto), ET tick 2025-26.

**Limiti dichiarati:** JP225: il nome della passata di Ba Sa dice IS 2021-25, quindi A e T sono quasi tutti IN CAMPIONE (solo 2026 e fuori); fuori campione solo X (2019-2020, relativo). DE40/EURUSD: periodi di ottimizzazione non noti (EURUSD C16 testato da lui su 2004-2026). Set scelti da un mese di gara. Unita di RNG_TimeZone non nota. JP225 senza clone con tick size controllato: possibili 'Invalid stops'. Weekend: JP225 FridayEnd 23:59 KillOpen false, DE40 22:30 KillOpen true: si misura, non si cambia.

## Cancelli (soglie invariate rispetto a R30/R34; per ogni set)
- G1 JP225/DE40: PF 1 minuto (A) >= 1,20 con >= 100 operazioni; PF tick (T) >= 1,15 con >= 50 operazioni; rapporto T/A >= 0,75.
- G2 JP225: X (2019-20) PF >= 1,10 con >= 30 operazioni (relativo, spread 0: non vale come cancello assoluto, solo come bandiera).
- G3 EURUSD C16: PF >= 1,15 con >= 30 operazioni in OGNUNA di E1, E2, E3; tick ET PF >= 1,15 con >= 15 operazioni; anni positivi >= 70%.
- G4 DE40: si tiene la versione W o S con piu operazioni a parita di PF? NO (sarebbe scegliere sul risultato): si giudica la versione per stagione come in R30 (W in ora solare europea, S in ora legale europea) UNITE; se W e S danno lo stesso segno la scelta non conta. Se i PF di W e S differiscono di > 0,30, l'orologio e rilevante e si dichiara.
- G5 weekend: operazioni con posizione aperta a cavallo del sabato, per set (solo misura, nessun cancello).
- Set promosso come candidato: G1 (o G3) tutti passati; JP225 solo con G2 non negativo (PF X >= 1,0). Nessun nome/magic prima della decisione di Claudio.

## Previsioni (probabilita)
P1 almeno 1 dei 5 passa tutti i cancelli: 30%. P2 i tre JP225 insieme: uno solo al massimo passa (sono varianti dello stesso motore): 60%. P3 JP225 X (2019-20) PF < 1,10 per >= 2 set su 3: 55%. P4 DE40 W e S differiscono di > 0,30 di PF: 45%. P5 EURUSD C16 passa E1+E2+E3: 40%. P6 almeno una passata KO per simbolo/Invalid stops: 50%. P7 rapporto tick/1 minuto mediano su JP225 < 0,9: 60%. P8 almeno un JP225 ha operazioni a cavallo del weekend (FridayEnd 23:59): 80%.

Stima 3-6 ore, un tester alla volta, principale BCM chiuso. Riga: `report/RIGA_UBS_R47.txt`; set: `report/UBS_R47_SET.zip` (5 .set di Ba Sa, da mettere sul Desktop).
