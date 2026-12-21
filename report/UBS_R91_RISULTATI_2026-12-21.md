# UBS R91 - RISULTATI: 35 set PETROLIO su USOIL, screening a 1 minuto (21/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR91_20261221_2136`, parser `backtest_pipeline/ubs_r91_parse.py`, tabella `UBS_NOTTE/RISULTATI_R91_2026-12-21.csv`. 35/35 passate valide (qualita 99%), 1 minuto 2024-01..2026-11-13 (storico USOIL dal 2024-10), deposito 100.000, 0,1 lotti. I 12 youknowho sono stati provati con il fine settimana corretto (00:01), quindi NON "cosi come consegnati".

## Esito
- **12 set youknowho (P01-P12): 0 operazioni, NON misurabili su BCM.** Causa trovata nel giornale: ~3.550 righe per set `Volume is less than the minimal allowed SYMBOL_VOLUME_MIN=0.1`. In questi set `MaxLots=0.01` (gli altri hanno 99): l'EA calcola un lotto limitato a 0,01 e BCM per USOIL vuole almeno 0,1. Il problema del fine settimana 00:00 (R91S/R91T) era reale ma separato. Non e un difetto dei set: e il lotto minimo di BCM. (Per provarli servirebbe `MaxLots` alzato: modifica nostra, passata a parte.)
- **Passano G0-G3 e G4: 3 set su 23 misurabili** (G4 = netto > 0 in >= 2 anni solari su 3):
  - P19 `ubs-xti-h1-c-fixedlotMOD02` (H1): 115 op, PF 1,96, +134,71, DD 0,03%, PF senza i 3 migliori 1,86, anni +5 / +34 / +95.
  - P20 `ubs-xti-h1-f-fixedMODH1` (H1): 250 op, PF 1,34, +90,38, DD 0,13%, senza top3 1,17, anni +12 / -26 / +104.
  - P35 `XTIUSD_DAILY_n` (D1): 55 op, PF 1,31, +106,70, DD 0,10%, senza top3 1,16, anni (2024 nessuna op) +25 / +82.
- Quasi: P24 (PF 1,38, 204 op, ma solo 1 anno positivo su 3 = cade G4), P21 (1,27, 1 anno), P30 (1,15 < 1,20), P23 (1,12), P28 (1,06). Tutti gli altri PF < 1: Till XTW07 0,95 (211 op), SpotCrude A/G 0,91 / 0,77, P18 0,70, P22 0,77, P26 0,86, P27 0,76.
- P14=P16 e P15=P17 danno risultati identici (stessi set sotto nomi diversi): 33 set distinti misurabili, non 35.

## Previsioni (scritte prima) - 5 giuste su 7
P1 "almeno 1 passa" 45%: avvenuto -> sbagliata. P2 "piu di 5 passano" 10%: no -> giusta. P3 "> 17 con PF < 1,20" 85%: si (30) -> giusta. P4 "youknowho < 20 operazioni" 40%: si (tutti 0) -> sbagliata. P5 "almeno 3 senza operazioni" 55%: si (12) -> giusta. P6 "per i passati il 2026 pesa > 50% del netto" 70%: si (71% / >100% / 77%) -> giusta. P7 "SpotCrude Daily passa" 25%: no -> giusta.

## Limiti
25 mesi di petrolio (2024-10..2026-11), il 2026 domina in tutti e tre i passati (P20 ha 2025 negativo); netto minuscolo (+90..+135 su 100.000 a 0,1 lotti, cioe lo 0,1%: l'edge e reale solo se si scala il lotto, con DD che scala uguale); 1 minuto non tick; set di terzi in gran parte in campione; 35 prove petrolio nuove (contatore ora 100 con R51/R55/R88); nessuna durata ne weekend misurati (set H1 con KillOpen non verificato). Passare = candidato al tick (R92), NON promozione; soglie non toccate.
