# Correlazione di LoryXau con la flotta (14/12/2026)

**Cosa misura:** quanto i profitti realizzati di LoryXau (G50561, set nostro MEDIO con venerdi, categoria B per decisione di Claudio) si muovono insieme a quelli degli altri EA gia in flotta. Solo lettura, nessun criterio di promozione (non e un cancello: serve a scegliere le miscele).

**Dati:** operazioni vere del tester BCM di R58 (B = 1 minuto 2020-01..2026-11, 79 mesi; T = tick reali 2025-01..2026-07, 19 mesi), euro realizzati al giorno di chiusura; flotta = stesse serie venerdi-safe di `corr_zoenikkey.py` (Zoe/Artu/ClauBigben/GoldichiClau in R, gambe UBS MEDIO in euro). Script `backtest_runner/simulatore/corr_loryxau.py`, dati `CORR_LORYXAU_FLOTTA_DATI_2026-12-14.csv` (anche EmilyXau, per confronto).

## LoryXau, finestra B (79 mesi, mensile / settimanale)
| Gamba | mensile | IC 95% | settimanale |
|---|---|---|---|
| NasLory | -0,14 | -0,35 / 0,09 | 0,01 |
| YenZoe | -0,07 | | -0,03 |
| ClauBigben | 0,02 | | -0,04 |
| DowCla | 0,03 | | 0,01 |
| GoldichiClau | 0,08 | | 0,03 |
| Zoe | 0,09 | | 0,09 |
| Artu | 0,21 | -0,02 / 0,41 | 0,12 |
| StefyGold | 0,21 | | 0,32 |
| GoldenLory / ClauOro / GoldenMax / GoldenEmily | 0,28 / 0,34 / 0,36 / 0,36 | | 0,32 / 0,25 / 0,37 / 0,49 |
| EmilyXau | 0,28 | | 0,40 |
| **MaxGold** (kp_goldreaper_8006) | **0,60** | 0,44 / 0,72 | **0,57** |

## Finestra T (tick, solo 19 mesi: intervalli molto larghi)
Piu alte: GoldenLory 0,66, GoldenEmily 0,66, MaxGold 0,65, EmilyXau 0,58, GoldenMax 0,53; **YenZoe -0,58 (IC -0,82 / -0,17)**, NasLory -0,35. Con 19 mesi e il rialzo 2025-26 l'oro trascina tutte le gambe oro insieme: non e una misura stabile.

## Lettura
- **Scorrelato da Zoe, Artu, ClauBigben, GoldichiClau, YenZoe, DowCla, NasLory** (mensile entro +-0,21, settimanale entro +-0,12): su questi non aggiunge sovrapposizione.
- **Una sola sovrapposizione forte: MaxGold (0,60 mensile / 0,57 settimanale, IC che esclude 0,5 nel mensile alto), presente in entrambe le finestre.** Sono entrambi set H1 S/R di Wim sull'oro: tenerli insieme a pieno rischio duplica lo stesso edge.
- Con le altre gambe oro (GoldenMax, GoldenEmily, GoldenLory, ClauOro, EmilyXau) 0,28-0,36 mensile: come tutte le gambe oro fra loro (0,4-0,5 gia noto).
- Soglia |rho| <= 0,5 della campagna: rispettata su B per tutte tranne MaxGold; sulla T violata da piu gambe oro ma con 19 mesi non e giudicabile.
- Limiti: finestre con oro in rialzo, serie a chiusura (niente flottante), set di terzi, MEDIO venerdi-safe; PROP/ALTO sono la stessa serie scalata.
- Nessun consiglio su taglie.
