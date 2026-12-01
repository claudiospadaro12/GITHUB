# Pilota 2: risultati (01/12/2026) - `EAF_IBS_D1` (mean reversion IBS su Nasdaq): la Factory sa dire di no?

## 1. Tester MT5 (zip `EAF_RUN_pilota2_20261201_0026.zip`): NON GIUDICABILE per qualita dei dati
| Periodo | Qualita storico | Operazioni | PF |
|---|---|---|---|
| IS 2010-17 | **6%** | 88 | 0,81 |
| OOS 2018-22 | **0%** | 30 | 0,79 |
| HO 2023-26 | **0%** | 16 | 1,82 |
Il simbolo custom `NASUSD_EXT` ha un storico quasi vuoto nel tester (gia noto: qualita 4-14% sulle passate 2010-2019): poche operazioni (88 contro 188 attese) e durate di 3-10 giorni invece di 1. **Il validatore ora dichiara NON GIUDICABILE se la qualita e < 90%** (nuovo cancello in `validator.py`); in questo caso non lascia passare ne SCARTA ne PROMUOVI.

## 2. Replica Python pulita della stessa regola (NASUSD M1 2010-2026, `pilota2_python.py`)
Regola identica al generato: acquisto se IBS < 0,2 e chiusura > EMA200, ingresso all'apertura del giorno dopo, uscita all'apertura ancora dopo, SL 2 ATR, costo 0,02% per giro + 0,02% per notte.
| Periodo | Operazioni | PF | Anni positivi | Ingressi casuali: PF mediano / p95 | Rango del reale |
|---|---|---|---|---|---|
| IS 2010-17 | 188 | **1,06** | 29% | 1,04 / 1,43 | **52** |
| OOS 2018-22 | 143 | 1,25 | 60% | 1,07 / 1,64 | **74** |
| HO 2023-26 | 119 | 1,96 | 100% | 1,11 / 1,69 | 99 |
**Verdetto del tribunale (dati puliti): SCARTA.** PF IS 1,06 < 1,25; il controllo con ingressi casuali (cancello DURO al 95 per i sistemi a pattern) e fallito in IS (rango 52) e OOS (74). L'hold-out 2023-26 e forte (PF 1,96, rango 99) ma e il rialzo del Nasdaq: non rimedia i cancelli IS/OOS e non si usa per scegliere. Previsione (SCARTATO) confermata.

## 3. Cosa dimostra la coppia di piloti
- **Si:** GoldenZoe generato = scritto a mano (parita), ed e PROMOSSO coi dati FTMO puliti (`ea_triage_routine`: IS 1,35 / OOS 1,74, plateau 26/26, costi x2 1,28); IBS e SCARTATO coi dati puliti. La macchina dice si e no.
- **Avvertenza:** sul feed BCM del tester GoldenZoe esce IS 1,04-1,06 (non supera PF IS >= 1,25): il giudizio dipende dal feed. Il tribunale va applicato sul feed della prop; il tester MT5 resta la prova di implementazione, e il simbolo `_EXT` non e adatto al tester (qualita 0-6%).
- **Non ancora fatti:** plateau dei vicini e controllo casuale automatici dentro `validator.py`; il pre-filtro Python che legge direttamente le specifiche JSON (necessario per provare centinaia di specifiche senza passare dal tester).
