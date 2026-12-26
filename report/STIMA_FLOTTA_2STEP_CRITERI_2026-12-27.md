# Stima dei tempi della flotta caricata su una FTMO 2-Step (criteri e previsioni, scritti PRIMA)

Data: 27/12/2026. Segue `STIMA_TEMPI_ARTU_EMILYXAU_RISULTATI_2026-12-27.md` (la sola coppia Artu + EmilyXau e troppo lenta). Qui la flotta come caricata.

## Flotta e lotti
Gambe con le serie giornaliere (profitto chiuso del giorno e minimo intragiornaliero rispetto alla chiusura precedente, equity al minuto): GoldenZoe, GoldenArtu, GoldenEmily MEDIO, YenZoe MEDIO, DowCla MEDIO, StefyGold PROP, NasLory MEDIO, LoryDaq MEDIO, ScalpTommy MEDIO, DowMax MEDIO (profilo ASSUNTO), JackTsla MEDIO, ArtuTsla MEDIO. **Mancano GoldichiClau e ClauBigben (nessuna serie a tick).**
- Variante "caricata": moltiplicatori dei set K115 (Zoe 0,575%, GoldenArtu 1,035%, Emily x1,146, YenZoe x1,111, Stefy x1,13, NasLory x1,15) e DowCla con StartLots 3 (0,75 x MEDIO); le altre gambe a 1,0.
- Variante "base": tutti i profili a 1,0 (Zoe 0,5%, GoldenArtu 0,9%, DowCla 1,0).
- Scalatura lineare dei lotti (il lotto reale scala col prezzo: approssimazione).

## Metodo
- FTMO 2-Step su 80.000: Fase 1 +10%, Fase 2 +5%, minimo 4 giorni con operazioni, perdita totale 10% statica e giornaliera 5%; considerata fallita la partenza che tocca -9,5% totale o -4,7% in un giorno (Guardian, stop definitivo, scelta prudente). Fase 2 dal giorno dopo la Fase 1.
- Slippage: A tester, B medio misurato, C stress (stesse serie delle simulazioni del 26/12).
- Finestre: rialzo (partenze mensili 10/2024-10/2025, 13; orizzonte fino al 30/10/2026, con LoryDaq e NasLory) e calo (partenze 10/2021-03/2022, 6; fino al 30/12/2022; senza LoryDaq e NasLory, che non hanno serie in quella finestra).
- Esiti: completata (due fasi), fallita, non finita. Tempi in giorni di calendario.

## Previsioni
- P1: caricata, rialzo, slippage B: tempo mediano della Fase 1 sotto 120 giorni (65%).
- P2: caricata, rialzo, B: tempo mediano per le due fasi sotto 240 giorni (55%).
- P3: calo, B: meno del 50% delle partenze completa le due fasi (70%).
- P4: rialzo, C: almeno il 25% delle partenze fallisce (55%).
- P5: caricata, rialzo, B: tempo mediano delle due fasi inferiore a un quinto di quello della sola coppia Artu + EmilyXau PROP (1.364 giorni) (90%).
- P6: la variante "caricata" accorcia i tempi rispetto alla "base" ma con piu fallite in C (60%).

## Limiti dichiarati prima
Una finestra con indici e oro in rialzo, una in calo con 6 partenze, flottante a 1 minuto, set di terzi in campione, scalatura lineare, DowMax e profili di alcune gambe assunti, GoldichiClau e ClauBigben assenti, nessun filtro notizie, nessun costo di richiusura del Guardian. Nessun consiglio su taglie.
