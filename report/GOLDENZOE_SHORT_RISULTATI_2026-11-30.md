# Il lato SHORT di GoldenZoe: risultati (30/11/2026)

Criteri scritti prima: `GOLDENZOE_SHORT_CRITERI_2026-11-30.md`. Script `backtest_runner/simulatore/goldenzoe_short.py`, griglia `GOLDENZOE_SHORT_GRIGLIA_2026-11-30.csv`. Oro M1 FTMO 2004-26, barre H4, 12 celle.

| Cella | n IS / OOS / HO | PF IS | PF OOS | PF HO (2023-26) | rango casuale | Passa |
|---|---|---|---|---|---|---|
| A canale 20, nessun regime (speculare) | 223 / 172 / 85 | 0,97 | 1,23 | 0,66 | 90 | no |
| A canale 55, nessun regime (speculare) | 127 / 97 / 52 | 0,95 | 1,11 | 0,42 | 39 | no |
| A canale 20, R1 (sotto SMA200) | 65 / 88 / 17 | 1,64 | 0,98 | 0,94 | 87 | no |
| A canale 55, R1 | 45 / 59 / 13 | 1,36 | 0,92 | 0,63 | 37 | no |
| A canale 20, R2 (R1 e SMA50 < SMA200) | 51 / 73 / 13 | 1,74 | 0,89 | 0,45 | 57 | no |
| A canale 55, R2 | 33 / 49 / 9 | 1,60 | 0,78 | 0,25 | 22 | no |
| B spinta 1,5, nessun regime | 361 / 290 / 135 | 0,87 | 0,89 | 0,71 | 59 | no |
| B spinta 2,0, nessun regime | 236 / 183 / 87 | 0,97 | 1,03 | 0,62 | 72 | no |
| B 1,5, R1 | 82 / 121 / 17 | 1,44 | 1,00 | 1,03 | 81 | no |
| B 2,0, R1 | 51 / 71 / 11 | 1,91 | 1,13 | 0,45 | 79 | no |
| B 1,5, R2 | 67 / 103 / 14 | 1,66 | 0,90 | 0,62 | 76 | no |
| B 2,0, R2 | 44 / 60 / 8 | 1,74 | 0,77 | 0,27 | 30 | no |

**Verdetto: 0 celle su 12 passano i cancelli (PF IS >= 1,30 e OOS >= 1,20, plateau, anni positivi).** Nessuna cella supera l'hold-out (PF 0,25-1,03). Lo short speculare e privo di vantaggio, come nel test del 19/11. Con il filtro di regime il PF migliora nel 2004-2014 (1,36-1,91 su 33-82 operazioni) e crolla nel 2015-2022 (0,77-1,13): non regge fuori campione.

**Previsioni:** P1 (speculare PF < 0,9 in entrambi i periodi) sbagliata: IS 0,95-0,97, OOS 1,11-1,23, quindi vicino a 1 ma senza stabilita. P2 (filtrate con PF IS 0,8-1,2, 0-1 celle passano) meta giusta: nessuna passa, ma il PF IS e piu alto del previsto (1,36-1,74). P3 (nessuna della famiglia B passa) giusta. P4: nessuna cella passa, quindi nessun hold-out da giudicare.

**Limiti:** barre H4 con stop e trail valutati a barra (non tick); il regime usa la SMA su giorni chiusi; 12 celle, nessuna ottimizzazione; non provate altre logiche short (mean reversion agli estremi, calendario: gia chiuse nelle famiglie A-D e nel fade del falso breakout).

**Conclusione:** per ora **GoldenZoe resta solo long**. Il lato short come gamba autonoma non e emerso su questo oro 2004-26. Prossime strade, senza promesse: GoldenZoe flat nei regimi ribassisti e portafoglio con gambe non-oro, oppure famiglie nuove sull'oro (gap, compressione H4, pullback nel trend).
