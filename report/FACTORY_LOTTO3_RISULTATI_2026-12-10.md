# Factory, campagna 2 / Lotto 3: famiglie intraday H1 a livello di famiglia - risultati (10/12/2026)
Criteri e previsioni scritti prima: `FACTORY_LOTTO3_CRITERI_2026-12-10.md` (con AGGIUNTA L3C2 scritta dopo il primo giro e prima del secondo). Script `ea_factory/lotto3.py`, `ea_factory/lotto3c2.py`; dati `FACTORY_LOTTO3_DATI_2026-12-10.csv`, `FACTORY_LOTTO3_L3C_2026-12-10.json`, `FACTORY_LOTTO3_L3C2_2026-12-10.json`. 13 mercati (10 cross forex H1 BCM 2005-26, XAUUSD, NASUSD, SPXUSD), stessi parametri su tutti, R netto pooled, chiusura venerdi 20:00 server. Contatore prove Factory 222 -> 239.

## Esito: 0 candidate su 17 celle (nessuna passa nemmeno G1-G3)
| famiglia / cella | PF IS netto (lordo) | PF OOS netto (lordo) | PF HO | costi x2 | ampiezza /13 |
|---|---|---|---|---|---|
| A zscore N24 z2,0 | 0,85 (0,97) | 0,85 (1,00) | 0,82 | 0,73 | 0 |
| A N24 z3,0 | 0,75 (0,87) | 0,84 (0,98) | 0,78 | 0,68 | 0 |
| A N72 z2,0 | 0,82 (0,94) | 0,83 (0,97) | 0,84 | 0,71 | 0 |
| A N72 z3,0 | 0,71 (0,82) | 0,76 (0,89) | 0,83 | 0,63 | 0 |
| B thrust k1,5 continuazione | 0,92 (1,08) | 0,88 (1,06) | 0,82 | 0,76 | 0 |
| B k1,5 inversione | 0,81 (0,96) | 0,85 (1,02) | 0,83 | 0,70 | 0 |
| B k2,5 continuazione | 1,01 (1,18) | 0,96 (1,13) | 0,88 | 0,84 | 3 |
| B k2,5 inversione | 0,76 (0,89) | 0,84 (0,99) | 0,84 | 0,67 | 0 |
| E RSI 30/70 tempo 12 (trend D1) | 0,89 (1,02) | 0,85 (0,99) | 0,88 | 0,76 | 0 |
| E RSI 30/70 tempo 24 | 0,92 (1,02) | 0,84 (0,95) | 0,88 | 0,80 | 0 |
| E RSI 25/75 tempo 12 | 0,85 (0,98) | 0,79 (0,92) | 0,90 | 0,72 | 0 |
| E RSI 25/75 tempo 24 | 0,86 (0,96) | 0,78 (0,88) | 0,94 | 0,75 | 0 |
Operazioni IS 6.200-54.000 per cella: il campione non e' il problema, il vantaggio lordo e' ~0 (o < costi).
**L3C ora del giorno (walk-forward, tenuta 2 barre):** scelta SULL'IS, PF lordo 1,32 IS / 1,14 OOS / 1,18 HO ma netto 0,94 / 0,81 / 0,81; rango contro ore casuali 99,9 (null mediano 0,70); ampiezza 0/13.
**L3C2 (leva unica: tenuta H = 2/4/6/8 barre + stop 3 ATR):** PF netto OOS 0,81 / 0,89 / 0,94 / 0,93; lordo OOS 1,15 / 1,12 / 1,14 / 1,10; HO netto 0,76 / 0,80 / 0,86 / 0,86 (lordo 1,12 / 1,05 / 1,08 / 1,03); costi x2 OOS 0,57-0,79; anni positivi 21 / 46 / 58 / 67%; ampiezza 0 / 1 / 3 / 2; rango casuale ~100 per tutte.

**Lettura:** (1) reversione, spinta e pullback H1 non hanno vantaggio lordo oltre i costi su 13 mercati (PF lordo 0,82-1,08, il piu alto e' la spinta di continuazione k2,5: lordo 1,18 IS / 1,13 OOS ma netto 1,01 / 0,96 e HO 0,88: nulla). (2) **L'unica cosa viva e' un effetto dell'ora del giorno**: scelto sull'IS, regge fuori campione contro ore casuali (rango ~100) con un PF lordo ~1,10-1,15 in OOS e ~1,03-1,12 nell'HO, ma e' piccolo (circa +0,05-0,1 R per operazione) e i costi di 13 mercati lo portano a 0,8-0,94: NON sfruttabile come EA. Allungare la tenuta lo diluisce ma non lo ribalta (il netto migliora da 0,81 a 0,94 senza arrivare a 1). Possibile prosecuzione solo con tenute giornaliere (D1: weekend/Friday-safe incompatibile) o con una gamba singola a costi minimi: non promossa. Limiti: orari in ora server BCM fissa (DST sfoca l'effetto), costi stimati (non verificati con spread reali per ora del giorno: gli spread notturni sono piu larghi), motore a barre H1.
**Previsioni: 11 su 11 giuste** (P1 no, P2 si, P3 no [RSI H1 IS 0,85-0,92], P4 si [gross 0,96 e 0,89], P5 si, P6 si [0,81], P7 no; L3C2: P8 no, P9 si [0,81 -> 0,93], P10 si, P11 no). Triage 'si puo migliorare?': solo per celle con PF IS >= 1,10 e n >= 1.000: nessuna; per L3C e' stata fatta la leva unica L3C2 (nessun miglioramento sufficiente).
