# Incrocio EMA 9/21 dentro il box notturno: effetto sul prezzo (criteri e previsioni scritti PRIMA, 09/12/2026)

**Domanda di Claudio:** "misura l'incrocio media 9 e 21, che effetto da' al prezzo" (per un indicatore con avvisi dentro il box notturno).

**Definizioni**
- Box notturno = max/min dei minuti 00:00-05:59 CET (stesso box dei test MAX-MIN del 07/12). Orologio convertito in CET come in `maxmin_notte_corr.py` (FTMO: GMT+2/+3 con ora legale USA; Nasdaq/S&P HistData: ora NY).
- Barre M5 (e M15 come robustezza) ricostruite dall'M1; EMA 9 e EMA 21 sulle chiusure, ricalcolate ogni giorno da 00:00 (6 ore di riscaldamento).
- **Evento** = a una chiusura di barra la EMA9 incrocia la EMA21 (cambio di segno) con la chiusura **dentro** il box (MIN <= chiusura <= MAX) e dentro la finestra del mattino: oro e EURUSD 08:00-12:00 CET; Nasdaq, S&P, Dow 15:30-18:00 CET. Direzione dell'evento = direzione dell'incrocio (EMA9 sopra = rialzo).
- **Effetto** = (chiusura a +30 / +60 / +120 / +240 minuti - chiusura dell'evento) x direzione, diviso l'ATR(14) della stessa barra (unita ATR). Piu: **chi viene toccato per primo entro 240 minuti**: il bordo del box nella direzione dell'incrocio (rottura a favore), il bordo opposto, o nessuno.
- **Controllo:** tutte le altre barre della stessa finestra dentro il box (senza incrocio), con direzione = segno di EMA9-EMA21 in quel momento. Serve a capire se l'incrocio aggiunge qualcosa rispetto al semplice "EMA9 sopra/sotto EMA21".
- Mercati e dati: oro FTMO M1 2004-26 (riga a 00:00 con tickvol > 2000 scartata), EURUSD FTMO M1 2014-19, Nasdaq e S&P M1 2010-26 (ora NY), Dow FTMO M1 2020-26. Costi NON sottratti: si confronta l'effetto lordo con lo spread tipico in ATR.
- Statistica: media per GIORNO (piu incroci nello stesso giorno = una sola osservazione), t di Student sui giorni; meta' temporale 1 contro meta' 2.

**Cancello "effetto presente"** (tutte vere): sull'orizzonte 60 minuti la media in unita ATR e' > 0 con t >= 3 in ENTRAMBE le meta', **e** supera la media del controllo di almeno 0,05 ATR in entrambe, **e** la rottura a favore avviene piu spesso di quella contraria di almeno 5 punti percentuali in entrambe le meta'. Soglie non modificate dopo i numeri; i mercati sono 5 x 2 timeframe = 10 prove (nessuna correzione speciale: t >= 3 e' gia severo).

**Previsioni (prima dei numeri):** P1 media a 60 minuti entro +-0,05 ATR in tutti i mercati: 70%. P2 rottura a favore fra 45% e 55% dei casi con nessun bordo toccato nel 30-50%: 65%. P3 almeno un mercato supera il cancello: 8%. P4 l'incrocio ha segno opposto al controllo (leggera inversione) nella maggior parte dei mercati: 40%. P5 la media a 240 minuti e' piu grande in valore assoluto della media a 30 minuti (effetto di deriva del mercato, non dell'incrocio): 60%.

**Limiti dichiarati:** misura la direzione del prezzo, non una strategia con stop/target; nessun costo; l'EMA riparte ogni giorno (stessa regola per evento e controllo); Nasdaq/S&P con orologio NY e spread 0; il periodo 2023 dei CSV importati non e' usato in modo speciale.
