# Confronto bundle community oro H1 (10 set, R3) contro i nostri EA, challenge 80k a parita di drawdown (02/12/2026)
**Metodo (scritto prima dei numeri):** finestra 2025-01-01..2026-11-01 (tick reali per i set del bundle, R3; operazioni chiuse dei nostri EA dai loro report/simulatori). Ogni serie e scalata linearmente (lotti/rischio) perche il suo DD massimo sul saldo CHIUSO sia 4.000 EUR (5% di 80.000). Challenge FTMO 2-step (+10% / +5%, giornaliero 5%, totale 10% statico), 26 partenze lunedi gen-giu 2025 (con 17+ mesi di dati davanti). **Limite grosso:** DD sul saldo chiuso, non flottante (il flottante dei set non e nei report per giorno); una sola finestra con oro in forte rialzo. Script `confronto_bundle_oro.py`, dati `CONFRONTO_BUNDLE_ORO_2026-12-02.csv`.
| Set | Operazioni | Complete su 26 | Fallite | Giorni (mediana, solo complete) |
|---|---|---|---|---|
| G80388 | 195 | 26 | 0 | **77** |
| G80381 | 196 | 26 | 0 | 90 |
| G80482 | 187 | 26 | 0 | 99 |
| G80480 | 245 | 26 | 0 | 100 |
| G50601 | 214 | 26 | 0 | 255 |
| G50455 | 227 | 26 | 0 | 285 |
| G50449 | 235 | 20 | 0 | 428 |
| G80449 | 220 | 16 | 0 | 491 |
| G50482 | 183 | 5 | 0 | 556 |
| G50561 | 163 | 8 | 0 | 587 |
| **Bundle (10 set insieme)** | 2.065 | 26 | 0 | **97** |
| GoldenZoe | 22 mesi | 26 | 0 | 301 |
| GoldenArtu | 346 giorni-operazione | 26 | 0 | 543 |
| GBPUSD_H | 196 | 0 | 0 | non completa |
| GoldJack (Wim) | 31 | 10 | 0 | 308 |
| Dow g (Wim) | 127 | 2 | 0 | 569 |
| **Nostri 3 (Zoe+Artu+GBPUSD_H)** | | 16 | 0 | 340 |
| **Nostri 5 (+ Dow g + GoldJack)** | | 26 | 0 | **235** |
**Correlazioni settimanali (bundle contro i nostri):** Zoe 0,16, Artu 0,21, GoldJack 0,12, Dow g -0,04, GBPUSD_H 0,02; fra i 10 set del bundle in media 0,55 (una famiglia, 4 serie G80 piu rapide e 6 piu lente).
**Lettura:** a parita di drawdown i quattro G80xxx completano la challenge in 77-100 giorni, gli altri set e i nostri EA in 250-590: il bundle e circa 2,4 volte piu veloce dei nostri 5 insieme. Non e un confronto alla pari: (1) il DD e sul chiuso, il flottante dei set H1 puo essere piu alto; (2) tutti i set e i nostri sono misurati nel rialzo 2025-26 dell'oro (i nostri 'nostri' test su 12 anni mostrano molta piu fragilita, per i G50xxx il 2018-19 e negativo); (3) i set del bundle sono 10 versioni della stessa strategia (corr. 0,55) e di terzi: in prop FTMO 'strategia unica' e set condivisi da molti utenti (rischio sovrapposizione, ban 'lotteria' di Wim); (4) per il bundle abbiamo il solo tick 2025-26 e il 2004-19 a 1 minuto (PF 1,2-2,1, rapporto col dichiarato 0,66), nessuna prova prima di allora a tick. Nessun consiglio su taglie.
