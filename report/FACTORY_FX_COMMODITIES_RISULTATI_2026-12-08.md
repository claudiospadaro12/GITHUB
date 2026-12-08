# Factory FX e materie prime: RISULTATI (08/12/2026)

**Esito: 0 candidati su 4 famiglie e 47 celle/ipotesi.** Criteri e previsioni scritti PRIMA in `FACTORY_FX_COMMODITIES_CRITERI_2026-12-08.md` (nessuna soglia cambiata). Cancelli = `ea_factory/config/factory.json`; IS 2004-2014 / OOS 2015-2022 / HO 2023-26 (solo riportato). Tribunale automatico per A e B (`ea_factory/verdetti/FXZ_*`, `CMT_*`), script dedicati per C e D (`fxcom_ratio.py`, `fxcom_season.py`; i dati delle tabelle sono in `FACTORY_FX_COMMODITIES_C_DATI_2026-12-08.md` e `..._D_DATI_...`). Specifiche in `ea_factory/specs/fxcom/` (40 JSON). Contatore prove: 165 -> 222 candidati (A 20, B 20, C 5 coppie + 11 leve, D 1).

## A. Z-score D1 forex (20 celle): 0 passano, nessuna oltre 4 cancelli su 7
| cella | n IS | PF IS | n OOS | PF OOS | n HO | PF HO | rango casuale IS/OOS | PF costi x2 | plateau | cancelli OK /7 |
|---|---|---|---|---|---|---|---|---|---|---|
| FXZ_AUDUSD_V0 | 153 | 0.81 | 127 | 1.02 | 56 | 1.37 | 21/76 | 0.83 | 0.0 | 1 |
| FXZ_AUDUSD_V1 | 94 | 0.96 | 77 | 0.72 | 36 | 1.29 | 60/20 | 0.76 | 0.0 | 0 |
| FXZ_EURGBP_V0 | 159 | 0.96 | 118 | 1.27 | 58 | 1.06 | 72/96 | 0.96 | 0.81 | 4 |
| FXZ_EURGBP_V1 | 100 | 1.01 | 64 | 1.14 | 39 | 1.10 | 73/81 | 0.91 | 0.85 | 1 |
| FXZ_EURJPY_V0 | 163 | 1.23 | 126 | 1.12 | 62 | 0.80 | 95/87 | 1.09 | 0.88 | 2 |
| FXZ_EURJPY_V1 | 103 | 0.92 | 73 | 0.99 | 39 | 0.74 | 46/61 | 0.87 | 0.2 | 0 |
| FXZ_EURUSD_V0 | 149 | 0.78 | 119 | 1.04 | 67 | 0.59 | 14/78 | 0.82 | 0.0 | 1 |
| FXZ_EURUSD_V1 | 96 | 0.79 | 71 | 1.16 | 32 | 0.28 | 24/80 | 0.87 | 0.25 | 1 |
| FXZ_GBPJPY_V0 | 177 | 0.95 | 132 | 0.71 | 61 | 1.16 | 58/9 | 0.78 | 0.0 | 1 |
| FXZ_GBPJPY_V1 | 96 | 0.61 | 72 | 0.43 | 38 | 0.94 | 6/1 | 0.48 | 0.0 | 0 |
| FXZ_GBPUSD_V0 | 155 | 0.76 | 132 | 1.14 | 69 | 1.57 | 10/87 | 0.85 | 0.0 | 1 |
| FXZ_GBPUSD_V1 | 92 | 0.78 | 77 | 1.20 | 40 | 1.22 | 23/83 | 0.87 | 0.1 | 1 |
| FXZ_NZDUSD_V0 | 166 | 0.97 | 107 | 0.76 | 50 | 1.31 | 61/19 | 0.81 | 0.06 | 1 |
| FXZ_NZDUSD_V1 | 107 | 0.84 | 64 | 0.55 | 32 | 1.35 | 37/5 | 0.67 | 0.0 | 0 |
| FXZ_USDCAD_V0 | 142 | 0.84 | 115 | 0.65 | 59 | 0.66 | 34/6 | 0.68 | 0.0 | 1 |
| FXZ_USDCAD_V1 | 97 | 1.02 | 66 | 0.73 | 40 | 0.68 | 64/28 | 0.8 | 0.15 | 0 |
| FXZ_USDCHF_V0 | 146 | 0.88 | 118 | 0.87 | 60 | 0.97 | 42/47 | 0.79 | 0.0 | 1 |
| FXZ_USDCHF_V1 | 88 | 1.02 | 75 | 0.86 | 35 | 1.76 | 68/46 | 0.84 | 0.25 | 0 |
| FXZ_USDJPY_V0 | 159 | 0.89 | 124 | 1.05 | 63 | 0.98 | 41/83 | 0.88 | 0.31 | 1 |
| FXZ_USDJPY_V1 | 92 | 0.87 | 70 | 1.06 | 39 | 0.78 | 39/71 | 0.87 | 0.3 | 0 |

Rango casuale mediano 23,5 (richiesto 95-96). Mediana PF IS: V0 0,89, V1 0,90; massimo IS 1,23 (EURJPY V0, poi OOS 1,12 e HO 0,80). Il filtro di regime riduce le operazioni (V1 < 200 in IS+OOS in tutte le 10 coppie) senza alzare il PF. Triage (`SCARTATI/Factory_FXCOM_FXZ_V0/V1_20261208`, 3.392 e 2.044 operazioni): SCARTA, nessuna leva porta il PF OOS a 1,05; lordo +0,009R / -0,010R contro costi 0,027R.

## B. Spinta D1 materie prime (20 celle): 0 passano, nessuna oltre 2 cancelli su 7
| cella | n IS | PF IS | n OOS | PF OOS | n HO | PF HO | rango casuale IS/OOS | PF costi x2 | plateau | cancelli OK /7 |
|---|---|---|---|---|---|---|---|---|---|---|
| CMT_Benzina_CONT | 139 | 0.75 | 132 | 1.16 | 63 | 1.06 | 18/92 | 0.83 | 0.0 | 2 |
| CMT_Benzina_FADE | 138 | 1.03 | 139 | 0.62 | 66 | 0.85 | 76/1 | 0.73 | 0.0 | 1 |
| CMT_Gas_naturale_CONT | 190 | 0.94 | 143 | 0.93 | 68 | 0.90 | 68/66 | 0.82 | 0.08 | 1 |
| CMT_Gas_naturale_FADE | 193 | 0.80 | 142 | 0.94 | 66 | 0.51 | 29/68 | 0.76 | 0.08 | 1 |
| CMT_Gasolio_riscaldamento_CONT | 196 | 0.89 | 133 | 0.69 | 62 | 1.03 | 53/9 | 0.72 | 0.0 | 1 |
| CMT_Gasolio_riscaldamento_FADE | 197 | 0.99 | 138 | 0.92 | 66 | 0.75 | 79/56 | 0.86 | 0.08 | 1 |
| CMT_Grano_CONT | 171 | 0.98 | 137 | 1.11 | 64 | 0.67 | 62/88 | 0.94 | 0.67 | 1 |
| CMT_Grano_FADE | 176 | 0.73 | 143 | 0.74 | 66 | 1.16 | 7/16 | 0.67 | 0.0 | 1 |
| CMT_Mais_CONT | 247 | 1.04 | 162 | 1.05 | 72 | 0.84 | 75/90 | 0.91 | 0.75 | 1 |
| CMT_Mais_FADE | 248 | 0.78 | 158 | 0.98 | 72 | 0.97 | 11/79 | 0.75 | 0.0 | 1 |
| CMT_Petrolio_Brent_CONT | 166 | 1.06 | 130 | 0.90 | 59 | 1.15 | 86/45 | 0.9 | 0.25 | 1 |
| CMT_Petrolio_Brent_FADE | 170 | 0.77 | 128 | 0.94 | 65 | 0.82 | 21/54 | 0.77 | 0.0 | 1 |
| CMT_Petrolio_WTI_CONT | 164 | 0.88 | 124 | 1.06 | 57 | 0.81 | 46/79 | 0.86 | 0.5 | 1 |
| CMT_Petrolio_WTI_FADE | 168 | 0.98 | 126 | 0.71 | 63 | 1.15 | 73/9 | 0.77 | 0.0 | 1 |
| CMT_Rame_CONT | 320 | 0.92 | 227 | 0.94 | 133 | 1.06 | 54/49 | 0.84 | 0.17 | 1 |
| CMT_Rame_FADE | 325 | 0.95 | 227 | 0.96 | 132 | 0.86 | 64/56 | 0.87 | 0.25 | 1 |
| CMT_Soia_CONT | 264 | 1.10 | 163 | 0.77 | 74 | 0.78 | 90/31 | 0.84 | 0.5 | 1 |
| CMT_Soia_FADE | 276 | 0.77 | 169 | 0.86 | 78 | 1.24 | 7/56 | 0.7 | 0.0 | 1 |
| CMT_Zucchero_CONT | 213 | 1.05 | 150 | 0.81 | 53 | 2.30 | 90/34 | 0.83 | 0.17 | 1 |
| CMT_Zucchero_FADE | 217 | 0.71 | 145 | 0.91 | 56 | 0.30 | 8/58 | 0.69 | 0.08 | 1 |

Mediana PF IS: CONT 0,96, FADE 0,79; 15 celle su 20 con PF IS < 1; nessuna con PF IS >= 1,25 (massimo 1,10 Soia CONT). Triage: FADE SCARTA (lordo -0,019R contro costi 0,038R); **CONT: lo STEP 2 da' PROCEDI per la sola leva 'solo Zucchero' (PF IS 1,10 / OOS 1,09 con la divisione 60/40 del triage), isolata fra 16 leve; il tribunale sulle finestre factory da' Zucchero CONT IS 1,05 / OOS 0,81 (HO 2,30 su 53 operazioni, solo riportato): non e' un candidato**, lo STEP 3 non e' stato lanciato (la leva non puo' portare l'IS a 1,25).

## C. Rapporti a reversione (5 coppie + aggregato): 0 passano
| Coppia | n IS/OOS/HO | PF IS | PF OOS | PF HO | cancelli |
|---|---|---|---|---|---|
| Argento/Oro | 55/44/20 | 0,77 | 1,06 | 0,85 | 0/7 |
| Rame/Oro | 67/45/26 | 0,94 | 0,81 | 1,56 | 0/7 |
| Platino/Palladio | 43/48/19 | 0,47 | 0,95 | 1,41 | 0/7 |
| Mais/Grano | 63/41/22 | 1,04 | 2,07 | 1,70 | 3/7 (n 104, rango 80/99) |
| Soia/Mais | 65/46/15 | 1,41 | 1,06 | 0,69 | 3/7 (n 111, costi x2 0,99) |
| **Aggregato 5 coppie** | 293/224/102 | 0,93 | 1,12 | 1,21 | 1/7 (n 517; PF costi x2 0,80, anni positivi 42%) |

Triage sul log aggregato (619 operazioni, R = 2 sigma del log-rapporto; adattatore `ea_triage_routine/adapters/fxcom_ratio_trades.py`): PROCEDI per 'solo SHORT del rapporto' (PF IS 1,21 / OOS 1,23) e 'senza terzile di volatilita peggiore'. Rivalutata 'solo short' con i cancelli factory (`fxcom_ratio_lever.py`, contatore a 16 prove, rango richiesto 99): PF IS **1,23** (soglia 1,25), OOS 1,51, HO 1,10 (53 op), n 252, anni positivi 68%, **costi x2 1,05 (soglia 1,10), plateau 6/8 (75%), rango casuale 98/100 (99 richiesto): SCARTA su 3 cancelli**. Pista debole, non promossa; la scelta del lato e' fatta a posteriori.

## D. Stagionalita mensile materie prime walk-forward: SCARTA per un soffio sul controllo casuale
192 ipotesi (16 mercati x 12 mesi); 19 celle con |t| >= 2 in IS 2004-14 (circa 10 attese per caso): **PF OOS 1,44 (152 op, anni positivi 62%), HO 1,80 (71 op, solo riportato)**; n IS+OOS 360, costi x2 PF 2,70 (dominato dall'IS in campione), PF OOS 1,22-1,33 per soglie t 1,5-2,5 (plateau OK). **Fallisce solo il controllo casuale: rango 89 (rendimenti mescolati dentro l'anno: PF OOS mediano 0,98, p95 1,62) contro 95 richiesto.** Fra le 19 celle: mais feb/dic, soia feb/apr/dic (+) e set (-), rame feb/lug, WTI feb/mar, zucchero giu/lug, argento feb/lug, benzina mar, ecc. Non si puo' fare un EA 'a mercato singolo' con un solo mese per volta e ~8 operazioni a stagione; e' un portafoglio di celle con aspettativa non distinguibile dal caso al 95%. Nota di metodo: la prima versione del controllo (calendario ruotato) era degenere (la rotazione lascia invariata la selezione) e non e' stata usata per nessuna decisione; sostituita PRIMA di guardare il rango, il contatore D conta 1 candidato.

## Previsioni contro esiti (probabilita' scritte prima)
- A: almeno 1 cella passa (6%): **no**. PF IS mediano < 1 (65%): **si'**. V1 migliora V0 in OOS (55%): **no** (0,93 contro 1,03). Almeno 1 cella IS >= 1,25 con n >= 200 (20%): **no**. Rango casuale mediano < 90 (60%): **si'**.
- B: almeno 1 cella passa (7%): **no**. CONT >= FADE (45%): **si'**. >= 14/20 con PF IS < 1 (60%): **si'** (15). Meta' con n >= 200 (55%): **si'** (20/20).
- C: nessuna coppia ne' aggregato passa (94%): **si'**. Aggregato n >= 200 (45%): **si'** (517). PF OOS aggregato >= 1,15 (25%): **no** (1,12). Argento/Oro migliore in IS (30%): **no** (Soia/Mais 1,41).
- D: passa tutto (4%): **no**. PF OOS >= 1,15 (20%): **si'** (1,44). Celle 8-25 (70%): **si'** (19). Rango < 90 (70%): **si'** (89).
- Almeno 1 candidato in tutta la campagna (14%): **no**.

## Limiti onesti
Serie materie prime Yahoo continue non corrette per i roll (segnali falsi possibili; WTI senza 04-06/2020; argento/platino/palladio/caffe/cacao/cotone con barre piatte: esclusi da B); costi e swap ASSUNTI (solo rame, Brent, WTI da misure FTMO); swap forex stress 1,5% su entrambi i lati non misurato; tutte le famiglie tengono piu giorni e attraversano il weekend (non per il funded Standard FTMO); Brent, benzina e grano hanno IS corti (dal 2006-07); i cancelli sono quelli factory (IS 1,25), difficili per edge piccoli. Carry forex e sessioni Londra/NY non testati (nessun dato dei tassi; orologio dei H1 forex che cambia convenzione nel 2014-15: diagnosi nel file criteri). Un test su dati nuovi (broker) non e' stato fatto perche' nessuna cella ha passato.

## Pista residua (non promossa): 'solo short dei rapporti' (Mais/Grano, Soia/Mais) e stagionalita' soia/mais. Per proseguire servirebbero dati indipendenti (futures corretti per i roll o CFD del broker) e un'ipotesi nuova scritta prima: non si ritocca la stessa cella.
