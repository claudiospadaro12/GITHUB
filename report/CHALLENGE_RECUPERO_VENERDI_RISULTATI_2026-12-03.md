# Recupero challenge FTMO 80k con TUTTI gli EA che chiudono il venerdi (conto Standard) — 03/12/2026
Motivo: il conto FTMO di Claudio NON e Swing: nessuna posizione nel weekend. Script `challenge_recupero.py` / `challenge_5ea.py` con `GBP_FRI=20` (chiusura del venerdi di GBPUSD_H), dati `CHALLENGE_RECUPERO_VENERDI_DATI_2026-12-03.csv`, `CHALLENGE_RECUPERO_5EA_VENERDI_DATI_2026-12-03.csv`, simulatore `backtest_runner/simulatore/gbpusd_h_venerdi.py`. Regola di scelta invariata (`CHALLENGE_RECUPERO_CRITERI`): fallisce <= 20%, poi passa% piu alta.

## Audit weekend
- GoldenZoe v1.14 (set `_Venerdi`), GoldenArtu v1.03, Ichimoku v3.10 (set `_Venerdi`): gia chiudono il venerdi (testato nel tester BCM: 0 operazioni oltre il venerdi).
- **GBPUSD_H (EAF_RSIPB_GBPUSD_H): NON chiudeva** (tiene fino a 72 h, 36% dei trade attraversava il weekend). Lo Shield ha gia `InpShFridayCloseHr`: set `*_Venerdi.set` con `InpShFridayCloseHr=20` (ORA SERVER FTMO; sul tester BCM sarebbe 19). Replica fastsim (FTMO H4): senza chiusura 469 op PF 1,26 / 1,40 / 1,33, R tot 42,1; **con chiusura (20) 514 op PF 1,26 / 1,28 / 1,50, R tot 30,5 (-28%)**; chiusura a 16: 1,29 / 1,23 / 1,37. Cancelli PF >= 1,15 rispettati; i trade che sembrano attraversare il weekend nel conteggio sono aperture della domenica sera (nessun vero attraversamento). Non provato nel tester MT5.
- **Dow g e GoldJack (set di Wim, motore UBS): chiusura del venerdi NON verificata** (GoldJack 1-4% delle operazioni attraversa il weekend; per il Dow non misurato): nei mix da 5 EA restano SENZA chiusura del venerdi e quindi NON sono compatibili col conto Standard finche non si verifica un input equivalente.

## Risultati 4 EA nostri (Zoe venerdi + Artu + GBPUSD_H venerdi + Ichimoku v3.10), regola scritta
| Scenario | Venerdi-safe: combinazione (Zoe/Artu/GBP/Ich %) | passa / fallisce / mediana | Prima (GBPUSD senza chiusura) |
|---|---|---|---|
| A da -3% (77.600) | 1,3 / 0,5 / 0,5 / 0 | 90,3% / 9,7% / 462 gg, giorno peggiore 1,96% | 0,5/0,9/0,5/0,15: 91,7% / 1,4% / 531 gg |
| B da -5% (76.000) | 1,3 / 0,9 / 0,5 / 0 | 84,7% / 15,3% / 474 gg, giorno peggiore 2,39% | 1,3/0,9/0,5/0: 86,1% / 13,9% / 478 gg |
| C da -8% (73.600) | nessuna combinazione con fallisce <= 20% e passa >= 50% | — | idem (42% / 40% non finite) |
Lettura: la chiusura del venerdi di GBPUSD_H costa pochi punti percentuali di passaggio e, da -3%, cambia la combinazione migliore (Ichimoku 0,15 non e piu nella migliore; vedi CSV per le alternative con Ichimoku). Tempi: da -3% circa 15 mesi, da -5% circa 16 mesi (mediana); le combinazioni piu veloci (sotto 12 mesi) falliscono 17-20% o piu.

## Mix da 5 EA con GBPUSD_H venerdi (Dow g e GoldJack SENZA chiusura: NON compatibile Standard) da 77.600
Partenze 2025 (26): x1,0 197 gg, x1,5 150,5 gg (0 fallite), x2,0 116,5 gg, x2,5 71 gg (1 fallita); sulle 90 partenze x1,5 5 fallite, x2 8. I 150 giorni di ieri sono questo mix; non si possono usare sul conto Standard finche le gambe di Wim tengono il weekend.
Limiti: una finestra con oro in rialzo per i veloci, 1 minuto, flottante GBPUSD stimato, set di Wim non pronti per FTMO. Nessun consiglio su taglie.
