# UBS R41c — NasLory, breakout contro retest sulla TestVersion di Wim: il confronto vero (08/12/2026, scritto prima dei risultati)
Perche: R41 = controllo non riprodotto + retest 50 rifiutato; R41b = retest funziona da trigger 150, ma sulla sonda (14 operazioni, 2 mesi) 73% / 73% / 50% degli ingressi coincide entro 5 minuti con il breakout e 100% entro 1 ora. Claudio (08/12): 'voglio andare in fondo'. DEVIAZIONE DICHIARATA dal gate 1 di R41: il controllo e quello della STESSA TestVersion (non R33, che la build di Wim non riproduce).
## Passate (6)
W = 1 minuto 2024-01-01 -> 2026-11-13, T = tick reali 2025-01-01 -> 2026-11-13; NASUSD_T, deposito 80000, set `TV_NasLory_breakout.set` (= NasLory MEDIO v2), timeout 60 minuti.
| job | modalita | finestra |
|---|---|---|
| V0W / V0T | breakout (EntryModel=1) | W, T |
| R150W | retest trigger 150, scadenza 0 | W |
| R500W | retest trigger 500, scadenza 0 | W |
| R500E2W | retest trigger 500, scadenza 2 ore | W |
| R500T | retest trigger 500, scadenza 0 | T |
(150 e 300 davano risultati identici in R41b: 300 non si ripete.)
## Cancelli (soglie invariate)
1. Controllo riprodotto: V0W = R41 V0W (176 op, PF 1,38) e V0T = R41 V0T (150 op, PF 1,04), entro +-3% operazioni e +-0,03 PF (verifica che la TestVersion sia deterministica).
2. Variante UNICA e UTILIZZABILE = ingressi in comune con V0 (stessa direzione, entro 5 minuti) <= 30% E su W PF >= 1,20 con >= 100 operazioni E (se ha passata T) su T PF >= 1,15 con >= 50 operazioni e >= 0,75 x PF di V0T.
3. Si legge anche 'entro 1 ora' e il ritardo mediano (non decidono).
## Previsioni (giusta se p>=50% e avviene, o p<50% e non avviene)
- P1 V0W riproduce R41 (176 op / PF 1,38): 85%.
- P2 almeno una variante ha ingressi in comune <= 30% entro 5 minuti: 15%.
- P3 almeno una variante passa tutto il cancello 2: 8%.
- P4 tutte le varianti retest hanno MENO operazioni del controllo su W: 85%.
- P5 il PF delle retest su W e minore di quello del controllo (1,38): 55%.
- P6 R500E2W ha meno operazioni di R500W: 80%.
- P7 ingressi in comune entro 1 ora >= 90% per tutte le varianti: 85%.
Limiti: build di prova di Wim non uguale alla 9.5, 1 minuto gonfia i set veloci, un solo set, 26 mesi con indici in rialzo, T con il solo trigger 500. Nessuna soglia modificata, nessun consiglio su taglie.
