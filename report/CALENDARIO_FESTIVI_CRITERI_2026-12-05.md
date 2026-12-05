# Controllo calendario dei festivi (FTMO Standard, oro): regole, convalida, limiti (05/12/2026)
**Perche:** la chiusura del venerdi (R25) non scatta nei giorni di festa: il mercato chiude in anticipo e la finestra delle 20:30/21:30 non viene raggiunta. Residui R25: GoldenCla 3, GoldenMax 3, GoldenTommy 5 (3-10/07/2014, Natale/Capodanno, Ringraziamento, Venerdi Santo 2024). La regola FTMO Standard e' 'nessuna posizione oltre le pause di mercato > 2 ore'.
## Misura (dati FTMO oro M1, 2022-01 -> 2026-11-18, `backtest_pipeline/gen_calendario_festivi.py`)
Giorni lun-gio con pausa > 2 h dopo l'ultima barra + venerdi con ultima barra prima delle 22:00: **49 osservati**. Pause tipiche: festivi USA 3,6 h (ultima barra 19:59-21:29 server), vigilia di Natale 20:44 -> 26/12, 31/12 23:49 -> 2/1, giovedi prima del Venerdi Santo 23:49 -> lunedi, venerdi dopo il Ringraziamento ultima barra 20:29-21:44.
## Regole (server FTMO = ora italiana + 1)
- **Azione alle 19:00** (ultima barra osservata piu presto 19:59): MLK, Presidents Day, Memorial Day, Juneteenth, Independence Day (con spostamento sabato->venerdi, domenica->lunedi), Labor Day, Thanksgiving, **venerdi dopo Thanksgiving**, vigilia di Natale (24/12 se giorno feriale).
- **Azione alle 21:30** (stessa ora del venerdi): 31/12 (1 gennaio chiuso) e giovedi prima del Venerdi Santo.
## Convalida contro i dati (regole scritte dopo aver visto la lista, quindi in campione)
47 giorni coperti su 49. **2 non coperti: 10 e 17/08/2022** (pausa di 2,1 h dopo le 23:00 = manutenzione, non prevedibile). 2 'falsi allarmi' (26-27/11/2026) solo perche i dati finiscono il 18/11. **Margine minimo fra l'azione e l'ultima barra: 59 minuti** (mediano 149).
## Limiti
- **Non e' un test del tester:** il guardiano e' un EA a parte; nel tester MT5 non si puo attaccare insieme a un set UBS. Si prova (a) con `InpSoloLog=true` dal vivo sul terminale FTMO e (b) con la prima festivita reale (24/12/2026 alle 19:00).
- Calendario 2026-27 **dedotto da regole**, non dall'elenco ufficiale FTMO: le date vanno confrontate con il calendario del broker; Juneteenth 2027 (sabato -> venerdi 18/06) e' un'ipotesi.
- Clock: il calendario e' in ora SERVER del terminale. Sul BCM (GMT+1 fisso) gli orari sarebbero diversi: non usare questo file sul BCM senza ricalcolo.
- Gli EA che si riaprono da soli (GoldenZoe, GoldenArtu) possono riaprire dopo la chiusura: il guardiano richiude ogni 5 secondi (costo di spread, richieste). Non modifica i loro ordini oltre la chiusura. Forex: righe TUTTI solo per 24/12, 31/12 e giovedi del Venerdi Santo (proxy conservativo, NON misurato sul forex).
- Mancano le chiusure improvvise (maintenance, gap di liquidita): non coperte.
