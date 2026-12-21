# Giorno peggiore della riga 4 insieme a JackTsla e ArtùTsla: criteri e previsioni scritti PRIMA (21/12/2026)

## Cosa e possibile misurare qui (e cosa no)
Riga 4 = Zoe 0,5% (v1.14 venerdi), Artu 0,9%, ClauBigben 0,5%, GoldichiClau 0,15% + GoldenEmily, YenZoe, DowCla MEDIO. Le serie giornaliere con flottante usate nei test precedenti (pickle) e i prezzi M1 di USDJPY, US30 e TSLA non sono piu nel container: il **flottante a minuto della flotta intera NON si puo rifare**. Si misura invece:
1. **Gambe UBS a lotti identici ai set FTMO** (Emily MEDIO R25 T12B, YenZoe MEDIO R27, DowCla MEDIO R29 F60, Jack e Artu MEDIO R68): profitti **chiusi** per giorno di chiusura, 2021-01..2026-11 (finestra comune), in % di 80.000.
2. **Le 4 gambe nostre (Zoe, Artu, ClauBigben, Goldichi)** non sono sommabili alla lettera (i loro report del tester non sono a rischio riga 4): si usa il **limite superiore per costruzione** = rischio per operazione (0,5 + 0,9 + 0,5 + 0,15 = 2,05% di 80.000, una posizione per gamba, slippage e gap esclusi).
3. Riferimento gia misurato con flottante: giorno peggiore della riga 4 (7 EA) = **4,04%** (`CHALLENGE_DD_COMBINAZIONI_2026-12-11.md`, 2020-26).

## Cancelli (invariati)
G1: giorno peggiore chiuso (gambe UBS + Jack + Artu) <= 3,5%. G2: limite superiore complessivo = peggior giorno UBS+Jack+Artu + 2,05% <= 4,7% (guardiano). Se G2 non passa NON significa che la flotta fallisce: e un tetto di costruzione, non una misura.

## Previsioni (probabilita che avvenga)
- P1: peggior giorno chiuso delle 3 gambe UBS della riga 4 <= 2,5%: 65%.
- P2: aggiungere Jack+Artu alza quel peggior giorno di meno di 0,5 punti: 70%.
- P3: G1 passato (<= 3,5%): 80%.
- P4: G2 passato (limite superiore <= 4,7%): 40%.
- P5: sovrapposizione: giorni con chiusure di almeno 3 delle 5 gambe UBS+Tesla >= 10% dei giorni con chiusure: 30%.

## Limiti
Chiuso non flottante; flottante dei Tesla gia noto solo come limite; giorno di calendario BCM (reset FTMO 00:00 server FTMO = +1 h: differenza possibile a cavallo); gambe nostre solo come tetto; stessa azione per Jack e Artu; periodi parzialmente diversi (R68 fino a dicembre 2026); set di terzi in campione.
