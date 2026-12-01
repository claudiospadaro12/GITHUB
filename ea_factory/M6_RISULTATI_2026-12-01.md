# M6: filtro orario (senza entrate alle 12:00 server) su GBPUSD RSI pullback: risultati (01/12/2026)
Criteri e previsioni: `M6_CRITERI_2026-12-01.md`. Simulatore corretto (senza lookahead). Contatore prove 88 (famiglia `rsi_FX_GBPUSD` 12), rango casuale richiesto 98,6.
| Variante | IS PF (n) | OOS PF (n) | HO (non pulito) |
|---|---|---|---|
| Baseline (corretta) | 1,12 (195) | 1,30 (156) | 1,45 (63) |
| **Senza le 12:00** | **1,26** (176) | **1,40** (139) | 1,33 (57) |
| Senza le 0:00 | 1,08 | 1,41 | 1,43 |
| Senza le 4:00 | 1,11 | 1,22 | 1,46 |
| Senza le 8:00 | 1,09 | 1,26 | 1,53 |
| Senza le 16:00 | 1,12 | 1,26 | 1,70 |
| Senza le 20:00 | 1,19 | 1,34 | 1,34 |
**Cancelli del tribunale per la leva delle 12:00:** PF IS 1,26 OK; PF OOS 1,40 OK; operazioni 315 OK; anni positivi 72% OK; costi x2 1,26 OK; plateau dei vicini 15/16 (94%) OK; **ingressi casuali: rango 98/100 contro 98,6 richiesto = NON PASSA di 0,6 punti** (cancello duro per i sistemi a pattern; la soglia sale con il contatore, quindi ogni prova in piu la rende piu severa). **ESITO: SCARTA.** Nessuna soglia abbassata.
**Test di specificita (regola (b)):** guadagno della leva 12:00 = +0,14 IS / +0,10 OOS; nessuna delle altre 5 esclusioni supera la meta di quel guadagno su IS e OOS insieme (la migliore, le 20:00, +0,07 / +0,04): **specificita rispettata (0 su 5, ammessi al piu 1)**. Previsioni: (a) tutti i cancelli 30%: no (manca per un soffio il rango casuale); (b) specificita 35%: si.
**Lettura onesta:** e la prima leva che migliora in modo specifico il GBPUSD RSI pullback (esclude l'ora prima dell'apertura USA, 14:30 server), ma resta una leva post hoc scelta fra 5 con campioni piccoli (176 operazioni IS), un solo mercato forex, e il vantaggio rispetto ai casuali e al limite del cancello. L'HO 2023-26 non e pulito per questa leva. **Stato: pista debole in osservazione, NON candidato.** Per promuoverla servono dati indipendenti (un secondo feed o un altro periodo), non altre varianti sugli stessi dati.
