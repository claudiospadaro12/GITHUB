# Petrolio: controllo con ingressi casuali con il modello del manuale UBS (26/12/2026)

Criteri e previsioni scritti prima: ADDENDUM 2 di `PETROLIO_NULL_CRITERI_2026-12-26.md`. Script `backtest_runner/simulatore/oil_null3.py` (+ `oil_sim2.c`), dati `UBS_NOTTE/PETROLIO_NULL_V3_DATI_2026-12-26.csv`, manuale `ultimate-breakout-manual_3.pdf` (sezioni 8 e 16-22; non nel repo, e di Wim).

## 1. Cosa dice il manuale (e cosa correggeva)
- Le distanze (stop, target, trailing, TrailTP) sono in **pip**, moltiplicate per un fattore: `ATR corrente / ATRDefault` se `ATRDefault` > 0, altrimenti `prezzo corrente / DefaultValue`. La mia ipotesi precedente (percentuale dell'ATR) era sbagliata.
- **TrailTP** "non fa correre i vincenti: sposta il take profit verso il prezzo quando il trade va contro", a `size` dal prezzo, una volta che la perdita ha superato `Start`: esce per un piccolo rimbalzo. Era il modello T1/T2 che avevo ipotizzato dal caso Emily.
- Verifica pip = 0,01 USD (controllo S1, scritto prima): perdita massima reale / distanza di stop del modello **P19 0,99 e P35 1,12**, dentro 0,85-1,15: confermato.

## 2. Fedelta del modello (FD: PF entro +-0,30 e correlazione >= 0,50), tutti i blocchi, nessuna calibrazione
| set | n | PF tester | PF modello | correlazione | durata mediana modello / reale | FD |
|---|---|---|---|---|---|---|
| P19 | 752 | 1,32 | 1,48 | 0,62 | 61 / 71 min | **si** |
| P20 (fattore ATR) | 1.707 | 1,30 | 1,66 | 0,35 | 8 / 16 | no |
| P21 (fattore ATR) | 1.321 | 1,40 | 1,74 | 0,33 | 24 / 39 | no |
| P24 | 1.384 | 1,41 | 1,54 | 0,63 | 259 / 343 | **si** |
| P35 | 485 | 1,30 | 1,37 | 0,73 | 1.436 / 2.038 | **si** |
| X2 (fattore ATR) | 1.723 | 1,41 | 1,84 | 0,38 | 31 / 36 | no |
Le durate adesso coincidono (nel primo modello P21 era 1.093 minuti contro 51). FD passa per **3 set su 6, i tre con fattore sul prezzo**; i tre con fattore ATR restano sotto: probabile definizione diversa dell'ATR corrente (io uso la media semplice di massimo-minimo dei D1 precedenti), non verificata. Sono eseguibili (soglia >= 3).

## 3. Controlli casuali (300 estrazioni, ingresso a mercato, stesse uscite e stesso spread)
| set | PF modello | N1 giorno+verso casuali: media / 95 perc. / rango | N2 solo verso casuale: media / 95 perc. / rango |
|---|---|---|---|
| **P19** | 1,48 | 0,80 / 0,94 / **100%** | 0,85 / 0,98 / **100%** |
| **P24** | 1,54 | 0,89 / 1,01 / **100%** | 0,90 / 1,00 / **100%** |
| **P35** | 1,37 | 0,96 / 1,15 / **100%** | 0,95 / 1,11 / **100%** |
| P20 (no FD) | 1,66 | 0,60 / 0,68 / 100% | 0,68 / 0,76 / 100% |
| P21 (no FD) | 1,74 | 0,69 / 0,79 / 100% | 0,72 / 0,81 / 100% |
| X2 (no FD) | 1,84 | 0,72 / 0,80 / 100% | 0,72 / 0,79 / 100% |

## 4. Verdetto (alla lettera)
**P19, P24 e P35 superano il cancello C3: il loro PF sugli ingressi reali sta sopra il 95 percentile sia di N1 che di N2 (nessuna estrazione su 300 lo raggiunge).** Gli altri tre hanno lo stesso esito ma senza fedelta: informativo. Il primo giro (P35 rango 92%) era viziato dal modello sbagliato delle uscite.
- Margine: il PF casuale medio e 0,6-0,96 (il costo dello spread consuma), contro 1,37-1,54 sugli ingressi reali. Il modello sovrastima leggermente il tester (1,48 contro 1,32, 1,54 contro 1,41, 1,37 contro 1,30): il margine resta ampio.
- **Cosa dimostra:** con le stesse uscite, entrare nei punti e nel verso scelti dal set batte entrare a caso alla stessa ora. **Cosa non dimostra:** (1) N2 e debole: i set entrano nell'istante di una rottura, quindi il verso della rottura batte un verso casuale quasi per costruzione; (2) un ingresso casuale a mercato non e un ordine stop su un livello: manca un controllo con "rotture casuali"; (3) tutto sul feed Dukascopy con la regola dell'orologio scattata in R111, spread fisso, nessuno slippage, 1 minuto, ATR approssimato.

## 5. Previsioni (scritte prima)
P12 FD >= 4 set su 6 65%: no, 3 (sbagliata). P13 almeno un set supera C3 45%: si, 3 set (sbagliata). P14 P35 supera C3 35%: si (sbagliata). P15 correlazione media >= 0,60 55%: 0,51 (sbagliata). **0 giuste su 4.**

## 6. Cosa cambia
- Il vantaggio dei set sul petrolio non e fortuna come risultato (bootstrap) **e non e un artefatto dell'ingresso a mercato casuale** (questo controllo) per P19, P24, P35. Resta il problema del costo (R111/bootstrap: P24 e P35 i piu robusti) e della regola dell'orologio. **P24 e P35 sono ora i due candidati migliori del petrolio, ma nessun set e promosso ne in categoria B (decisione di Claudio).**
- Strade possibili: definizione dell'ATR giusta per fare valere il test anche su P20, P21, X2; R112 Friday-safe + hard SL (P24: 107 posizioni nel weekend, P35: 122); spread reale di USOIL sul BCM; EA nostro sul petrolio con i prezzi M1.
