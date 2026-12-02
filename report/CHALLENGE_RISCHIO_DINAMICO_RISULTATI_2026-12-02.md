# Rischio per fase e rischio dinamico sulla challenge 80k (02/12/2026)
**Domanda di Claudio ('punto 2'):** si possono accorciare i giorni senza alzare la taglia fissa? Prove (9 varianti scritte prima di vedere i numeri, tutte col guardiano a 4,7% ideale): taglia per fase (fase 1 +10% / fase 2 +5%) e taglia dinamica in funzione dei progressi della fase (p = (saldo-80k)/(target*80k): sotto 0 = indietro, sopra 0,5 = oltre meta strada). Script `challenge_rischio_dinamico.py`, dati `CHALLENGE_RISCHIO_DINAMICO_2026-12-02.csv`. **A** = mix 5 EA, partenze 2025-26 (90 partenze per le fallite, 26 partenze gen-giu 2025 per i giorni; oro in rialzo). **B** = stress su 3 EA nostri (Zoe+Artu+GBPUSD_H) 2014-26, 279 partenze (fallite quasi tutte per il 10% totale); 'oro cala' = 45 partenze con oro < -5% nei 154 giorni.
| Variante | A fallite/90 | A giorni | B fallite/279 | B giorni | B oro cala fallite/45 |
|---|---|---|---|---|---|
| V0 1,75 fisso | 2 | 153,5 | 89 | 256 | 27 |
| V0b 2,0 fisso | 3 | 150 | 95 | 228 | 29 |
| PH1 fase1 2,5 / fase2 1,75 | 6 | 130,5 | 110 | 200 | 30 |
| **PH2 fase1 2,5 / fase2 1,25** | 6 | 137 | **77** | 263 | **19** |
| PH3 fase1 3,0 / fase2 1,5 | 10 | 123,5 | 92 | 211 | 24 |
| DY1 2,0, x0,6 se indietro | **0** | 161 | **44** | 379 | **9** |
| **DY2 2,0, x1,5 se oltre meta** | 2 | **130,5** | 91 | 228 | 27 |
| DY3 2,0, x0,6 indietro e x1,5 avanti | 0 | 161 | 43 | 361 | 8 |
| DY4 2,5, x0,6 e x1,5 | 0 | 156,5 | 104 | 235 | 31 |
**Lettura:** (1) **DY2** (taglia 2,0 che sale a x1,5 quando si e oltre meta strada) e il miglioramento quasi gratuito: in A 130 giorni invece di 150 (2,0 fisso) con 2 fallite invece di 3; in B stessi giorni (228) e 91 fallite contro 95. (2) **PH2** (fase 1 piu alta, fase 2 piu bassa) riduce le fallite in B (77 contro 89 di V0, 19 contro 27 con l'oro in calo) e accorcia A (137 contro 153,5): la fase 2, che vale solo +5%, non ha bisogno di taglie alte. (3) Ridurre la taglia quando si e indietro (DY1/DY3) abbatte le fallite (B 44, oro cala 9/45) ma allunga i giorni (B 379, A 161): e il paradosso del 'stop quando perdi'. (4) PH1/PH3 e DY4 (taglie di partenza alte) aumentano le fallite piu di quanto accorciano.
**Cosa NON e provato:** combinazioni (es. PH2 + DY2), altre soglie (0,5, x1,5, x0,6 sono scelte mie, 9 prove nel contatore); una finestra A con oro in rialzo; B solo 3 EA; il guardiano e ideale (nessun gap). Nessun consiglio su taglie: la taglia dinamica cambia il codice/gestione (oggi gli EA hanno rischio fisso: servirebbero set diversi per fase o un gestore del rischio).
