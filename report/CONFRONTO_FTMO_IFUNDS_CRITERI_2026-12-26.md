# Confronto diretto FTMO (2 Step, 80k) contro iFunds (DD 6/7/8/10%): criteri e previsioni (26/12/2026, scritti PRIMA di eseguire)

Domanda di Claudio: a parita di EA, finestre e slippage, quale piattaforma da piu incasso a 12 mesi dall'acquisto, e con quale rischio di perdere il conto?

## Regole simulate (stesse serie e stesse combinazioni della fase 1 iFunds; ipotesi dichiarate)
- **FTMO 2 Step:** Fase 1 +10%, Fase 2 +5% (conti nuovi a 80.000 a ogni fase), perdita giornaliera 5% e totale 10% statica (soglie lette), Guardian a 4,7% giornaliero (chiude tutto, perdita di quel giorno = 4,7%), Guardian totale 9,5% = prova fermata; obiettivo contato sull'equity di fine giorno; nessun minimo di giorni simulato (FTMO ne chiede 4: ipotesi); funded: prelievo mensile di tutto il profitto sopra 80.000 con **split 80% (NON verificato qui: valore generale di FTMO, da confermare)**, stesse soglie. Costo del conto FTMO: NON noto dalle note (parametro F, riportato a parte come soglia di pareggio; quota rimborsata col primo payout: ipotesi non verificata). Violazione in qualunque fase = conto perso (nessun secondo tentativo).
- **iFunds:** come nella fase 1 (DD statico 6/7/8/10%, split 80/70/60/50%, nessun giornaliero, prelievo mensile, costo circa 6% della taglia).
- Orizzonte uguale: 365 giorni dall'acquisto (su FTMO comprende le due fasi: i giorni passati in challenge non producono payout). Partenze mensili come nella fase 1 (rialzo: 13, calo: 6, senza Nasdaq). Slippage B e C. Gambe UBS Friday-safe come nelle altre prove (vale per entrambe le piattaforme: su FTMO Standard il weekend si chiude, su iFunds non e vietato ma non e scritto).
- Moltiplicatore k in {0,5; 0,75; 1; 1,5; 2; 3} come prima.

## Cosa si confronta
(A) A PARITA DI COMBINAZIONE E k: la combinazione robusta di iFunds-6% (DowCla MEDIO + DowMax PROP + ScalpTommy ALTO + YenZoe MEDIO + Artu 0,9%, k 1,0) e quella di iFunds-10% (DowCla PROP + ScalpTommy ALTO + YenZoe MEDIO + Artu 0,9%, k 2,0) su FTMO e iFunds.
(B) LA MIGLIORE PER OGNI PIATTAFORMA con la stessa regola di robustezza: violazioni <= 10% nel rialzo (B) e <= 25% (C), e al massimo 2 su 6 nel calo (B e C); ordinamento = incasso mediano a 12 mesi dall'acquisto (in % di 80.000, dopo lo split).
Per ogni caso: probabilita di arrivare al primo incasso, giorni mediani al primo incasso, incasso mediano e medio a 12 mesi, violazioni.

## Previsioni
- P12: a parita di combinazione e k nel rialzo, l'incasso mediano a 12 mesi e piu alto su iFunds-6% che su FTMO 2 Step: 70%.
- P13: nel calo meno della meta delle partenze arriva al funded su FTMO (a parita di combinazione): 75%.
- P14: giorni mediani al primo incasso: iFunds < 45, FTMO > 120 (rialzo): 65%.
- P15: la migliore per FTMO usa un k piu alto di quella di iFunds-6%: 60%.
- P16: l'incasso mediano a 12 mesi della migliore per FTMO resta sotto quello della migliore per iFunds-10% (50% di split): 45%.
- P17: la differenza di incasso mediano fra le due piattaforme (migliori, rialzo B) e superiore al 15% di 80.000: 40%.

## Limiti dichiarati prima
Split FTMO e costi non verificati; DD statico dopo i prelievi e weekend iFunds non scritti; 13+6 partenze, un solo rialzo e un calo corto senza Nasdaq; gambe di Wim non incluse; nessun consiglio di acquisto.
