# EA Factory, LOTTO 1: risultati (01/12/2026)
Criteri e previsioni scritti prima: `LOTTO1_CRITERI_2026-12-01.md`. 24 specifiche donchian H4 (N 20 e 55, stop/trail 3 ATR), 10 cross forex 2005-26 + Nasdaq/S&P 2011-26. Contatore prove: 27 candidati in totale. Verdetti in `verdetti/L1_*`, tabella `/tmp/lotto1.log` riassunta qui.

**Esito: 2 PROMUOVI su 24, entrambi su GBPJPY. Nessun candidato secondo la regola scritta prima** (serviva lo stesso schema su >= 2 coppie e HO > 1,15).
| Cella | IS PF | OOS PF | HO PF | note |
|---|---|---|---|---|
| GBPJPY N20 | 1,32 | 1,19 | 0,79 | costi x2 1,19; plateau 12/12; rango casuale 93/67 (bandiera) |
| GBPJPY N55 | 1,35 | 1,42 | 0,94 | costi x2 1,31; plateau 12/12; rango casuale 93/92 |
Altre celle: EURJPY N20 IS 1,11 / OOS 0,99, USDJPY N20 1,02 / 1,17, Nasdaq N20/N55 IS 1,17/1,12 e OOS 1,17/1,22 (sotto le soglie IS) con HO 1,51/1,80 (non si sceglie sull'HO), tutte le altre IS o OOS < 1,0-1,15. USDCAD HO 1,18-1,24 ma IS/OOS 0,87-0,91.
**Lettura:** GBPJPY e la coppia piu volatile e quella con il costo piu alto in pip: se il trend H4 esiste e solo li, l'altra spiegazione e un caso fra 24 prove. Le altre coppie yen (EURJPY, USDJPY) non lo confermano e **HO 2023-26 fallisce (0,79/0,94)**: stesso schema del decadimento visto con oro short, gap e compressione. **Previsioni:** >= 1 PROMUOVI (15%): si ma su una sola coppia; 0 PROMUOVI (85%): no in senso stretto; >= 6 celle con IS > 1 e OOS < 1,15 (70%): no (circa 5).
**Decisione (regola scritta):** GBPJPY donchian H4 NON e candidato; nessuna soglia abbassata, griglia non allargata. Resta una pista debole da rimisurare solo con dati indipendenti (feed diverso, tick) se Claudio vuole. **Lotto chiuso: 0 candidati.**
**Limiti:** motore a barre, swap forex non modellato (GBPJPY long/short ha carry molto diverso), costi fissi nel tempo, un solo broker.
