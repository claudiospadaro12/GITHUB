# Famiglia D: stagionalita mensile materie prime - RISULTATI (fxcom_season.py, 08/12/2026)

Ipotesi esaminate in IS: 192 celle (mercato x mese); selezionate con |t| >= 2,0 su IS 2004-2014: **19 celle**. Atteso per caso (~5% di 192): 10.

Celle: Argento m2 +, Argento m7 +, Benzina m3 +, Cotone m12 +, Gasolio_riscaldamento m6 +, Mais m2 +, Mais m12 +, Palladio m1 +, Petrolio_WTI m2 +, Petrolio_WTI m3 +, Platino m1 +, Rame m2 +, Rame m7 +, Soia m2 +, Soia m4 +, Soia m9 -, Soia m12 +, Zucchero m6 +, Zucchero m7 +

| Periodo | n | PF | totale % | anni positivi |
|---|---|---|---|---|
| IS (in campione per costruzione) | 208 | 7.09 | 1101.9 | 100% |
| OOS 2015-22 | 152 | 1.44 | 180.7 | 62% |
| HO 2023-26 | 71 | 1.80 | 150.5 | 75% |

Cancelli (PF IS non e un cancello: la selezione e in campione):
- OK  PF OOS >= 1.15
- OK  n IS+OOS >= 200
- OK  anni positivi >= 60%%
- OK  costi x2 PF >= 1.10
- OK  plateau soglia t (4 vicini, serve 80%)
- **NO** rango casuale >= 95.0

Valori: PF costi x2 = 2.70; anni positivi IS+OOS = 84%; PF OOS per soglia t {1.5: 1.32, 1.75: 1.33, 2.25: 1.3, 2.5: 1.22}; null con rendimenti mescolati dentro lo stesso anno: PF OOS mediano 0.98, p95 1.62, rango reale 89 (celle selezionate nei null: mediana 14); n IS+OOS = 360.

**ESITO: SCARTA**