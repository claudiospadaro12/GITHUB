# Dow: DowCla, ScalpTommy e DowMax negli episodi di ribasso (26/12/2026)

Criteri e previsioni scritti prima: `DOW_STRESS_RIBASSO_CRITERI_2026-12-26.md` (con l'addendum sulla validita per mese). Dati: operazioni dei report a 1 minuto gia fatti su `US30F_T` (R29 DowCla MEDIO_F60 2020-26; R63 ScalpTommy v2 MEDIO_F W1 2020-23 + W2 2024-26; R95 DowMax v2 MEDIO_F W1 + W2, 133 operazioni). Episodi: caduta >= 10% su chiusure giornaliere del Dow Dukascopy, operazioni aperte da inizio episodio a 10 giorni dopo il minimo. Script `backtest_pipeline/dow_ribasso_analisi.py`, uscita completa `DOW_STRESS_RIBASSO_RISULTATI_2026-12-26.txt`. Nessun nuovo test nel tester: e una riclassificazione delle operazioni esistenti. Il Q4 2018 (unico episodio nuovo) NON e stato testato.

| EA | episodi (n operazioni) | PF negli episodi | PF fuori | giorno peggiore negli episodi |
|---|---|---|---|---|
| DowCla | 86 | **2,77** | 2,75 | -2,83% (2022) |
| ScalpTommy | 261 | **1,47** | 1,36 | -0,63% |
| DowMax (solo short) | 35 | **1,95** | 1,63 | -2,48% (2022) |

Per episodio (n, PF): DowCla Covid 5 / 1,96, **2022 30 / 0,82**, 12/2024-04/2025 28 / 16,9, 02-03/2026 10 / 4,5, 08-12/2026 13 / 17,9. ScalpTommy Covid 18 / 2,65, 2022 122 / 1,39, 2024-25 59 / 1,31, 2026 19 / 1,78 e 43 / 1,38 (tutti sopra 1,3). DowMax Covid nessuna operazione (primo trade maggio 2020), **2022 17 / 0,65 (-1.259, tutte short)**, 2024-25 8 / solo vincenti, 02-03/2026 2, 08-12/2026 8 (solo vincenti).

## Cancelli e previsioni
- G1 (>= 30 operazioni in episodi): passa per tutti e tre (86 / 261 / 35).
- G2 (PF negli episodi >= 1,10): passa per tutti e tre sul totale.
- G3 (peggior giorno <= 3,5% di 80.000): passa (DowCla -2,83, DowMax -2,48).
- G0 (validita del feed): non rieseguito per la correlazione con `US30F_T` (non e stato necessario perche i report sono su `US30F_T`; i giorni degli episodi vengono da Dukascopy: l'accordo fra i due feed non e misurato).
- Previsioni: P2 (ScalpTommy passa G2, 50%) avvenuta; P3 (DowCla 60%) giusta; P4 (DowMax episodi > fuori, 70%) giusta; P5 giuste (30 operazioni: tutti e tre sopra); P7 (almeno uno fallisce G2, 60%) **sbagliata**: nessuno fallisce sul totale; P1 (almeno un episodio extra, 90%) avvenuto ma non testato (Q4 2018).

## Lettura onesta (non e la stessa cosa del cancello)
- ScalpTommy regge ovunque (PF 1,31-2,65 in ogni episodio, 261 operazioni): e l'unico che si puo dire robusto nel ribasso.
- **DowCla e DowMax passano sul totale, ma il totale e portato dagli episodi corti dal 2024 (V-shape, trend di ritorno)**: nel 2022, l'unico ribasso lungo (9 mesi, -21,6%), DowCla fa PF 0,82 (30 operazioni, -485) e DowMax PF 0,65 (17 operazioni, -1.259). I campioni per episodio sono piccoli (DowCla Covid 5 operazioni, DowMax 2-8): conferma debole.
- DowMax e solo short, quindi guadagna nelle discese rapide e perde nei rimbalzi di un ribasso lungo.
- Il cancello alla lettera e passato; nessuna soglia cambiata. Cosa fare di DowCla e DowMax e decisione di Claudio.
