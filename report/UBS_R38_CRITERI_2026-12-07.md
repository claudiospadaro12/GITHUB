# UBS R38 - criteri e previsioni (scritti PRIMA dei risultati, 07/12/2026)

**Cosa:** i set NOSTRI PROP/MEDIO/ALTO delle famiglie di Wim nel tester BCM, deposito 80.000, per misurare DD per profilo, lotti reali e chiusura del venerdi. **IN CODA** (Claudio 07/12): si lancia SOLO dopo R35A/B/C, R36, R34B/C (un tester alla volta). 78 passate, stima 8-14 ore.

| Gruppo | Set (`forward_demo/`) | Passate |
|---|---|---|
| ReapKiraGold, TommyPhantom (H1), MaxBotOro (D1) | `REAPER_SET_NOSTRI`, `PHANTOM_SET_NOSTRI`, `GOLDBOT_SET_NOSTRI` (magic 987011-13, 990011-13, 988011-13) | 3 EA x 3 profili x 4 anni interi (2013, 2018, 2020, 2025), 1 minuto = 36 |
| GinoLeoPro, GinoLeoRush (oro D1, motore UBS 9.5) | `GTP_SET_NOSTRI` (989011-13, 989021-23) | 6 set x (A 2013-2015, B 2020-2026.11 a 1 minuto; T tick 2025-2026.11) = 18 |
| EuroNiky, YenStefy (Daytrade Pro EURUSD V2 e USDJPY V3, set NOSTRI nuovi) | `DAYTRADEPRO_SET_NOSTRI` (991011-13, 991021-23; nomi definitivi EuroNiky e YenStefy) | 2 x (PROP, MEDIO, ALTO + MEDIO solo hard SL) x (A, B, T) = 24 |

Set Daytrade Pro: base `DTP_EURUSD_V2` e `DTP_USDJPY_V3` (varianti R10-R12), cambiano solo magic, commento, `StartLots` (v1 = 0,01 x obiettivo DD / DD misurato in R11 a 0,01: 1,28% EURUSD, 0,87% USDJPY; USDJPY ALTO limitato a 0,1), `VirtualSL_Safety_Hardstop_dist` = 1,5 x Exit_stop (UNITA E SIGNIFICATO DA VERIFICARE nel report), `UseTradingTimeZones=true`, `KillOpen=true`, `FridayEnd` 20:30 BCM (21:30 nella cartella FTMO, non provata). I file `TEST_*_MEDIO_H` hanno solo l'hard SL (controllo, mai da usare dal vivo).

## Cancelli (per set, tutti scritti prima)
1. **DD** (equity, % del deposito): ordine PROP < MEDIO < ALTO; rapporto con l'obiettivo 3/6/10% nel peggior anno/finestra fra 0,5 e 1,6 (come R23). Per Reaper/Phantom si riporta anche il rapporto con `MaxAllowedDD` (3/9/15).
2. **Lotto reale**: da leggere nel report (lotto per operazione e come cambia nel tempo); se scala col prezzo/saldo, i lotti vanno corretti in una v2 (come R23 -> R24).
3. **Venerdi**: posizioni aperte a cavallo del weekend = 0 (festivita escluse, come R25).
4. **PF di riferimento** (non cancello di promozione): GinoLeo vs R34A (PF 2,10 / 1,42 / 2,04 / 2,71 per 9001; 2,28 / 1,39 / 2,04 / 2,51 per V7, a 0,1 lotti su 100.000); Reaper L0 e Phantom L1 vs conti 09/11 (Randomization 50 allora, 0 adesso: confronto NON alla pari).
5. **Hard SL Daytrade Pro** neutro: MEDIO = MEDIO_H entro +-2% di operazioni e +-0,05 di PF.
6. **Peggior giorno** < 4% a ALTO (informativo).

## Previsioni (probabilita che siano GIUSTE)
- P1 Reaper: DD del peggior anno (2013) circa pari a `MaxAllowedDD` (nel 09/11 L0 con 9 aveva 9,1%): PROP 3-4%, MEDIO 8-10%, ALTO 13-16% (quindi MEDIO e ALTO OLTRE l'obiettivo 6/10: rapporto > 1,6). **70%**.
- P2 Phantom: stesso comportamento del Reaper (MaxAllowedDD ~ DD realizzato). **55%**.
- P3 Goldbot (`MaxRiskPerStrategy` 0,3/0,6/1,0 scalati a mano): DD sotto l'obiettivo (rapporto < 1) in tutti e 3. **60%**.
- P4 GinoLeo: lotto reale scala col prezzo come in R23 (non = StartLots); DD in 2013-15 e 2020-26 diversi di almeno 2x. **70%**; GinoLeoPro DD < GinoLeoRush a pari profilo (piu trade nel V7). **65%**.
- P5 Reaper e Phantom: con `FridayStopHour` 19 restano posizioni nel weekend (il parametro ferma le entrate, non chiude). **50%**.
- P6 Daytrade Pro: l'hard SL a 1,5 x Exit_stop e neutro (cancello 5). **60%**; EURUSD PF molto alto (> 5) anche con i nostri lotti. **70%**; USDJPY PF A (2013-15) sotto 1,15. **45%**.
- P7 Almeno una delle 7 famiglie ha un profilo che il tester non riesce a eseguire (KO per licenza/EA mancante/simbolo): **35%**.

## Limiti dichiarati
Set di Wim (i 5 EA non sono fuori campione), stessa famiglia oro (6 delle 7 famiglie) con rischio di mercato comune; i set standalone non hanno il nome del parametro magic/commento verificato (in tester non conta); Randomization 0 (unici); nessun consiglio su taglie; i lotti sono v1 provvisori; il risultato NON promuove niente da solo (promozione = cancelli di famiglia + decisione di Claudio).
