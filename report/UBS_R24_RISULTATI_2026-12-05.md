# UBS R24: i 18 set NOSTRI v2 nel tester (05/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR24_20261205_1025`, 36/36 passate valide (qualita 98%). Criteri e previsioni: `UBS_R24_CRITERI_2026-12-05.md`. Parser `backtest_pipeline/ubs_r24_parse.py`, dati `UBS_NOTTE/RISULTATI_R24_2026-12-05.csv`. DD = equity DD in USD / 80.000.

## Esito
- **Criterio 1 (DD max A/B fra 0,8x e 1,3x dell'obiettivo 3/6/10%): 18/18.** Rapporti 0,94-1,01 (K033 PROP 0,94, K035 MEDIO 0,94 / ALTO 0,97, il resto 0,96-1,01).
- **Criterio 2 (linearita DD/lotto +-15%): 36/36** (rapporto DD v2/v1 diviso fattore 0,97-1,01): i fattori di R23 erano giusti.
- **Criterio 4: PF entro +-10% di R23 in 36/36** (scarti < 1%); ordine DD PROP < MEDIO < ALTO in 6/6 famiglie.
- **Criterio 3 (peggior giorno chiuso <= 4% per PROP e MEDIO): 11/12 sulle finestre; fallisce K033 MEDIO finestra B: -4,14%.** ALTO: K033 -4,55% (A) e -6,96% (B), K035 -5,52% (B) superano ancora il 5% giornaliero FTMO; K064 -2,66%, K030 -2,65%, K015 -2,69%, K014 -3,80% ok.

## DD (% di 80.000, max fra le due finestre) e peggior giorno finestra B
| Set | PROP | MEDIO | ALTO | peggior giorno B (PROP/MEDIO/ALTO) |
|---|---|---|---|---|
| K014 Till H1 | 2,93 | 6,05 | 10,04 | -0,6 / -1,2 / -2,1 |
| K015 Till H4 | 2,90 | 5,81 | 9,99 | -0,6 / -1,1 / -2,0 |
| K030 Basa3 | 2,87 | 5,97 | 9,98 | -0,8 / -1,6 / -2,7 |
| K033 MT4A | 2,83 | 5,92 | 9,96 | -2,0 / -4,1 / **-7,0** |
| K035 MT5A | 2,88 | 5,66 | 9,66 | -1,6 / -3,2 / **-5,5** |
| K064 Strat4 H4 | 2,98 | 6,01 | 10,06 | -0,7 / -1,4 / -2,3 |
PF invariati (A 2013-15 / B 2020-26): K035 1,66/3,26, K033 2,42/3,78, K064 2,16/2,04, K030 1,28/1,96, K015 1,26/1,91, K014 1,51/2,07.

## Previsioni
P1 (>= 14/18) 55% -> **18/18 giusta**; P2 (>= 28/36) 70% -> 36/36 giusta; P3 (ALTO > 5% su K033 e K035 in B) 85% -> giusta; P4 (PF +-10% in >= 30/36) 85% -> 36/36 giusta; P5 (ordine 6/6) 90% -> giusta. 5/5.

## Lettura e limiti
- I set v2 hanno il DD voluto: PROP ~3%, MEDIO ~6%, ALTO ~10% del conto da 80.000 SU QUESTO PERCORSO (oro 2013-15 e 2020-26, 1 minuto, un set alla volta). Non e un limite garantito: il DD futuro puo essere piu alto; set diversi insieme sommano (tutti oro, stessa famiglia).
- **Giornaliero FTMO:** K033 e K035 non vanno usati in ALTO senza Guardian (peggior giorno -5,5 / -7,0%); K033 MEDIO sfiora il 4% (-4,14%): per FTMO meglio PROP o un altro set. K014/K015/K030/K064 stanno sotto il 4% anche in ALTO.
- Non provati: hard SL (= 0 nei set), venerdi/weekend (K064 10,6% operazioni nel weekend, K033 4,8%, K035 4,0%), tick reali con i nuovi lotti, flottante insieme. Set di Wim/community ottimizzati su 2012-2023: solo il 2025 e fuori campione. Nessun consiglio su taglie.
- Prossimi: nomi dei 6 set (Claudio), stessi 3 profili per G80482/G80480 (R19, serve `UBS_COMM_SET.zip`), hard SL e venerdi, correlazioni e challenge 80k col catalogo.
