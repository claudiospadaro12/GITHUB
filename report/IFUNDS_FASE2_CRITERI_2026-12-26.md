# iFunds fase 2: aggiungere gli EA di Wim (R120): criteri e previsioni (26/12/2026, scritti PRIMA di eseguire)

Contesto: `IFUNDS_FASE1_RISULTATI_2026-12-26.md` e `CONFRONTO_FTMO_IFUNDS_RISULTATI_2026-12-26.md`. Claudio chiede di includere nei confronti gli EA di Wim (Gold Reaper, Gold Phantom, Goldbot, Daytrade Pro, Gold Bundle) accanto ai nostri.

## Cosa si puo gia dire e cosa serve
Le gambe sul motore UBS di Wim (DowCla, DowMax, ScalpTommy, YenZoe, Emily, Stefy) sono GIA nella fase 1. Mancano gli EA con serie continue 2020-2026: Gold Reaper, Gold Phantom e Goldbot (MaxBotOro) hanno solo corse di un anno (2013, 2018, 2020, 2025), GinoLeo e Daytrade Pro hanno finestre A/B/T non coincidenti con le nostre serie; LoryXau/EmilyXau (set del Gold Bundle: G50561 e longterm_O) hanno solo test per blocchi. Per entrare nelle simulazioni servono corse CONTINUE 2020-01-01 -> 2026-11-01.

## Corse R120 (9 passate, 1 minuto, deposito 80.000, set MEDIO gia provati e GIA CONSEGNATI, nessuna modifica)
ReapKiraGold (v1), TommyPhantom (v2), MaxBotOro (v3), GinoLeoPro, GinoLeoRush, EuroNiky e YenStefy (Daytrade Pro EURUSD V2 e USDJPY V3, versioni solo hard SL, senza chiusura del venerdi perche su iFunds il weekend non e vietato), LoryXau (G50561) ed EmilyXau (longterm_O) = Gold Bundle sul motore UBS 9.5. Non inclusi: i set originali G80388/G80482/G80480 (set di terzi con file non ancora nel repo) e Daytrade Pro a 13 coppie (escluso da Claudio).

## Come si usano (dopo lo zip)
1. Costruzione delle serie giornaliere con flottante dai report (oro FTMO e USDJPY M1 gia in mano; EURUSD M1 NON disponibile: per EuroNiky il flottante e stimato solo dal DD del report, dichiarato), lotti per profilo e moltiplicatore k come nella fase 1, slippage B e C (oro 1,95+0,32 USD/oncia, USDJPY assunto).
2. Stesso schema della fase 1 (iFunds DD 6/7/8/10%, prelievo mensile, 365 giorni; rialzo 13 partenze 10/2024-10/2025, calo 6 partenze 10/2021-03/2022) e del confronto con FTMO 2 Step.
3. Stessa regola di scelta: violazioni <= 10% (B) e <= 25% (C) nel rialzo e al massimo 2 su 6 nel calo; ordinamento per incasso mediano a 12 mesi. Riporto la migliore con i soli nostri EA, con i soli EA di Wim, e mista.

## Previsioni
- P18: la migliore combinazione robusta mista (nostri + Wim) ha un incasso mediano nel rialzo piu alto di almeno 3 punti percentuali della migliore con i soli nostri a ogni DD: 35%.
- P19: nel calo nessuna gamba oro di Wim (Reaper, Phantom, Goldbot, GinoLeo, LoryXau, EmilyXau) entra nella migliore robusta: 70%.
- P20: Daytrade Pro (EuroNiky o YenStefy) compare nella migliore robusta di almeno un DD: 40%.
- P21: ReapKiraGold ha violazioni (DD) nel calo piu alte di TommyPhantom e MaxBotOro: 55%.
- P22: la migliore robusta di Wim da sola (senza i nostri) rende meno della meta della mista nel rialzo: 60%.

## Limiti dichiarati prima
Set MEDIO v1/v2/v3 scelti in precedenza; slippage oro misurato su 8 fill; EURUSD senza barre M1 nel cloud; Gold Bundle rappresentato da due set (non da tutto il pacchetto); finestre piccole (13 e 6 partenze); nessun consiglio di acquisto.
