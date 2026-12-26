# iFunds, migliori combinazioni per DD massimo 6-10%: criteri e previsioni (26/12/2026, scritti PRIMA di eseguire)

Domanda di Claudio: iFunds non ha challenge ma ha un DD massimo totale scelto dal cliente tra 6% e 10% (il livello fissa lo split: 6%->80%, 7%->70%, 8%->60%, 10%->50% secondo la FAQ del 12/12, in attesa della lettura completa del sito). Quali sono le nostre migliori combinazioni (EA nostri e di Wim) a ogni livello?

## Regole simulate (ipotesi dichiarate, da correggere con lo zip di Claude Desktop)
- Conto instant funded di taglia 80.000 (le percentuali non dipendono dalla taglia; il costo del conto resta un parametro non ancora noto). DD massimo STATICO dal saldo iniziale: violazione se l'equity (flottante incluso) <= 80.000 x (1 - d), d in {6, 7, 8, 10}%. Nessun limite giornaliero (come da FAQ). Sensibilita severa (T&C 5.3): perdita massima dal massimo del saldo del giorno entro d.
- Payout: due politiche. W = a fine di ogni mese si preleva tutto il profitto sopra il saldo iniziale e il margine torna a d; K = nessun prelievo nei 12 mesi (conta solo l'accumulo). Il prelievo minimo e il blocco dopo il prelievo non sono ancora noti.
- Incassato dal cliente = split(d) x profitto prelevato (politica W). Costo del conto: non noto, riportato a parte come soglia di pareggio.
- Orizzonte 12 mesi, partenze mensili; violazione = conto perso, nessun reincasso successivo.
- Gambe: nostre (GoldenZoe, GoldenArtu, LoryDaq, NasLory, DowCla, DowMax, ScalpTommy, YenZoe, Emily, Stefy, JackTsla, ArtùTsla) con serie a livello di minuto (finestre 2024-26 in rialzo e 2021-22 in calo, vedi test 1 Step) piu quelle di Wim e della community (Gold Reaper, Gold Phantom, Goldbot/MaxBotOro, Daytrade Pro, GinoLeo/GTP, Gold Bundle) a livello di report del tester (profitti chiusi per giorno; il flottante NON e disponibile per questi: il DD del flottante e stimato solo dal DD di equity del report, quindi meno affidabile). Slippage: scenario B (media) e C (stress) del 26/12 per le gambe misurate.
- Profili PROP/MEDIO/ALTO gia provati, nessuna nuova taglia di lotti.

## Regola di scelta (scritta prima)
Per ogni d: ammessa = violazioni <= 10% delle partenze nella finestra in rialzo e <= 25% in quella in calo (scenario B); ordinamento = incasso mediano a 12 mesi (politica W, dopo lo split); poi violazioni piu basse. Riporto anche la versione severa (T&C 5.3) e lo stress C. Almeno una gamba nostra da zero in ogni combinazione (Zoe, Artu, ClauBigben, GoldichiClau; le ultime due solo se avremo serie al minuto).

## Previsioni
- P1: la combinazione migliore a d = 6% differisce da quella a d = 10% (diverso insieme di gambe, non solo i lotti): 70%.
- P2: l'incasso mediano a 12 mesi e piu alto a d = 7% o 8% che a d = 6% o 10%: 55%.
- P3: a d = 6% nessuna combinazione con piu del 10% di violazioni nel calo supera il filtro con ScalpTommy ALTO: 60%.
- P4: nella finestra in calo almeno una combinazione ammessa a d = 10% e violata nel 50% o piu delle partenze con lo stress C: 55%.
- P5: la politica K (nessun prelievo) rende il profilo piu veloce piu sicuro della W per d = 6%: 80%.
- P6: tra le prime tre a d = 10% c'e almeno una gamba di Wim: 60%.

## Limiti dichiarati
Gambe di Wim senza flottante al minuto; fee, prelievo minimo e regole post-prelievo sconosciuti finche non arriva la lettura; una finestra in rialzo e una piu corta in calo; nessun consiglio su taglie o acquisti.
