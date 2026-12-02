# R13: Dow "nostro" (6 varianti del set `g`), risultati (02/12/2026)
**Che cos'e:** il set `US30_VOL_M15_g` di Wim e 6 sue varianti (+-20% su 7 parametri, seed 20261202) a tick reali sul clone `U30USD_T` di BCM, 0,1 lotti, deposito 100.000. Finestra A 2025-01..2026-11 (qualita 100%), hold-out H 26/09..31/12/2024 (qualita tick solo 26%: informativa). Criteri e previsioni: `UBS_DOW_NOSTRO_R13_CRITERI_2026-12-02.md`. Dati: `UBS_NOTTE/RISULTATI_R13_2026-12-02.csv`.

| Job | minSize | A: PF | op | netto | DD | rapporto PF/controllo | cancello A | H: PF | op |
|---|---|---|---|---|---|---|---|---|---|
| g (controllo) | 10000 | 1,92 | 115 | +283 | 0,15% | 1,00 | - | 4,50 | 14 |
| V1 | 8500 | 1,26 | 87 | +69 | 0,18% | 0,66 | NO | 4,17 | 14 |
| V2 | 10000 | 2,28 | 107 | +293 | 0,13% | 1,19 | PASSA | 5,26 | 14 |
| V3 | 10500 | 1,86 | 115 | +265 | 0,16% | 0,97 | PASSA | 4,50 | 14 |
| V4 | 10500 | 2,28 | 157 | +400 | 0,15% | 1,19 | PASSA | **0,49** | 17 |
| V5 | 12000 | 2,33 | 103 | +293 | 0,14% | 1,21 | PASSA | 7,59 | 9 |
| V6 | 9500 | 1,32 | 163 | +172 | 0,27% | 0,69 | NO | 3,65 | 20 |

**Verdetto sui cancelli scritti prima:**
- Famiglia: **4/6 passano (V2, V3, V4, V5)**: cancello >= 4/6 raggiunto per il minimo. V1 e V6 (minSize piu basso: 8.500 e 9.500) scendono sotto 0,75 del controllo.
- **Controllo: 1,92 / 115 operazioni contro il riferimento 1,88 / 113** (scritto "deve riprodurre"): scarto di 2 operazioni e 2% di PF, probabile differenza di data finale (13/11 contro il riferimento); il cancello alla lettera NON e rispettato. I rapporti sono calcolati sul controllo di QUESTA corsa (stesse condizioni), quindi restano validi; lo dichiaro come riserva.
- **Hold-out H: criterio NON rispettato da V4** (PF 0,49 su 17 operazioni, -57 USD; soglia: nessuna variante < 0,8 con >= 5 operazioni). V4 e anche la variante con piu operazioni (+37%): e la candidata "piu produttiva" ma bocciata dall'unica finestra fuori campione. Le altre 5 hanno H 3,65-7,59 su 9-20 operazioni (tutte positive, ma 26% tick: poco peso).
- **V3 = controllo in H al centesimo** (4,50 / 14 / +35,34): il passo minSize 10.000 -> 10.500 non cambia nulla in H, ed e quasi uguale in A (-3% PF): variante quasi inerte, non un set davvero diverso.

**Previsioni:** P1 giusta (4/6; previsto >= 4). P2 giusta (PF mediano delle 6 varianti 2,07, dentro 1,4-2,2). P3 giusta (V4 +37% operazioni; V1 -24%). **P4 sbagliata** (V4 in H 0,49).

**Lettura onesta:** il `g` e un plateau decente intorno al centro (V2, V3, V5 migliorano o uguagliano il controllo, V1/V6 peggiorano quando minSize scende): niente di nuovo come vantaggio, solo conferma che set vicini reggono. **Candidate utilizzabili come "Dow nostro": V2, V3 (quasi inerte), V5.** V4 fuori finche non si capisce l'hold-out. 22 mesi, una sola finestra, Dow BCM solo dal 2024, ~100 operazioni: PF non e una promessa; DD irrisorio (0,15% a 0,1 lotti) e solo scala del lotto.

**Non misurato / ancora aperto:** simbolo FTMO `US30.cash` (i set provvisori usano ForceSymbol `U30USD` di BCM), tick size reale ('Invalid stops'), hard SL > 0 (nei set e 0), licenza dell'.ex5 UBS sul terminale FTMO, latenza/slippage, secondo periodo (Dow FTMO 2019-23). Set provvisori in `forward_demo/DOW_NOSTRO_VARIANTI/` (V0..V6, magic 978100-978106): non usarli prima di sciogliere i punti aperti. Contatore di campagna: +14 passate.
