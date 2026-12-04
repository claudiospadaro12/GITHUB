# UBS R19 — RISULTATI: varianti NOSTRE di G80388, G80482, G80480 (04/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR19_20261203_2355` (2 parti byte-split, 42/42 passate valide). A = 1 minuto 2004-2019 (0,10 lotti, 100.000), B = tick reali 2025-26. Parser `backtest_pipeline/ubs_r19_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R19_2026-12-04.csv`. Criteri scritti prima: `UBS_R19_CRITERI_2026-12-03.md`.

**Controlli = R3 al centesimo:** G80388 2,06 / 3,33; G80482 1,88 / 2,90; G80480 1,80 / 2,49.

| set | variante | PF A | op A | DD A % | PF B | op B | DD B % | B/controllo | utilizzabile |
|---|---|---|---|---|---|---|---|---|---|
| G80388 | controllo | 2.06 | 2014 | | 3.33 | 195 | | 1,00 | |
| G80388 | V1 | 1.91 | 2162 | 1.14 | 2.15 | 196 | 0.57 | 0.65 | no |
| G80388 | V2 | 2.08 | 1880 | 0.85 | 3.01 | 190 | 0.31 | 0.9 | SI |
| G80388 | V3 | 2.0 | 1728 | 0.85 | 2.83 | 175 | 0.33 | 0.85 | SI |
| G80388 | V4 | 1.75 | 2315 | 1.1 | 2.39 | 209 | 0.42 | 0.72 | no |
| G80388 | V5 | 1.93 | 1683 | 0.6 | 2.21 | 169 | 0.53 | 0.66 | no |
| G80388 | V6 | 1.9 | 2277 | 0.81 | 2.12 | 216 | 0.4 | 0.64 | no |
| G80482 | controllo | 1.88 | 1803 | | 2.9 | 187 | | 1,00 | |
| G80482 | V1 | 1.8 | 1871 | 0.87 | 2.43 | 192 | 0.42 | 0.84 | SI |
| G80482 | V2 | 2.0 | 1758 | 0.75 | 2.71 | 175 | 0.41 | 0.93 | SI |
| G80482 | V3 | 2.08 | 1954 | 0.79 | 2.96 | 189 | 0.38 | 1.02 | SI |
| G80482 | V4 | 1.91 | 2026 | 0.86 | 2.45 | 191 | 0.36 | 0.84 | SI |
| G80482 | V5 | 1.84 | 1603 | 0.86 | 3.26 | 161 | 0.36 | 1.12 | SI |
| G80482 | V6 | 1.74 | 1962 | 0.79 | 2.88 | 193 | 0.43 | 0.99 | SI |
| G80480 | controllo | 1.8 | 2778 | | 2.49 | 245 | | 1,00 | |
| G80480 | V1 | 1.77 | 3348 | 1.41 | 2.28 | 300 | 0.31 | 0.92 | SI |
| G80480 | V2 | 1.78 | 3238 | 1.35 | 2.44 | 276 | 0.3 | 0.98 | SI |
| G80480 | V3 | 2.06 | 2385 | 1.14 | 2.88 | 212 | 0.32 | 1.16 | SI |
| G80480 | V4 | 1.7 | 3224 | 1.42 | 2.45 | 288 | 0.28 | 0.98 | SI |
| G80480 | V5 | 1.93 | 2326 | 1.13 | 2.94 | 207 | 0.32 | 1.18 | SI |
| G80480 | V6 | 1.8 | 2595 | 1.43 | 2.77 | 231 | 0.34 | 1.11 | SI |

**Set promossi (>= 4/6 utilizzabili):** G80388 2/6 NO; G80482 6/6 PROMOSSO; G80480 6/6 PROMOSSO

**Previsioni:** P1 (>= 2 set su 3 promossi, 55%) GIUSTA (2/3); P2 (mediana PF A varianti < controllo in >= 2 set, 75%) GIUSTA (3/3, ma di poco: G80482 1,875 contro 1,88); P3 (almeno una variante con PF B > controllo, 80%) GIUSTA (G80482 V3 2,96 e V5 3,26; G80480 V3 2,88 e V5 2,94, V6 2,77); P4 (nessuna A < 1,0, 60%) GIUSTA (minimo 1,70). 4 su 4.

**Letture oneste:** (1) G80388 non e promosso solo perche il suo controllo B e eccezionale (3,33): 4 varianti su 6 stanno fra 2,12 e 2,39 (tutte > 1,60 assoluto ma < 0,75 del controllo); resta con PF A 1,75-2,08. Il cancello relativo penalizza chi parte da un picco. (2) G80482 e G80480 sono robusti a +-20%: A 1,74-2,08 e 1,70-2,06, B 2,43-3,26 e 2,28-2,94, DD A <= 1,5% a 0,1 lotti, 15-16 anni su 16 positivi. (3) A e a 1 minuto (gonfia i set veloci H1 1,2-3x rispetto ai tick, R3): leggere il PF A come ordinamento, non come aspettativa; B a tick e finestra con oro in rialzo. (4) Sono 3 set della stessa famiglia (oro H1 pivot, correlazione fra set 0,55, R3): una gamba oro, stesso mercato di GoldenZoe/GoldenArtu. (5) Set di terzi: 'farli nostri' = set diversi con magic/commento propri; le varianti NON migliorano il PF (mediana A sotto il controllo), sono solo set unici che reggono. Nessun consiglio su taglie.

**Candidati set unici (da decidere con Claudio, magic/commento propri solo dopo):** G80482 V3 (A 2,08 / B 2,96), G80482 V5 (1,84 / 3,26), G80480 V3 (2,06 / 2,88), G80480 V5 (1,93 / 2,94), G80482 V2 (2,00 / 2,71). Prossimi: Friday-safe (weekend, FTMO Standard), hard SL, correlazione con la flotta, R20 per gli anni di regime (laterale/ribasso) prima di tenerli.

Contatore prove campagna: +42 (R19).