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
