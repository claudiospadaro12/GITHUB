# UBS R8: GoldJack su UBS 9.5 contro UBS 9.93 (risultati, 30/11-01/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR8_20261130_2347.zip`, 4 passate OK (STATO OK, 0 stop out, 0 no money), SHA256 della 9.93 invariato prima/dopo (`ED9F6E09...46EF2`). Criteri: `UBS_R8_CRITERI_2026-11-30.md`.

| Passata | Operazioni | Netto | PF | DD equity |
|---|---|---|---|---|
| 9.5, 1 minuto 2004-2012 (qualita 96%) | 130 | +3.958,54 | 2,89 | 749,22 (0,75%) |
| **9.93**, 1 minuto 2004-2012 | 130 | +3.958,54 | 2,89 | 749,22 (0,75%) |
| 9.5, tick reali 2025-01..2026-11 | 28 | +451,53 | 2,42 | 200,32 (0,20%) |
| **9.93**, tick reali 2025-01..2026-11 | 28 | +451,53 | 2,42 | 200,32 (0,20%) |

**Esito: UGUALE al centesimo** in entrambe le finestre (soglia scritta: operazioni +-2% e PF +-5%). Coincidono anche con i riferimenti 9.5 di R5/R4 (PF 2,89 con 130 e PF 2,42 con 28). Previsione (60% uguale): confermata, con margine piu netto del previsto.
**Cosa dimostra:** il set GoldJack (formato V9.0) gira sulla 9.93 senza risalvarlo (come aveva detto Wim) e con gli stessi risultati. **Cosa NON dimostra:** nulla sul Dow (gli "Invalid stops" non sono stati provati), nulla su altri set, nulla sulle funzioni nuove (Prop Firm Settings, randomizzazione: non attivate perche ai valori predefiniti). Prossima passata possibile (R9): Dow `g` su 9.93 per vedere se normalizza gli SL.
