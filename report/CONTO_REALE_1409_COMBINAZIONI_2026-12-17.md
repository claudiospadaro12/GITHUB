# Conto reale BCM 10105439 (1.409,28 EUR): tre combinazioni (17/12/2026)

Limite di DD scelto da Claudio: 70% dei suoi 1.409 = circa 986 EUR. Niente Guardian. Specifiche lette sul conto (`BCM_SPEC_REALE_20261217_2122.txt`): oro lotto minimo 0,01; USDJPY 0,01; U30USD 0,1 (0,93 EUR per 1,00 di prezzo per lotto, come nei test).

## Lotti per set (fissi, profitto di ogni operazione del tester riscalato lotto/volume)

| Set | EA / motore | magic MEDIO | P1 medio | P2 medio-alto | P3 alto |
|---|---|---|---|---|---|
| GoldenCla, GoldenTommy, GoldenLory, GoldenNiky | UBS (R25) | 982012/982032... vedi set V2 | 0,01 | 0,01 | 0,01 |
| GoldenMax, GoldenEmily | UBS (R25) | | 0,01 | 0,01 | 0,02 |
| ArtuGolden, ZoeGoldie, StefyGold, GoldHarbor, ClauOro | UBS (R37) | 992012, 992022, 992032, 992042, 992062 | - | 0,01 | 0,01 |
| MaxGold | UBS (R37) | 992052 | - | - | 0,01 |
| YenZoe | UBS USDJPY D1 | 983012 | 0,07 | 0,10 | 0,14 |
| DowCla | UBS U30USD | 984012 | 0,1 | 0,1 | 0,2 |
| Gold Reaper (ReapKiraGold) | Wim | 987012 | 0,01 | 0,01 | 0,02 |
| GinoLeoPro | UBS | 989012 | 0,01 | 0,01 | 0,02 |
| MaxBotOro | Wim | 988012 | 0,01 | 0,01 | 0,01 |

## Risultati (saldo chiuso, senza flottante; Wim un anno per volta)

| Anno | P1 | P2 | P3 |
|---|---|---|---|
| 2013 (oro in calo, senza Dow ne R37) | +1.860 / DD 276 / giorno -127 | +1.911 / 268 / -127 | +2.681 / 443 / -198 |
| 2020 | +1.674 / DD 210 / -111 | +1.990 / 260 / -162 | +2.860 / 382 / -263 |
| 2025 (oro in rialzo) | +4.734 / DD 461 / -203 | +6.188 / 498 / -222 | +9.125 / 855 / -290 |
| 2020-26 senza Wim | +7.443 / DD 140 / -111 | +12.260 / 380 / -180 | +17.006 / 579 / -200 |

Limiti: nessun flottante (il DD reale puo essere 1,5-2x), un solo regime favorevole, commissione non letta, Reaper/GinoLeoPro/MaxBotOro arrotondamento lotto sotto 0,01 non verificato (e va impostato un lotto fisso nei loro set), set di terzi in campione. Il lotto fisso nei set UBS va ottenuto con Risk=0 e StartLots tale da dare il lotto indicato (da costruire e provare nel tester con deposito 1.409).
