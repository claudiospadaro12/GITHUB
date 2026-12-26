# Confronto diretto FTMO 2 Step (80k) contro iFunds (26/12/2026)

Criteri e previsioni scritti prima: `CONFRONTO_FTMO_IFUNDS_CRITERI_2026-12-26.md`. Script `backtest_runner/simulatore/ftifunds_*`, dati `CONFRONTO_FTMO_IFUNDS_FTMO_ROBUSTE_DATI_2026-12-26.csv`. Stesse serie, stesse combinazioni (senza Nasdaq), stesso slippage e stesso orizzonte di 365 giorni dall'acquisto della fase 1 iFunds; incassi in % del conto, dopo lo split (FTMO 80% **assunto**, iFunds 80/70/60/50% per DD 6/7/8/10%), **prima dei costi**. Rialzo = 13 partenze, calo = 6 partenze; B = slippage medio, C = stress.

## (A) A parita di combinazione e di lotti
Combinazione di iFunds-6%: DowCla MEDIO + DowMax PROP + ScalpTommy ALTO + YenZoe MEDIO + Artu 0,9%, k = 1,0.
| Scenario | FTMO: arriva al funded | FTMO: primo incasso (giorno) | FTMO: incasso mediano 12 mesi | iFunds DD 6%: incasso mediano 12 mesi | Violazioni FTMO / iFunds |
|---|---|---|---|---|---|
| Rialzo B | 100% | 179 | 15,7% | 29,8% | 0 / 0 |
| Rialzo C | 100% | 182 | 12,7% | 26,4% | 0 / 0 |
| Calo B | 83% | 332 | 0,2% | 13,4% | 0 / 0 |
| Calo C | 0% | n/d | 0,0% | 8,1% | 0 / 0 |
Perche: su FTMO le due fasi (+10% e poi +5%) con quei lotti richiedono circa 6 mesi e il primo incasso arriva solo dopo; in 12 mesi restano pochi mesi di prelievi. iFunds incassa dal primo mese.
Combinazione di iFunds-10% (DowCla PROP + ScalpTommy ALTO + YenZoe MEDIO + Artu 0,9%), k = 2,0: **FTMO rialzo 39,4% (C 31,4%) contro iFunds 34,1% (C 29,0%)**, perche con lotti piu alti FTMO arriva al funded in 103 giorni e paga l'80% contro il 50%; ma FTMO ha 8% di violazioni nel rialzo e 33-100% nel calo contro lo 0% di iFunds.

## (B) La migliore per ogni piattaforma con la stessa regola di robustezza
| Piattaforma | Combinazione | k | Rialzo B / C | Calo B / C | Primo incasso (rialzo) |
|---|---|---|---|---|---|
| FTMO 2 Step | DowCla MEDIO + DowMax ALTO + ScalpTommy PROP + YenZoe PROP + Zoe 0,5% | 3,0 | 35,8 / 30,3% | 0,0 / 0,0% (funded 50%) | giorno 105 |
| FTMO 2 Step | DowCla MEDIO + DowMax PROP + ScalpTommy ALTO + YenZoe MEDIO + Zoe 0,9% | 1,5 | 34,5 / 28,8% | 1,1 / 0,0% (funded 67%) | giorno 119 |
| iFunds DD 6% | come sopra (fase 1) | 1,0 | 29,8 / 26,4% | 13,4 / 8,1% | primo mese (non misurato, per costruzione) |
| iFunds DD 8% | DowCla PROP + ScalpTommy ALTO + YenZoe MEDIO + Artu 0,9% | 1,5 | 30,7 / 26,1% | 15,5 / 9,7% | idem |
| iFunds DD 10% | stessa | 2,0 | 34,1 / 29,0% | 17,2 / 10,7% | idem |
**Nel rialzo la migliore FTMO e iFunds-10% sono alla pari (35,8 contro 34,1%); nel calo FTMO incassa quasi niente (0-1%) mentre iFunds incassa 8-17%.** Ragione: su FTMO nel calo si arriva al funded ma tardi e con pochi mesi utili; iFunds paga dal primo mese e il DD statico piu stretto non impedisce di incassare le prime gambe.

## Costi (non inclusi sopra)
iFunds: circa 6% della taglia (Expert 50k = 3.000 dollari, Master 85k = 5.000), da pagare subito; FTMO: quota della challenge NON nota dalle note (la Black Friday e arrivata a 55 euro per una taglia piccola; l'80k a prezzo pieno non lo so), rimborsata col primo payout secondo la regola generale di FTMO (non verificato qui). **Pareggio (rialzo):** netto iFunds-10% = 34,1 - 6 = 28,1% del conto; netto FTMO = 35,8 - F. FTMO conviene nel rialzo se la sua quota netta F e inferiore a circa 7,7% della taglia (6 + 1,7): con una quota FTMO normale, molto sotto, FTMO resta avanti di qualche punto. **Calo:** iFunds-10% netto 17,2 - 6 = 11,2% contro FTMO 0-1% meno F: iFunds avanti in ogni caso.

## Previsioni (scritte prima)
P12 (a parita di combinazione iFunds-6% incassa piu di FTMO nel rialzo, 70%): giusta (29,8 contro 15,7%). P13 (nel calo meno della meta arriva al funded su FTMO, 75%): SBAGLIATA in B (83% arriva al funded, ma 0% in C). P14 (primo incasso iFunds < 45 giorni, FTMO > 120, 65%): giusta con riserva (FTMO 179 giorni; il primo incasso di iFunds e a fine del primo mese per costruzione, non misurato). P15 (la migliore FTMO usa un k piu alto, 60%): giusta (3,0 e 1,5 contro 1,0). P16 (la migliore FTMO sotto la migliore iFunds-10%, 45%): giusta perche non e successo (FTMO 35,8 contro 34,1%). P17 (distanza oltre il 15% di 80.000 fra le migliori, 40%): giusta perche non e successo (1,7 punti). Totale 5 giuste, 1 sbagliata.

## Limiti
Split FTMO 80% assunto e non verificato; quota FTMO non nota; nessun minimo di giorni di trading e nessuna regola del miglior giorno; FTMO funded con weekend chiusi (gia vero per le nostre serie Friday-safe); partenze 13 e 6 (campione molto piccolo, finestre non indipendenti); obiettivo FTMO contato sull'equity di fine giorno; un solo calo corto senza Nasdaq; gambe di Wim assenti; DD dopo prelievo su iFunds non scritto. Nessun consiglio di acquisto.
