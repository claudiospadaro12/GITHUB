# Point Break (Bertacchi) in D1 - criteri e previsioni SCRITTI PRIMA del test (10/12/2026)
Regole dal corso: `POINT_BREAK_REGOLE_2026-12-10.md`. **Traduzione meccanica con lacune dichiarate (ipotesi mie, non del corso):** punta = pivot sulle CHIUSURE con k barre per lato (k 3 o 5); 'fuori dalle bande' = chiusura del pivot oltre Bollinger(37; 1,4); ruolo dello stocastico (5,3,3 lento) = filtro opzionale (K del pivot >= 80 per il short, <= 20 per il long); EMA200 non usata; buffer dello stop 0,25 ATR(14).

## Mercati e periodi
33 mercati D1 lunghi (`/tmp/claude-0/d1/`: 11 indici, energia, metalli, agricoli, treasury, cripto, indice dollaro; Yahoo, futures continui). IS = inizio-2014, OOS 2015-2022, HO 2023-2026 (letto UNA volta, non guida la scelta). Valutazione sull'insieme (pooled) di tutti i mercati, long e short simmetrici.

## Regole fisse
- Short: pivot-massimo sulle chiusure confermato dopo k barre, chiusura del pivot > banda alta, (filtro stocastico opzionale). Long speculare (serie speculare).
- Variante A 'montagna': L = minimo delle chiusure nelle k barre dopo la punta; ingresso = ordine stop sotto L, valido 10 barre, annullato se una chiusura supera la chiusura della punta.
- Variante B 'M' (doppio massimo): 2a punta entro 40 barre dalla prima (chiusura entro +-1 ATR dalla prima e >= banda centrale), L = minimo delle chiusure fra le due punte (valle >= 1 ATR sotto la 1a punta), ingresso = stop sotto L, valido 10 barre dalla conferma.
- Stop = massimo degli high dalla (prima) punta all'ingresso + 0,25 ATR. Target = banda centrale a barra precedente all'ingresso; se R/R < 1 il setup e' saltato. Uscita a tempo dopo 30 barre. Fill: gap = prezzo d'apertura; stop e target nella stessa barra = stop. Una posizione per mercato.
- Costi: round-trip 0,05% (cripto 0,2%) + finanziamento 3%/anno sui giorni tenuti; stress = costi doppi. R lordo e netto.
- 8 celle: {A, B} x k {3, 5} x stocastico {no, si}. Contatore prove: +8 (sulla storia della Factory, soglia sale: gia ~220).

## Cancelli (invariati, soglie non abbassate; `ea_factory/config/factory.json`)
PF netto IS >= 1,25; OOS >= 1,15; operazioni IS+OOS >= 200; anni positivi >= 60% (anni di calendario, pooled); costi x2 PF >= 1,10 (IS+OOS); controllo ingressi casuali = cancello DURO (sistema a pattern): 300 estrazioni con stesse distanze stop/target in ATR, stessa direzione e stessa numerosita', data casuale: rango >= 95; plateau (k+-1, buffer 0,1/0,5 ATR) >= 80% dei vicini con IS >= 1,15 e OOS >= 1,05, solo per le celle che passano il resto. Famiglia candidata = almeno 1 cella passa tutto. Regola 'scartata per PF -> triage' applicata solo se una cella ha PF IS >= 1,10 e n >= 200.

## Previsioni (probabilita' che si avverino)
P1 almeno una cella PF IS >= 1,25: 25%. P2 0 celle candidate: 85%. P3 il filtro stocastico alza il PF IS pooled di >= 0,05 (media sulle coppie): 30%. P4 PF lordo medio IS entro 0,95-1,10: 60%. P5 B (M) ha PF IS piu alto di A: 40%. P6 il rango casuale mediano delle 8 celle < 80: 65%. P7 almeno il 30% dei setup scartato per R/R < 1: 55%.
