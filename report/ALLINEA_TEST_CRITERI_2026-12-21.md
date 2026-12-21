# Allineamento dei test degli EA per regime di mercato: criteri e previsioni (21/12/2026)

Scritto PRIMA di leggere qualunque PF per anno dei report esistenti. Obiettivo (Claudio, 21/12): avere per ogni EA della classifica PF e drawdown misurati sugli stessi tipi di anno (rialzo, ribasso, laterale), cosi' da renderli paragonabili. Soglie dei cancelli = quelle gia' usate (R20, R25, R37); nessuna soglia nuova piu' morbida.

## 1. Regola dei regimi (per mercato, fissata ora)
- **Regime di un anno solare** = rendimento del simbolo effettivamente testato (ForceSymbol del tester) dalla chiusura dell'ultimo giorno dell'anno precedente a quella dell'ultimo giorno dell'anno: **rialzo >= +10%**, **ribasso <= -10%**, **laterale** fra -10% e +10%.
- La classificazione si calcola meccanicamente dai prezzi, non dai PF. Se contraddice le etichette informali usate finora (2013 e 2015 ribasso, 2018 e 2022 laterale, 2020 e 2025 rialzo, 2021 calo) **vince la regola**; la discrepanza si dichiara. Anni borderline (entro 2 punti dalla soglia) vengono segnalati.
- Tabella dei rendimenti annui: da calcolare da una lettura D1 dei simboli sul PC (riga di sola lettura, da preparare insieme alla riga dei buchi); fino ad allora nessuna cella viene assegnata a un regime.
- Anno parziale (primo/ultimo): non classificato ne contato come anno positivo/negativo; le sue operazioni entrano solo nella finestra comune.

## 2. Che cosa si misura per ogni EA
Per ogni coppia (EA, anno solare) dai report del tester (modello 1 minuto): numero di operazioni, netto, PF netto (somma dei profitti / somma delle perdite delle operazioni chiuse nell'anno), DD sul saldo chiuso dell'anno (non flottante), peso del miglior trade. Poi per regime: PF aggregato (profitti e perdite dei tre/due/... anni sommati), n operazioni, anni positivi, DD chiuso dell'anno peggiore.
- **Versione standard dell'EA**: la consegnata (MEDIO con chiusura del venerdi; per i nostri da zero la versione con venerdi; per i set UBS il file `_F`). Se esiste solo MEDIO_H o N (senza venerdi) la cella e' marcata `senza-venerdi`.
- **Finestra comune**: 2020-01 -> 2026-11 per tutti (dove esiste storico) + tick reali 2025-01 -> 2026-11-13.
- **Modello**: 1 minuto OHLC per la storia lunga; tick per il 2025-26; deposito e lotti dei report (set a lotto fisso: PF per anno indipendente dal deposito; set a lotto scalante: cella marcata `lotto-scalante`).
- Costi: quelli del tester BCM (spread del clone, commissioni, swap). Oro 2004-2014: lo swap di oggi su prezzi vecchi e' illeggibile, si ripesa con swap 5,5% annuo del nozionale come nei referti precedenti (dichiarato).

## 3. Quando una cella e' "coperta"
Una cella (EA, regime) e' coperta se esiste almeno **1 anno completo di quel regime** con almeno **30 operazioni** nel regime aggregato, sul modello 1 minuto e con la versione standard. Altrimenti: `non coperta` e va in lista dei buchi. Una cella con < 30 operazioni e' `non giudicabile` (non si riempie con test aggiuntivi inutili: o si trovano anni in piu' del regime o si dichiara).

## 4. Cancelli di lettura per regime (gli stessi di R20/R25/R37, non allentati)
- Regge un regime ostile: PF aggregato (ribasso e laterale insieme) >= 1,10 con >= 30 operazioni.
- Anni positivi: >= 5 su 7 (o >= 70% degli anni testati se meno di 7).
- DD chiuso dell'anno peggiore entro 0,7-1,3 volte l'obiettivo del profilo (3 / 6 / 10% su 80.000).
- Esiti per EA: **REGGE I TRE REGIMI** (tutti e tre coperti, ostili >= 1,10), **DIPENDE DAL RIALZO** (ostili < 1,10 o non giudicabili), **NON GIUDICABILE** (celle non coperte).
- Non e' una promozione: un EA che gia' passava i cancelli di round resta com'e'; questa e' una tabella di confronto.

## 5. Piano
1. (questo passo) Riga di SOLA LETTURA `report/RIGA_RACCOGLI_ALLINEAMENTO.txt`: copia i report .htm dei round R20, R25, R27, R29, R33, R37, R38, R44, R45, R46, R49, R58, R63, R67, R68, R70, R72 e degli zip dei nostri da zero (GoldenArtu, Ichimoku/GoldichiClau, EAF_RUN Factory/ClauBigben/GoldenZoe, Easy Trend) in uno o piu' zip `ALLINEA_REPORT_<data>_P<n>.zip` + elenco.
2. Io: parser delle operazioni per anno dai report, tabella (EA x anno), tabella dei buchi per regime.
3. Riga di sola lettura dei rendimenti annui dei simboli (D1) -> classificazione dei regimi.
4. Una riga unica di test per i soli buchi (R86 o numero libero), criteri gia' sopra; poi tabella completa e aggiornamento del PDF.

## 6. Previsioni (scritte prima)
- P1: per almeno l'85% degli EA misurati il PF nel rialzo e' maggiore del PF nei regimi ostili: **90%**.
- P2: almeno il 50% dei set oro (su motore commerciale) con regimi coperti ha ostili >= 1,10: **60%**.
- P3: GoldichiClau ha ostili < 1,10: **65%**.
- P4: GoldenZoe ha ostili >= 1,10 (Python IS 2004-14 1,26 con venerdi): **55%**.
- P5: DowCla nel 2022 (ribasso del Dow) ha PF >= 1,0: **55%**.
- P6: nessun EA misurato ha tutte e tre le celle coperte senza almeno un test nuovo (per i Tesla, il laterale): **70%**.
- P7: piu' del 25% delle celle (EA x regime) non e' coperto dai report esistenti: **70%**.
- P8: i test nuovi per i soli buchi sono <= 150 passate: **60%**.
- P9: dopo l'allineamento almeno 1 EA della classifica cambia posizione di almeno 3 posti: **65%**.

## 7. Limiti dichiarati
Set di terzi in campione; un solo feed e un solo modello per la storia lunga; il PF per anno su 20-80 operazioni e' rumoroso (si legge per regime, non per singolo anno); i lotti scalanti (alcuni set) cambiano la scala del DD fra gli anni; il Nasdaq 2013-15 usa un set in punti non scalato al prezzo e uno spread fisso 1,80; il Dow ha solo 2020-26 (nativo 2024); il Nikkei solo 2019-26 (EXT, solo relativo).
