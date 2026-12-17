# UBS Optimizer 2.5, pilota di riproduzione YenZoe MEDIO (17/12/2026)

Prova da una combinazione nell'app (terminale `C:\MT5_BCM_Opt`, EA UBS 9.5 copiato in `Experts\WIM`, un agente locale, 14:48-14:50, durata 1 min 55 s). Form: USDJPY D1, lotto manuale 0,09, deposito 80.000, 2020-01-01..2026-11-01, 1 minuto OHLC, Virtual SL OFF (valore 1 dei nostri set = OFF nell'enum dell'app: 1 OFF, 2 STANDARD), un parametro ottimizzato `SetVSL_to_hardSL_sec_delay` 99-100 (MT5 rifiuta start = stop).

## Risultato (screenshot dell'app, tabella dei 2 passaggi)
Passaggio 99 e passaggio 100 IDENTICI: 131 operazioni, profitto 26.315,69, fattore di profitto 2,11, fattore di recupero 6,41, Sharpe 4,13, equity DD 4,05% (4.103,72 assoluto), guadagno atteso 200,88.

## Confronto con R27 (131 op, PF 2,10, +23.410,48)
Operazioni 131 = 131 (OK). PF 2,11 contro 2,10, differenza +0,01 (OK, cancello +-0,05). **Utile +12,4% (26.315,69 contro 23.410,48): FUORI dal cancello +-5%.** Il PF e il numero di operazioni coincidono: la strategia si riproduce; la differenza e solo in denaro. Cause da verificare (NON verificate): valuta del conto del terminale `MT5_BCM_Opt` (se USD invece di EUR il rapporto atteso e ~1,1-1,15, quello osservato 1,124), swap/commissioni non inclusi nella colonna 'Profitto'.
Previsioni (scritte prima): 1/3 (P1 'coincide entro i limiti' sbagliata per l'utile; P2 'PF app piu alto' 25% avvenuta = sbagliata; P3 'meno operazioni' non avvenuta = giusta).

## Letture
- Il Virtual SL: 1 = OFF nell'enum dell'app (lo conferma anche la riproduzione identica); tutti i set nostri hanno virtuale spento.
- L'app non ha un backtest singolo da .set: serve un'ottimizzazione di 1-2 passate; richiede start < stop.
- Contatore prove: nessuna ottimizzazione di set, solo controllo di strumento.

## Aggiornamento (17/12, risposta di Claudio: 'CONTO IN USD')
Il conto del terminale `MT5_BCM_Opt` e in **USD**, il nostro R27 sul principale BCM e in **EUR**. Il rapporto 26.315,69 / 23.410,48 = 1,124 e compatibile con il cambio EURUSD 2020-26 (medio circa 1,10-1,15; la conversione e fatta al cambio di ogni operazione, quindi non e un fattore unico: coincidenza plausibile, non verificata al centesimo). **Il cancello +-5% sull'utile era scritto confrontando importi in valute diverse: non e un confronto valido.** Verdetto: la strategia e riprodotta (131 operazioni identiche, PF 2,11 contro 2,10); l'utile in USD non e confrontabile direttamente con quello in EUR. Previsioni invariate come scritte (1/3). Per un confronto in denaro servirebbe lo stesso conto (EUR) o la conversione al cambio.
