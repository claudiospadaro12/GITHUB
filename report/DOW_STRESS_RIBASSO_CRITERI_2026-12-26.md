# Dow: gambe senza ribasso (DowCla, ScalpTommy, DowMax) - criteri e previsioni scritti PRIMA (26/12/2026)

**Domanda (Claudio, 26/12):** DowCla, ScalpTommy e DowMax non hanno un anno di ribasso (<= -10% annuo) nei dati 2020-26 (il 2022 e -9,0%, laterale). Che PF fanno quando il Dow cade davvero? Lo scarico Dukascopy `usa30idxusd` (M1 dal 30/09/2013) e in corso; i dati non sono ancora arrivati e questo file e scritto prima di leggerli.

## Definizione meccanica degli episodi di ribasso (fissata ora, non dopo)
- Si usano le chiusure giornaliere del Dow (da M1: ultimo prezzo prima della chiusura di ogni giorno). Episodio = dal massimo locale (massimo di chiusura senza nuovi massimi per le barre seguenti) al minimo successivo, se la caduta chiusura-chiusura e >= 10%; l'episodio finisce al minimo, piu 10 giorni di calendario per le operazioni ancora aperte.
- Finestre di verifica: tutti gli episodi che risultano dai dati 2013-26 (feed Dukascopy fino al 2019, `US30F_T` dal 2020), senza sceglierli a occhio. Un episodio vale per un EA se contiene operazioni.
- Un'operazione appartiene all'episodio se si APRE nella finestra.

## Prove da fare (dopo i controlli sui dati)
1. Import Dukascopy come simbolo personalizzato `DOWD_T` (clone di `U30USD_T`, UTC -> server BCM +1 h, spread = mediana del clone); verifica dell'orologio.
2. Per ciascuno dei tre EA, set MEDIO con venerdi e hard SL cosi come provati (ScalpTommy v2 = R63 MEDIO_F, DowCla = R29 MEDIO_F60 a StartLots 4, DowMax v2 = R95 MEDIO_F): 1 minuto su `DOWD_T` 2014-01 .. 2019-12 (finestra mai vista) e controllo su `US30F_T` 2020-01 .. 2026-11 per gli episodi 2020 e 2022.
3. Si classificano le operazioni per episodio e si confronta col resto (fuori episodio).

## Cancelli
- **G0 dati:** i controlli V1-V5 di `DUKA_INDICI_CRITERI_2026-12-26.md` sui Dow; piu correlazione dei rendimenti giornalieri >= 0,98 con `US30F_T` sul 2020-26. Se G0 fallisce, il test e non giudicabile.
- **G1 campione:** almeno 30 operazioni aperte negli episodi (somma) per EA; sotto 30 = non giudicabile (lo si dice, non si abbassa la soglia).
- **G2 PF negli episodi >= 1,10** (netto, costi del test).
- **G3 peggior giorno in episodio** (equity al minuto non disponibile: sui profitti chiusi) <= 3,5% di 80.000 per il profilo MEDIO.
- **G4 informativo:** PF fuori episodi, quota long/short, durata.
- Nessun cancello si modifica dopo i risultati; il periodo 2014-19 e fuori dall'ottimizzazione dei set (costruiti su 2020-23 dal fornitore e da noi): e il primo fuori campione vero per il Dow.

## Previsioni (prima dei dati)
- P1 Almeno un episodio >= 10% esiste nel Dow 2014-19 oltre a quelli 2020 e 2022: **90%**.
- P2 ScalpTommy: G2 passa: **50%**.
- P3 DowCla: G2 passa: **60%**.
- P4 DowMax (solo short): PF negli episodi maggiore del PF fuori episodi: **70%**.
- P5 ScalpTommy raggiunge 30 operazioni negli episodi: **85%**; DowCla: **50%**; DowMax: **60%**.
- P6 G0 (orologio e copertura Dukascopy Dow) passa del tutto: **55%**.
- P7 Almeno un EA su tre non passa G2: **60%**.

## Limiti dichiarati
1 minuto, nessuno slippage/gap, feed di un secondo fornitore (CFD, qualita non verificata), pochi episodi indipendenti (2-4), operazioni negli episodi spesso poche. Il risultato non promuove nulla: dice solo se il ribasso e un punto debole o no.

## ADDENDUM (scritto DOPO aver visto i dati giornalieri, dichiarato)
Dai dati giornalieri del Dow Dukascopy (`DOW_DUKA_GIORNALIERO_2026-12-26.csv`, chiusure UTC) con la definizione scritta sopra (caduta >= 10% su chiusure, dal massimo al minimo):
- Episodi: 19/05/2015-11/02/2016 (-14,5%), 26/01-23/03/2018 (-11,6%), **03/10-24/12/2018 (-19,0%)**, 12/02-23/03/2020 (-35,9%), 04/01-30/09/2022 (-21,6%), 04/12/2024-08/04/2025 (-17,2%), 10/02-27/03/2026 (-10,3%), 05/08-15/12/2026 (-12,5%).
- **Scoperta sulla qualita del feed, per mese:** barre al giorno ~830 (sessione di circa 13 ore) da maggio 2015 a marzo 2018, ~1.300 (23 ore) da maggio 2018 in poi e da gennaio 2014 ad aprile 2015. Quindi la regola per ANNO (V1-V3) taglia anche i mesi pieni del 2018 (maggio-dicembre). **Deviazione dichiarata: per il test uso la validita PER MESE (barre al giorno >= 85% della mediana dei mesi pieni, circa 1.100)**: entra il Q4 2018 (episodio -19,0%, dati pieni); restano fuori 2015-16 e gennaio-marzo 2018 (sessione di giorno). Gli altri due criteri (G1 >= 30 operazioni, G2 PF >= 1,10, G3 peggior giorno) invariati.
- Gli episodi 2020, 2022, 2025 e 2026 sono gia dentro i report a 1 minuto su `US30F_T` (R29 DowCla 2020-26, R63 ScalpTommy W1/W2, R95 DowMax): per loro NON serve nessun nuovo test, basta classificare le operazioni di quei report per episodio. **Il solo episodio davvero nuovo e il Q4 2018.**
- Conseguenza sulla tabella dei regimi: per il Dow il "ribasso" per anno solare non c'era (nessun anno <= -10%), ma per episodi ce ne sono 5 gia coperti dai report esistenti. Le celle "n/g" di DowCla, ScalpTommy e DowMax vanno rifatte per episodio.
