# UBS R91 - 35 set PETROLIO mai misurati, screening a 1 minuto - CRITERI E PREVISIONI (scritti PRIMA)
Richiesta di Claudio 22/12: "partiamo dal petrolio, bitcoin, aapl e senza simbolo" (cercare gambe scorrelate dall'oro). Questa e la riga del petrolio; Bitcoin, AAPL e i set senza simbolo seguono in righe separate (un tester alla volta).

## Cosa si misura
35 set distinti (impronta TF + Exit_stop + Exit_limit, un file per impronta, versione con piu parametri): youknowho_XTIUSD strat01-19 (13), XTIUSD DAILY (a-n, 8 distinti), SpotCrude Daily A/G/M (3), SpotCrude P006 A/G, ubs-xti-h1 di Ba Sa e Sergio (8), CrudeOil_Optimization, XTW07 H4. Esclusi perche gia misurati: XT207, XTO06, Oil14 V04, strat04, strat05 (R51/R55/R88). Elenco in `UBS_NOTTE/R91_ELENCO_2026-12-22.csv`.
Tutti cosi come consegnati (Risk=0, StartLots 0,1, ForceSymbol=USOIL, WTI di BCM), 1 minuto 2024.01.01-2026.11.13 (storico BCM del petrolio dal 2024-09), deposito 100.000. Grafico: D1 per i set Daily/SpotCrude, H4 per XTW07 e strat06/07/15/16, H1 per gli altri (H2/H8/H12 su H1: l'EA legge il TF dal set? NON verificato). `CrudeOil_Optimization` e quelli con ST1_Timeframe=0 senza nome chiaro: TF scelto da me (D1), incerto.

## Cancelli (screening: passare = candidato al tick, NON promozione)
G0 >= 50 operazioni (set D1 >= 20); G1 PF >= 1,20; G2 DD equity <= 10%; G3 PF senza i 3 migliori trade >= 1,05; G4 netto > 0 in almeno 2 degli anni solari 2024/2025/2026 (parziali). Il tick 2025-26, il rapporto tick/1 minuto >= 0,75, la durata e il weekend vanno in R92 sui sopravvissuti. Contatore: +35 prove petrolio (65 con R51/R55/R88).

## Previsioni (probabilita che sia vero)
P1 almeno 1 set passa G0-G3: 45%. P2 piu di 5 set passano: 10%. P3 la maggioranza dei set (> 17) ha PF < 1,20: 85%. P4 i set youknowho (scala stop 900) generano < 20 operazioni nella meta dei casi: 40%. P5 almeno 3 set non fanno operazioni (formato/TF/unita): 55%. P6 tra i passati il 2026 pesa piu del 50% del netto: 70%. P7 un set SpotCrude Daily passa: 25%.

## Limiti dichiarati
25 mesi di petrolio su BCM (un solo regime); 1 minuto non tick; set di terzi, in gran parte ottimizzati su storie diverse; 35 prove = piu falsi positivi (stesso contatore, soglie non abbassate); unita dei punti sul WTI di BCM non verificata per i set con stop 900; Friday-safe non verificato.
