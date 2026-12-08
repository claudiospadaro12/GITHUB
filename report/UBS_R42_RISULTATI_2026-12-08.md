# UBS R42, risultato (08/12/2026): motore UBS 9.99 contro 9.5
Zip `ANNO_ORO_GRADINI_UBSR42_20261208_2053` (71 file). 4/4 passate valide, XAUUSD/USDJPY/US30F_T a 1 minuto 2020-01..2026-11, deposito 80000, qualita 98-99%. Criteri e previsioni scritti prima: `UBS_R42_CRITERI_2026-12-08.md` (parita: operazioni +-3%, PF +-0,05, Dow +-0,10).

| Passata | Motore | Operazioni | PF | Netto | DD equity | Riferimento |
|---|---|---|---|---|---|---|
| YenZoe MEDIO (controllo) | 9.5 | 131 | 2,10 | +23.410,48 | 3.788 (3,82%) | R27: 131 / 2,10 |
| YenZoe MEDIO | **9.99** | 131 | 2,10 | +23.410,48 | 3.788 (3,82%) | identico alla 9.5 al centesimo |
| GoldenEmily MEDIO_F | **9.99** | 704 | 2,00 | +49.395,54 | 3.883 (4,77%) | R25: 704 / 2,00 / +49.396 |
| DowCla MEDIO_F60 | **9.99** | 295 | 2,76 | +26.510,28 | 5.435 (6,32%) | R29: 295 / 2,76 / +26.510 |

- **Parita completa: tutti i cancelli passati.** Le tre gambe sulla 9.99 coincidono con i risultati della 9.5 (stesse operazioni, stesso PF, stesso netto al centesimo). Il controllo sulla 9.5 riproduce R27.
- Il giornale dice `License found! EA starting up` anche nel tester.
- Previsioni: P1 SI, P2 SI, P3 SI, P4 SI, P5 SI (le tre gambe passano), P6 NO (nessuna gamba ha piu operazioni). 5/6.
- **Cosa dimostra:** nel tester BCM (1 minuto, 2020-26) i nostri set V9.0 danno gli stessi risultati sulla 9.99 e sulla 9.5, quindi il motore del terminale FTMO non cambia i risultati per questi tre set.
- **Cosa NON dimostra:** funzioni nuove della 9.99 (prop settings, randomizzazione, group closing) non provate; comportamento sul feed FTMO (simbolo e contratto di `US30.cash`, tick size USDJPY) non provato; licenza (attivazioni per conto) non verificata. Il file 9.99 usato ha SHA256 `BCD23C089B33B0C46F34B01713060D2702E265FD6CFE389B607C3BCF08193463`, uguale a quello del terminale FTMO.
