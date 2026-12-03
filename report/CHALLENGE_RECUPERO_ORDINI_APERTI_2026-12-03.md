# Recupero challenge con gli ordini aperti (screenshot 03/12/2026 12:25 server FTMO)
Conto FTMO-Server 510359516, Hedge, EUR. Bilancio 79.892,51, equity 78.884,99, margine 4.477,24, flottante -1.007,52. **Taglia assunta 80.000 (non confermata).**
Posizioni: AUDJPY buy 3,47 lotti @106,694 (SL 106,271, TP 106,669 sotto l'ingresso, ora 106,483, -421,00); CADJPY buy 3,63 lotti @112,823 (SL 112,355, TP 112,897, ora 112,542, -586,52, commento SEGNALE LEONARDO). Rischio fino allo SL (stima, EURJPY 173,9): AUDJPY ~423 EUR dal prezzo attuale (844 dall'ingresso), CADJPY ~390 (977): ~813 EUR ancora da perdere se entrambi chiudono a SL -> equity ~78.070 (-2,4%). Entrambe long contro lo yen: rischio quasi unico. Nessuna posizione su oro.
Simulazione 4 EA nostri tutti venerdi-safe (Zoe venerdi / Artu / GBPUSD_H venerdi / Ichimoku v3.10), fase 1, partenze 144, regola `CHALLENGE_RECUPERO_CRITERI` (fallisce <= 20%, poi passa% piu alta), dati `CHALLENGE_RECUPERO_ORDINI_APERTI_DATI_2026-12-03.csv`:
| Partenza da | Miglior combinazione (Zoe/Artu/GBP/Ich %) | passa / fallisce / mediana |
|---|---|---|
| bilancio 79.892 | 0,5/0,5/0,9/0,15 | 100% / 0% / 386 gg (giorno peggiore 2,0%) |
| equity 78.885 | 0,5/0,9/0,9/0,15 | 97,9% / 2,1% / 394 gg (2,0%) |
| equity se entrambi a SL 78.072 | 0,5/0,9/0,5/0,15 | 92,4% / 1,4% / 504 gg (6% non finite) |
Piu veloci con fallite <= 5%: da 79.892 0,5/0,9/0,5/0,3 97% / 2,8% / 322 gg; da 78.885 0,5/0,9/0,9/0,15 394 gg. Limiti: una sola storia di 144 partenze, i JPY aperti NON sono nella simulazione (si e' usato l'equity come partenza), 1 minuto, flottante GBPUSD stimato. Nessun consiglio su taglie.
