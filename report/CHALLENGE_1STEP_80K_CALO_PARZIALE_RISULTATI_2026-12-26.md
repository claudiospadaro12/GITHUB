# 1 Step 80k con indici in calo, prova PARZIALE senza Nasdaq (ott 2021 - dic 2022) (26/12/2026)

Criteri e previsioni scritti prima: `CHALLENGE_1STEP_80K_CALO_CRITERI_2026-12-26.md` (addendum 1). Script `backtest_runner/simulatore/c1s_*bear*.py`, dati `CHALLENGE_1STEP_80K_CALO_PARZIALE_DATI_2026-12-26.csv`.
Gambe: DowCla, DowMax, ScalpTommy, YenZoe, Emily, Stefy, JackTsla, ArtùTsla (da report del tester a 1 minuto, prezzi M1 2021-2022) piu Zoe/Artu (simulatori Python); 121.473 varianti (max 6 EA), 39 partenze settimanali dal 04/10/2021 al 27/06/2022, orizzonte fino al 30/12/2022 (6-15 mesi, non 12 come nel rialzo). Scenari A (senza slippage), B (media dei fill), C (stress). Le gambe su Nasdaq (LoryDaq, NasLory) NON ci sono: manca l'export.
Nel periodo: Nasdaq -33%, Dow -21,6% (04/01-30/09), Tesla -65%, oro laterale, USDJPY in forte rialzo.

## Esito in breve
**Nel calo le combinazioni robuste del rialzo (senza LoryDaq) non finiscono in tempo: senza slippage il 77-100% delle partenze arriva a +10%, con slippage medio il 49-82%, con stress quasi nessuna (0-5%).** Nessuna ha fallite tranne la prima (ALTO su ScalpTommy e DowMax: 2 fallite in B, 11 in C su 39).
| Equivalente senza LoryDaq (Zoe / Artu) | Rialzo: giorni (stress) | Calo A: passate, giorni | Calo B: passate, giorni | Calo C: passate, fallite, non finite |
|---|---|---|---|---|
| DowCla PROP + DowMax MEDIO + ScalpTommy ALTO (1,3 / 0,9) | 95 | 36/39, 206 | 19/39, 292 | 0/39, **11 fallite**, 28 |
| DowCla PROP + ScalpTommy MEDIO + JackTsla MEDIO + ArtùTsla PROP (0,9 / 0) | 99 | 30/39, 173 | 24/39, 203 | 1/39, 0, 38 |
| DowCla PROP + ScalpTommy MEDIO + JackTsla MEDIO (0,9 / 0,9) | 109 | 34/39, 193 | 26/39, 283 | 2/39, 0, 37 |
| DowCla PROP + ScalpTommy ALTO + JackTsla PROP (1,3 / 0,9) | 93 | 39/39, 173 | 32/39, 207 | 2/39, 0, 37 |
Solo EA nostri (Zoe + Artu): nessuna partenza arriva a +10% nel calo (0/39; 26 non finite per Zoe 1,3% + Artu 0,9% anche senza slippage... 13 non finite nel caso migliore, 0 fallite), l'oro laterale non da' trend a Zoe (-843 su 15 mesi a 0,5% senza slippage).

## Le migliori nel calo (0 fallite in A, B, C; ordine: partenze completate in C, poi giorni)
Ammesse 5.271 su 121.473; con completate >= 90% in C solo 4, >= 75% 472. La migliore: ScalpTommy ALTO + YenZoe MEDIO + JackTsla PROP + ArtùTsla ALTO + Zoe 0,5% + Artu 0,5%: completate 95% (B) e 92% (C), mediana 108 giorni (B) e 133 (C), giorno peggiore 2,60%, DD chiuso massimo 11,4% dal picco della finestra (le partenze non fallite hanno comunque rispettato il 10% dalla loro partenza). Quasi tutte le prime contengono YenZoe (USDJPY in rialzo nel 2022), ScalpTommy ALTO e Tesla ALTO. Senza oro UBS: stesse combinazioni. **Le combinazioni con Emily/Stefy sono ammesse in 32 casi su 5.271 e completano in media il 2% delle partenze: nel 2022 l'oro laterale le uccide.**

## Previsioni (scritte prima)
P8 (almeno una ammessa in B e C, 75%): giusta. P9 (mediana almeno 1,3 volte quella del rialzo, 65%): giusta (173-206 contro 73-88). P10 (almeno una delle tre equivalenti fallisce in C, 45%): SBAGLIATA (la prima si, ha 11 fallite). P11 (Emily/Stefy piu non finite, 60%): giusta. P12 (ScalpTommy ALTO piu penalizzato di MEDIO, 50%): SBAGLIATA (ammesse 4,3% contro 3,7%). Totale 3 giuste, 2 sbagliate.

## Limiti
- Manca il Nasdaq: tutte le combinazioni "robuste" del 26/12 contengono LoryDaq, quindi il test completo e ancora da fare con l'export `NASUSD_F_T` 2021-2022.
- Finestra piu corta: le partenze di giugno 2022 hanno solo 6 mesi davanti, quindi "non finite" non significa fallite; i giorni mediani sono calcolati solo sulle passate (distorti verso il basso nelle partenze tarde).
- Oro: solo il 56-57% degli ingressi di Emily/Stefy cade nella barra M1 convertita da FTMO a BCM (nel 2024-26 era il 71%): il flottante dell'oro del 2021-22 e meno affidabile.
- Slippage: come nel rialzo (misurato nel 2025-26 su 8 fill d'oro); per il 2021-22 e probabile che costasse meno (oro piu basso, spread diversi) ma non misurato.
- Zoe/Artu a livello giorno con minimi sommati; GoldichiClau e ClauBigben assenti. Nessun consiglio su taglie.
