# R110, varianti nostre di P19 (petrolio) + Brent: risultati (26/12/2026)

**Riferimento:** R110 = 6 varianti congiunte ±20% di P19 (`ubs-xti-h1-c-fixedlotMOD02`, USOIL H1) a tick reali e a 1 minuto, piu il set originale sul Brent. Zip `ANNO_ORO_GRADINI_UBSR110_20261225_2202`, parser `backtest_pipeline/ubs_r110_parse.py`, csv `report/UBS_NOTTE/RISULTATI_R110_2026-12-25.csv`. Criteri e previsioni scritti prima: `UBS_R110_CRITERI_2026-12-25.md`.

## Esito
14/14 valide (qualita 99-100%). Controlli = R109 (T19 105 op PF 1,57; U19 104 op PF 2,03), non rifatti.

| Job | T op | T PF | T net | U PF | T/U | T >= 1,18 | op 0,5-1,5x | usabile |
|---|---|---|---|---|---|---|---|---|
| V1 | 96 | 1,66 | +82 | 2,72 | **0,61** | si | si | NO (T/U) |
| V2 | 94 | 1,30 | +44 | 1,75 | **0,74** | si | si | NO (T/U per 0,007) |
| V3 | 157 | 1,40 | +102 | 1,66 | 0,84 | si | si (157 su 157,5) | **SI** |
| V4 | 90 | 1,15 | +21 | 1,56 | 0,74 | **no (1,15)** | si | NO |
| V5 | 94 | 1,35 | +59 | 1,57 | 0,86 | si | si | **SI** |
| V6 | 96 | 1,32 | +50 | 1,64 | 0,80 | si | si | **SI** |

**Famiglia NON promossa: 3/6 (servono 4).** PF tick delle varianti 1,15-1,66 (mediana 1,34 contro 1,57 del controllo); nessuna sotto 1,00.

## Brent (originale, informativo)
BKT tick 98 op PF 1,05 (+11 su 100k), BKU 1 minuto PF 1,31. A tick sotto 1,15: **il vantaggio non si trasferisce al Brent**, resta specifico del WTI/USOIL (e della finestra).

## Misure riportate (non cancelli)
- Ingressi dei controllo ritrovati nella variante (stessa direzione, entro 5 minuti): V1 75%, V2 71%, V3 85%, V4 63%, V5 62%, V6 82%; mediana 73%. Entro 60 minuti 70-96 su 105. Quindi i trade NON sono unici: piu bassa della misura di altri set (80-99%) ma ancora circa due terzi/tre quarti.
- Senza i 3 migliori (PF tick): V3 1,34, V5 1,26, V6 1,23 (controllo 1,48).
- Anno: V3 2025 +11 / 2026 +91 (89% nel 2026); V5 +57 / +2 (97% nel 2025); V6 +25 / +25. Le tre usabili hanno profili temporali diversi: nessuna regge entrambi gli anni con peso simile salvo V6.
- Weekend (posizioni a cavallo del sabato, tick): V3 2, V1/V2/V4/V5/V6 0, Brent 3. Netto minuscolo (+50..+102 su 100k a 0,1 lotti = 10 barili).

## Previsioni (7 su 9 giuste)
P1 14 valide: giusta. P2 famiglia promossa 45%: non avvenuto, giusta. P3 mediana T < 1,57: giusta (1,34). P4 qualche T < 1,00 (35%): non avvenuto, giusta. P5 Brent >= 1,15 (25%): non avvenuto, giusta. P6 operazioni fuori 0,5-1,5x (30%): non avvenuto, giusta. P7 ingressi comuni mediana >= 80% (75%): **sbagliata** (73%). P8 T/U mediano < 0,85: giusta (0,77). P9 2026 > 50% in tutte le usabili (80%): **sbagliata** (V5 3%, V6 50%).

## Lettura
P19 regge parzialmente alle perturbazioni: 3 varianti su 6, la meta del cancello. Il vantaggio e fragile: scende a tick (rapporto T/U 0,6-0,86, piu basso del controllo 0,77 in 3 casi su 6), dipende dall'anno e non passa al Brent. Una sola finestra (storico USOIL dal 2024-09), 14 mesi di petrolio per il tick. Nessun set PROP/MEDIO/ALTO: prima servono specifiche petrolio su FTMO, un secondo periodo e il nome di Claudio. P19 resta candidato debole; P35 (D1) non toccato.
