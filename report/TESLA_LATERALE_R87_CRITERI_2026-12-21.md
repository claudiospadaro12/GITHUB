# R87: i 3 EA Tesla nel laterale (2018), criteri e previsioni scritti PRIMA (21/12/2026)

## Perche questo test e non "un anno a prezzo piu alto"
Dai rendimenti annui D1 di TSLA (`ALLINEA_RENDIMENTI_ANNUI_MERCATI_2026-12-21.csv`): **l'unico anno laterale COMPLETO e il 2018 (+7,0%)**. 2019 (+35%), 2020, 2021, 2023, 2024, 2025 (+16%) sono rialzi; 2022 e ribasso; 2017 e 2026 sono parziali. Un laterale a prezzo piu alto non esiste nei dati.
Il blocco di R86 non era il prezzo ma una proprieta del simbolo: `TSLAS83_T` e un clone di `NASUSD_T` e ne eredita il livello minimo degli stop; a ~20 USD gli stop dei set stanno a 0,4-0,8 USD e il tester li rifiuta (`Invalid stops`, KiraTsla e ArtuTsla 0 operazioni). **TSLA su FTMO ha stops level 0** (specifiche lette il 15/12): azzerare il livello sul clone e piu fedele, non meno.

## Passi (due righe, un tester alla volta, principale BCM chiuso)
1. `RIGA_SYMBOL_STOPS` (script `ABTG_SymStops`, solo simbolo personalizzato, nessun ordine): porta a 0 stops level e freeze level di `TSLAS83_T`; esito in `Common\Files\ABTG_STOPS_FINE.txt` (`OK: stops_level = 0 freeze_level = 0`).
2. `RIGA_UBS_R87`: 6 passate = KiraTsla, ArtuTsla (H1), JackTsla (H4) MEDIO, versioni S e I, 2018, 1 minuto, deposito 80.000, set cosi come consegnati (`UBS_R86_SET.zip`, gia sul Desktop; override solo Risk=0 e simbolo). Versione giusta per stagione (data USA): S con ora legale USA (11/03-04/11/2018), I con ora solare.

## Cancelli (soglie di `ALLINEA_TEST_CRITERI_2026-12-21.md`, NON cambiate)
- G0: 6/6 valide, nessun ordine rifiutato per `Invalid stops` (controllo sul giornale), qualita >= 75%.
- G1 (coperta): >= 30 operazioni nel 2018 con la versione giusta per stagione. Meno = non giudicabile (non si aggiungono anni).
- G2 (regge): PF laterale 2018 >= 1,10 (per ogni EA coperto). Il PF ostile aggregato (ribasso 2022 + laterale 2018) si calcola dai report di R68 solo se si ha ancora lo zip; altrimenti si giudica il laterale da solo e lo si dichiara.
- Il PF non e confrontabile alla lettera con R68: spread proporzionale 0,0825% (non 13 punti fissi) e DD in dollari minuscolo (prezzo ~20): si giudica solo il PF.

## Previsioni (probabilita che l'evento avvenga)
- P1: le 6 passate producono >= 1 operazione ciascuna e 0 `Invalid stops` (livello azzerato funziona): 85%.
- P2: KiraTsla ha >= 30 operazioni (versione giusta): 55%.
- P3: ArtuTsla ha >= 30 operazioni: 65%.
- P4: JackTsla ha >= 30 operazioni: 10% (in R86, dove gli ordini non venivano rifiutati, ne ha fatte 21 fra S e I).
- P5: KiraTsla ha PF laterale < 1,10 (se coperto): 55% (nel ribasso 2022 era 0,82).
- P6: ArtuTsla ha PF laterale >= 1,10 (se coperto): 55%.
- P7: dopo R87 le celle Tesla "laterale" coperte salgono di almeno 2: 50%.
- P8: nessun EA Tesla cambia verdetto complessivo in "regge i tre regimi" con certezza (serve il ribasso aggregato): 70%.

## Limiti
2018 = un solo anno, un solo laterale (+7%), prezzo ~20 USD (split divisi a mano), storico Dukascopy solo sessione regolare, 1 minuto non tick, set di terzi, spread proporzionale assunto. Il laterale resta un'unica osservazione: anche se passa non e una prova di robustezza.
