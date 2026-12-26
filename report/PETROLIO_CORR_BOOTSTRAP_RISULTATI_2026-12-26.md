# Petrolio: correlazione con la flotta + bootstrap (26/12/2026)

Criteri e previsioni scritti prima: `PETROLIO_CORR_BOOTSTRAP_CRITERI_2026-12-26.md`. Script `backtest_runner/simulatore/corr_petrolio.py`, dati `UBS_NOTTE/PETROLIO_CORR_DATI_2026-12-26.csv` e `PETROLIO_BOOTSTRAP_DATI_2026-12-26.csv`. Operazioni dei 6 set da R111 (feed Dukascopy `USOILD_T`, regola dell'orologio scattata: numeri INFORMATIVI), flotta = set MEDIO con venerdi dai report del tester.

**Il controllo con ingressi casuali NON e stato fatto:** servono i prezzi M1 del petrolio (stanno sul PC, non nel cloud). Al suo posto un bootstrap sui risultati: e un test diverso, vedi sotto.

## 1. Correlazione (profitti realizzati, mensile e settimanale)
| finestra | massimo | minimo | coppie con \|rho\| >= 0,5 |
|---|---|---|---|
| D 2021-01..2024-08, mensile (44 mesi) | +0,35 (P20-DowMax) | -0,36 (P24-DowMax) | 0 su 120 |
| D settimanale (192) | +0,18 | -0,20 | 0 |
| K 2024-09..2026-10, mensile (24-26 mesi) | **+0,58 (P21-GoldenCla)** | -0,43 (X2-YenZoe) | **1 su 126** |
| K settimanale (106-114) | +0,35 (P20-GoldHarbor) | -0,24 | 0 |
| T 2021-01..2026-08, mensile (32-68) | +0,32 (P21-GoldenCla) | -0,26 (P24-NasLory) | 0 su 126 |
| T settimanale (140-297) | +0,18 | -0,20 | 0 |

- Nella finestra T (la principale) nessuna coppia arriva a 0,5, ne mensile ne settimanale. L'unica coppia a 0,58 e P21 con GoldenCla in K su soli 26 mesi (IC 90% 0,31-0,77); nella T scende a 0,32. Poi in K: P21-KiraTsla 0,46, X2-StefyGold 0,45, P24-GoldenCla 0,43.
- **Contro la somma della flotta (finestra T):** mensile da -0,10 a +0,18 per tutti e 6 (settimanale <= 0,07 in valore assoluto). In K: P35 contro la sola parte non-oro 0,52 mensile (25 mesi), contro tutta la flotta 0,38; P21 0,27 e X2 0,25 contro tutta.
- **Fra i 6 set (2012-2026):** nessuna coppia >= 0,5 su 15 (mensile massimo 0,49 P24-X2; media 0,21). **P35 (D1) e quasi indipendente da tutti gli altri (da -0,17 a +0,04).** I set H1 fra loro 0,13-0,49: non sono cloni.

## 2. Bootstrap a blocchi settimanali (5.000 ricampionamenti, operazioni 2012-2026)
PF aggregato / PF al 5 percentile / P(PF <= 1), con costo extra per operazione di 0, 1/4 e 1/2 spread (0, 0,1225, 0,245 USD):
| set | n op | costo 0 | +1/4 spread | +1/2 spread |
|---|---|---|---|---|
| P19 | 794 | 1,31 / 1,12 / 0,1% | 1,22 / 1,06 / 1,0% | 1,15 / 0,99 / 6,7% |
| P20 | 1.776 | 1,27 / 1,11 / 0,2% | 1,12 / 0,98 / 8,0% | 0,98 / 0,85 / 60,9% |
| P21 | 1.380 | 1,35 / 1,17 / 0,0% | 1,22 / 1,05 / 1,3% | 1,11 / 0,96 / 12,4% |
| P24 | 1.392 | 1,40 / 1,23 / 0,0% | 1,34 / 1,17 / 0,0% | 1,27 / 1,12 / 0,0% |
| P35 (D1) | 485 | 1,30 / 1,10 / 0,7% | 1,28 / 1,07 / 1,1% | 1,26 / 1,06 / 1,4% |
| X2 | 1.733 | 1,37 / 1,21 / 0,0% | 1,25 / 1,11 / 0,1% | 1,14 / 1,00 / 4,4% |

- A costo zero tutti e 6 sono distinguibili dal caso come risultato (P(PF <= 1) sotto l'1%).
- **Il costo li separa:** a mezzo spread in piu P20 crolla (0,98, 61% di probabilita di PF <= 1), P21 12%, P19 7%, X2 4%; **P24 e P35 restano solidi** (0% e 1,4%, PF al 5 percentile 1,12 e 1,06).
- Limiti: blocchi settimanali presuppongono settimane indipendenti; feed Dukascopy con spread fisso 0,049, nessuno slippage; il test misura se il risultato e fortuna sull'ordine delle operazioni, non se l'ingresso batte un ingresso casuale.

## 3. Cancelli e previsioni
- **C1 (scorrelazione):** passa nella finestra T (nessun |rho| >= 0,5). Non passa alla lettera in K per P21-GoldenCla (0,58 mensile, 26 mesi, poi 0,32 su T). C2 (PF 5 percentile >= 1,05 e P(PF <= 1) < 5% a costo 0): passano tutti e 6; con 1/4 di spread extra (5 percentile >= 1,00): P19, P21, P24, P35, X2 si, P20 no (0,98).
- Previsioni: P1 si verifica (giusta); P2 massimo settimanale < 0,25 in T: si verifica, 0,20 (giusta; in K 0,35); P3 fra i 6 set >= 0,5 per meta delle coppie 70%: 0 su 15 (sbagliata); P4 P24 e P35 con la flotta fra -0,2 e +0,2: P24 -0,01, P35 +0,17 (giusta); P5 tutti passano C2 a costo 0 60%: si verifica (giusta); P6 >= 4 su 6 con 1/4 di spread 40%: si verifica 5 su 6 (sbagliata); P7 P20 e il piu basso 50%: a costo 0 e P35 (1,10 contro 1,11); P20 lo e a 1/4 di spread (sbagliata alla lettera). **4 giuste su 7.**

## 4. Lettura
- Il petrolio e **la gamba piu scorrelata che abbiamo misurato dopo i Tesla**: con la flotta |rho| mensile <= 0,32 su 5 anni e mezzo, e i set fra loro non si sovrappongono molto. Questo e il vantaggio vero.
- **Il suo punto debole resta il costo**, non la fortuna: i set H1 veloci (P19, P20, P21, X2) vivono di pochi centesimi per barile; P24 e P35 sono i piu robusti.
- Tutto su feed Dukascopy con regola dell'orologio scattata (non giudicabile alla lettera). Nessun set promosso ne in categoria B.
- Prossimi (decide Claudio): spread reale di USOIL sul BCM; R112 Friday-safe + hard SL (P24, P35, P19); export compatto dei prezzi del petrolio per il vero controllo con ingressi casuali e per testare un EA nostro sul petrolio.
