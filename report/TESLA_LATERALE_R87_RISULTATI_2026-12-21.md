# UBS R87 - RISULTATO: i 3 EA Tesla nel laterale 2018 (21/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR87_20261221_1328` (6/6 passate eseguite, 1 minuto, deposito 80.000, `TSLAS83_T` con stops level portato da 100 a 0 e freeze da 20 a 0; esito `STOPS_TSLA_20261221_132429`: `OK: stops_level = 0 freeze_level = 0`, 0 problemi). Parser `backtest_pipeline/ubs_r87_parse.py`. Criteri e previsioni scritti prima: `TESLA_LATERALE_R87_CRITERI_2026-12-21.md`. Qualita storico 79% in tutte.

| EA (2018, laterale +7%) | Versione per stagione | Op | PF | Netto (USD) | Solo S / solo I |
|---|---|---|---|---|---|
| KiraTsla (H1) | S con ora legale USA, I con ora solare | 48 | **1,70** | +355 | 1,71 / 1,73 |
| ArtuTsla (H1) | idem | 58 | **1,72** | +349 | 1,74 / 1,62 |
| JackTsla (H4) | idem | 46 | **0,81** | -110 | 0,78 / 1,22 |

Nessun `Invalid stops` nei giornali: il blocco di R86 era davvero il livello minimo degli stop del clone. I numeri in dollari sono minuscoli (prezzo ~20 USD, 100-150 azioni): si giudica solo il PF.

## Cancelli
- G0: 6/6 valide, 0 ordini rifiutati, qualita >= 75%: si.
- G1 (coperta, >= 30 operazioni): Kira 48, Artu 58, Jack 46: **tutti e tre coperti**.
- G2 (laterale >= 1,10): Kira si, Artu si, **Jack NO (0,81)**.
- Ostile aggregato (ribasso 2022 + laterale 2018): Artu sta fra 1,23 e 1,72 (il PF aggregato e compreso fra i due PF), quindi **regge**: primo EA Tesla con rialzo, ribasso e laterale tutti >= 1,10 (PF 1,49 / 1,23 / 1,72). Kira (0,82 e 1,70) e Jack (1,49 e 0,81) non si decidono senza i dati dei singoli trade del 2022 (zip R68 non piu disponibile): per la regola per cella restano NO (Kira ribasso, Jack laterale).

## Effetto sulle celle e sul tavolo di decisione
JackTsla, la gamba Tesla tenuta per ora (decisione del 16/12), **non regge il laterale 2018** (0,81 su 46 operazioni, dipende dalla versione: I 1,22 / S 0,78; la versione per stagione ha 46 operazioni e PF 0,81). ArtùTsla invece passa tutti e tre i regimi ma era caduta in R72 sul cancello dello spread reale (B 1,198, manca 0,002). Nessuna soglia cambiata, nessuna decisione presa: e un dato in piu per Claudio.

## Previsioni (8, 5 giuste)
P1 giusta (85%: 6 passate con operazioni, 0 `Invalid stops`), P2 giusta (Kira 48 >= 30, 55%), P3 giusta (Artu 58, 65%), **P4 sbagliata** (Jack 46 >= 30 previsto al 10%: in R86 ne aveva 21 con lo stesso set: differenza non spiegata, forse ordini rifiutati in parte per il livello degli stop; non verificato), **P5 sbagliata** (Kira PF laterale 1,70, previsto < 1,10 al 55%), P6 giusta (Artu 1,72 >= 1,10, 55%), P7 giusta (laterale coperto per 3 celle, almeno 2, 50%), **P8 sbagliata** (Artu cambia verdetto con certezza: l'aggregato e fra 1,23 e 1,72).

## Limiti
Un solo anno laterale (2018, +7%), prezzo ~20 USD con split divisi a mano, storico Dukascopy solo sessione regolare, qualita 79%, 1 minuto non tick, spread proporzionale assunto (0,0825%), set di terzi probabilmente in campione, 46-58 operazioni per EA (IC larghi). Tabella unica e PDF di Emiliano aggiornati. Contatore prove campagna +6.
