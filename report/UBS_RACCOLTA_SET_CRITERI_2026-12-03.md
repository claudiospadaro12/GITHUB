# RACCOLTA DEI MIGLIORI SET DEGLI ALTRI (Wim, forum, community) E TRASFORMAZIONE IN SET NOSTRI
Data 03/12/2026. Richiesta di Claudio: cercare altri EA, la correlazione non conta, serve un PF valido secondo i NOSTRI requisiti; copiare i set migliori e farli nostri.
Regole invariate: soglie NON abbassate, contatore prove, criteri e previsioni scritti PRIMA dei numeri, hold-out aperto una volta.

## Cosa significa "farli nostri" (onesto)
Un set copiato resta di terzi (R4: la nostra ottimizzazione non lo migliora). "Nostro" = variante congiunta +-20% su parametri attivi (come R13/R16/R19), validata, con magic e commento propri, hard SL > 0 e chiusura del venerdi se serve a FTMO Standard. Nessun vantaggio in piu, solo unicita del set (limite: Wim dice che il ban resta 'lotteria').

## Mappa del materiale (741 set distinti, master_inventory.csv)
Oro 207 (67 con Excel, 40 con PF>=1,5 e >=100 op), simbolo non letto 148, Bitcoin 71 (escluso su FTMO: swap -30%), Tesla 58, US30 38 (a/b/c/g gia fatti), USDJPY 35, USTEC 32, EURUSD 31, XAGUSD 28, US500 23, DE40 5, altri forex 15.

## Fasi, in ordine di rendimento atteso
- **R20 (ORO H1/H4, 32 set gia 'confermati' a tick 2025-26 in R1b, elenco `UBS_NOTTE/CANDIDATI_R20_ORO_H1H4.csv`):** hold-out lungo a 1 minuto 2004-2019 (come R3). Il 2025-26 e una finestra di rialzo, quindi NON basta. Misura: PF, operazioni, anni positivi su 16.
- **R20 selezione (regola scritta ora):** punteggio = min(PF tick 2025-26, PF 2004-19). Cancello: PF 2004-19 >= 1,20 con >= 150 operazioni e >= 10 anni su 16 positivi. Al massimo 2 set per famiglia (nome/autore, es. MT5_longterm_*, strategyN): le copie dello stesso autore sono la stessa strategia (regola FTMO strategia unica). Si tengono i primi 6.
- **R21:** per i 6 scelti, controllo + 6 varianti congiunte +-20% (seed fisso), 1 minuto 2004-19 e tick 2025-26 (criterio R19: >= 4/6 varianti utilizzabili = famiglia promossa).
- **R22 (altri mercati, in parallelo quando il PC e libero):** set veloci forex H1/H4 e argento a tick (R1c), indici US500/USTEC/DE40 a tick 2025-26 (storico nativo BCM solo 2024-26), Tesla dopo il controllo del simbolo (`RIGA_CHECK_TSLA`), 148 set a simbolo non letto: prima si legge il nome del file.

## Previsioni (scritte prima)
- P1: >= 60% dei 32 set passano il cancello 2004-19 (R3 10/10, R2 13/13: effetto oro in tendenza lunga) — confidenza 65%.
- P2: PF mediano 2004-19 < PF mediano tick 2025-26 (il rialzo recente gonfia) — 70%.
- P3: i set 'longterm' dello stesso autore si somigliano (> 50% di operazioni in comune) e contano come una famiglia — 75%.
- P4: dopo il taglio per famiglia restano <= 6 set distinti — 80%.

## Limiti
Replica, non fuori campione vero (Wim/community possono aver costruito su storia lunga); modello 1 minuto gonfia i set veloci 1,2-3x (calibrazione 26/11): i PF a 1 minuto vanno letti con quel fattore; una sola classe di mercato (oro); i weekend (FTMO Standard) e l'hard SL vanno controllati set per set; nessun consiglio su taglie.
