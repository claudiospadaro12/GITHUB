# FTMO 1 Step (perdita trailing + consistency 50%) contro iFunds: criteri e previsioni (26/12/2026, scritti PRIMA di eseguire)

**Domanda di Claudio:** fare una challenge FTMO 1 Step (con la 2 Step ancora in corso) e una iFunds: quale delle due conviene di piu al nostro caso. Nessun consiglio di acquisto: la scelta e sua.

## Regole ufficiali del 1 Step (lette 26/12 da `ftmo.com/en/trading-objectives/` e `/en/how-it-works/`, curl)
- Target 10% del capitale iniziale (solo Challenge); nessun target sul conto FTMO successivo (1 Step).
- Perdita giornaliera 3% dal saldo a mezzanotte CE(S)T, equity con flottante. (La pagina `how-it-works` riporta un esempio al 5%: contraddizione; vale la pagina `trading-objectives`, piu specifica; da confermare.)
- **Perdita massima 10%: limite TRAILING a fine giornata** = max(saldo piu alto a mezzanotte di un giorno precedente, capitale iniziale) - 10% del capitale iniziale; puo solo salire; si azzera del tutto al prelievo di un Reward con nuovo conto.
- **Consistency 50%** (ordini dal 12/10/2026): per passare la Challenge e per avere diritto a un Reward, il Best Day (giorno con piu profitto da operazioni chiuse) non deve superare il 50% del profitto totale; superarla NON e una violazione: si continua a operare finche rientra. Dopo un prelievo il profitto riparte da zero.
- Reward 90% sul conto FTMO; rimborso 100% della quota al primo prelievo. Taglie 1 Step: 10k, 25k, 50k, 100k, 200k (**niente 80k**: a parita di % del conto le simulazioni sono invariate, i lotti scalano). Solo conto Standard (nessuno Swing al 1 Step): sul conto FTMO (non in Challenge) valgono weekend/news dello Standard (flotta Friday-safe; filtro news non integrato).
- Prezzo per taglia: NON letto (non nelle pagine raggiunte).

## Metodo
- Stesse serie, stesse combinazioni del confronto 2 Step / iFunds (gambe LoryDaq, NasLory, DowCla, DowMax, ScalpTommy, Emily, YenZoe, Stefy fino a 6 per volta con profili PROP/MEDIO/ALTO x 11 profili Zoe/Artu = 121.473 varianti nel rialzo; nel calo senza LoryDaq e NasLory; JackTsla e ArtuTsla non inclusi, come nel confronto del 26/12), stesse partenze (primo giorno di dati di ogni mese: rialzo 13 partenze ott 2024-ott 2025, calo 6 partenze ott 2021-mar 2022 senza Nasdaq), stessi scenari di slippage (B medio, C stress), stessi moltiplicatori di rischio k = 0,5 / 0,75 / 1 / 1,5 / 2 / 3, orizzonte 365 giorni dalla partenza, della simulazione 2 Step / iFunds del 26/12 (`CONFRONTO_FTMO_IFUNDS_*`).
- 1 Step: Guardian giornaliero 2,8% (chiude tutto, perdita realizzata esatta), Guardian totale a 0,5% sopra il limite trailing (fermata = non superata), obiettivo 10% a fine giornata con Consistency <= 50% (best day su P&L giornaliero chiuso); dopo il passaggio il conto riparte da 80.000 (nuovo FTMO Account), poi prelievo mensile del 90% del profitto se la Consistency e rispettata (altrimenti si aspetta), con azzeramento di limite trailing e profitto totale dopo ogni prelievo.
- Quattro varianti della stessa simulazione per isolare l'effetto: S0 (limite statico, nessuna consistency = ipotesi vecchia), T (solo trailing), C (solo consistency), TC (entrambi = regola vera).
- iFunds: simulatore e risultati gia esistenti (`ifunds_sim_if.c`, DD 6/7/8/10% statico dal saldo iniziale, split 80/70/60/50%, nessun giornaliero, prelievo mensile); stesse partenze e orizzonte.
- Incassi in % del conto, lordi (prima di tasse, costo della quota, VPS). Costo: iFunds quota nota (Pro 25k $1.600, Expert 50k $3.000, Master 85k $5.000; circa 6% della taglia), FTMO 1 Step non letta.

## Regola di confronto (scritta prima)
- Ammessa robusta = come nel confronto del 26/12: rialzo violazioni <= 10% in B e <= 25% in C; calo violazioni <= 34% in B e in C. Fra le ammesse si ordina per incasso mediano a 365 giorni nel rialzo (B).
- Si riportano anche: tempo mediano per passare la Challenge e ritardo dovuto alla consistency (giorno di passaggio meno primo giorno con obiettivo raggiunto), quota di partenze che raggiungono l'obiettivo ma non passano entro l'orizzonte, versione "almeno un EA nostro da zero (Zoe o Artu)".
- Nessuna soglia modificata; nessun consiglio di taglie o di acquisto.

## Previsioni (probabilita che si verifichino)
- P1 (65%): nel rialzo B il numero di coppie (combinazione x k) ammesse robuste con TC e <= 70% di quelle con S0.
- P2 (55%): l'effetto del solo trailing (T) sull'incasso mediano del rialzo B (media sulle ammesse S0) e piu grande di quello della sola consistency (C).
- P3 (60%): per k >= 2 il tempo mediano per passare la Challenge con TC e almeno il 20% piu lungo che con S0.
- P4 (55%): nel calo le ammesse robuste con TC sono meno della meta di quelle con S0.
- P5 (60%): per la combinazione-scheletro DowCla MEDIO + DowMax PROP + ScalpTommy ALTO + YenZoe MEDIO + Artu 0,9% (k = 1) l'incasso mediano a 365 giorni nel rialzo B del 1 Step TC e piu alto di quello del 2 Step (15,7% del confronto del 26/12).
- P6 (70%): per la stessa combinazione (k = 1) iFunds-6% incassa piu del 1 Step TC nel rialzo B (29,8% contro il 1 Step).
- P7 (70%): nel calo le ammesse robuste di iFunds sono piu numerose di quelle del 1 Step TC.

## Limiti dichiarati
13 partenze nel rialzo (oro e indici USA in rialzo) e 6 nel calo (senza Nasdaq, oro fermo, sessione 2021-22): pochissimi episodi indipendenti; serie a livello giorno (Zoe/Artu con minimi sommati, prudente); slippage oro da 8-10 fill; il Best Day usa il P&L giornaliero chiuso della serie, non le operazioni; il prezzo del 1 Step non e noto, quindi nessun netto dopo costi per FTMO; weekend/news del conto FTMO Standard (filtro news) non modellati; split iFunds contraddittorio (T&C 50% fisso contro FAQ 50-80%): si riportano i valori della FAQ come nel confronto precedente.
