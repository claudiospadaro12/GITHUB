# Nasdaq swing breakout H1, famiglia NOSTRA (07/12/2026) - criteri, previsioni e risultato

**Perche:** Claudio (07/12): per le prop meglio un EA con struttura NOSTRA, non un set di terzi; "proviamo con NasLory" = cercare un equivalente nostro del Nasdaq H1 (NasLory = set di Wim). Specifica e codice scritti da noi (`backtest_runner/simulatore/nas_swing_h1.py`); NON e il motore di Wim: concetto generico (ordine stop oltre l'ultimo pivot H1 confermato), nessun .ex5 letto o ricostruito.

**Regola (fissata prima della corsa, nella conversazione; il documento e scritto subito dopo la prima corsa: dichiarato):** ordini stop oltre l'ultimo pivot H1 (forza s) ancora non rotto, scadenza 24 h; SL = ksl x ATR(14, H1); TP = R x SL; uscita a tempo 24 h (S1: ingressi solo 09:30-15:30 NY e chiusura 16:00 NY); long e short, una posizione alla volta; gap realistico; costo round-trip 0,02% del prezzo; NASUSD M1 2010-2026 (HistData, ora NY, spread 0).
**Griglia (36 celle, una sola corsa):** s in {8, 16, 27} x ksl in {1,0; 1,5; 2,5} x R in {1; 2} x sessione {tutte le ore, solo USA}. Contatore prove: 36.
**Cancelli (stessi della Factory, nessuna soglia abbassata):** IS 2010-2019 PF >= 1,25 con >= 300 operazioni; OOS 2020-2023 PF >= 1,15; costi x2 >= 1,10; anni positivi >= 60%; plateau; poi ingressi casuali (cancello duro per i sistemi a pattern, 95 percentile); HO 2024-2026 riportato, non scelto.
**Previsioni:** P1 almeno una cella passa IS+OOS 25%; P2 passa anche il controllo casuale 12%; P3 la sessione USA batte tutte le ore 55%; P4 PF IS mediano fra 0,9 e 1,1: 70%; P5 PF 2024-26 > 1,15 in almeno il 30% delle celle 50%.

## Risultato (`/tmp/nas_swing_h1_cm1.csv`, script e log nel repo)
- **0 celle su 36 passano il cancello IS** (PF netto IS 0,74-0,99, mediana 0,89; anche a COSTO ZERO IS 0,88-1,15, mediana 1,02, nessuna cella >= 1,25).
- OOS 2020-23 netto 0,92-1,24 (mediana 1,12); HO 2024-26 0,83-1,36 (mediana 0,95); 4 celle con OOS e HO >= 1,15 (a costo zero 10): tutte con pivot largo (s = 27) o stop ampio.
- Esempio (s 27, ksl 2,5, R 2, solo USA): PF per anno 2010 0,65 / 2011 1,47 / 2012 1,28 / 2013 0,60 / 2014 1,35 / 2015 1,03 / 2016 0,94 / 2017 0,82 / 2018 1,03 / 2019 0,92 / 2020 0,82 / 2021 0,84 / 2022 1,59 / 2023 2,36 / 2024 1,07 / 2025 1,75 / 2026 1,48: **il vantaggio c'e solo dal 2022 (e quasi solo nel 2025-26)**; fino al 2019 e a pareggio o negativo.
- **Verdetto: famiglia SCARTATA** (0/36 sul cancello IS; non si apre l'HO come prova). Previsioni: P1 SBAGLIATA (0 celle), P2 n/a, P3 SBAGLIATA (a costo zero e netto le celle USA non battono le 24 ore: IS medio 0,83 contro 0,94), P4 giusta (0,89 e un po sotto), P5 SBAGLIATA (PF 2024-26 > 1,15 in 3 celle su 36 = 8%).
- **Lettura:** stesso schema di NasLory (set di Wim: IS dichiarato 2020-23, edge visto solo in 2024-26): il vantaggio e di regime (Nasdaq in forte trend rialzista dopo il 2020), non un'edge stabile. Un EA nostro su questa famiglia entrerebbe nella flotta SENZA un passato che lo regga: coerente con le 0 candidate su IBS, momentum, gap fade e breakout D1 sul Nasdaq.

## Prossimi passi possibili (regola fissa 'si puo migliorare?')
Triage `ea_triage_routine` sulle celle migliori (adattatore da scrivere); altre famiglie nostre per il Nasdaq (non swing: compressione intraday, regime-filter da D1, mean reversion di fine giornata); oppure tenere NasLory (set di Wim, struttura variata dopo R39) come unico equivalente, con il limite dichiarato. Nessun consiglio su taglie.
