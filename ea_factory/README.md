# EA FACTORY (avviata 30/11/2026)
Obiettivo: generare, compilare, testare e validare EA proprietari per le prop. Stato 01/12: Shield v1.02 compila e collaudato nel tester; Modulo 1 (`Blocks.mqh`) e Modulo 2 (generatore + `Engine.mqh`) scritti, NON ancora compilati.
- `mql5/Include/EAF/PropFirmShield.mqh` v1.00: SL obbligatorio, lotto da rischio %, Max Daily/Total DD con flottante, spread, sessione, chiusura venerdi, tetto richieste.
- `mql5/Experts/EAF_ShieldSmoke.mq5`: EA di collaudo dello Shield (non e una strategia).
- Prossimi: `strategy_blocks/` (Modulo 1), `mql5_generator.py` (2), runner PowerShell (3), validatore = `ea_triage_routine` + contatore prove (4), portfolio (5).
- Architettura ibrida: il PC esegue MT5 (PowerShell) e produce zip; il cloud valuta con Python (nessun pandas serve sul PC).
Config e soglie: `config/factory.json` (stesse di `ea_triage_routine/config/soglie.json`).

## Moduli 1 e 2 (01/12/2026)
- `mql5/Include/EAF/Blocks.mqh`: ingressi (Donchian, RSI estremo, IBS), filtri (EMA di trend, volatilita relativa, giorno settimana, compressione D1).
- `mql5/Include/EAF/Engine.mqh`: motore comune (segnale su barra chiusa, SL fisico ATR, stop mobile, TP in R, uscita a tempo, rientro dopo venerdi su nuovo segnale).
- `mql5_generator.py specs/NOME.json`: genera `generated/NOME.mq5` + `.set`; RIFIUTA specifiche senza SL, con piu di 6 parametri liberi, magic duplicato o parole di martingala/griglia.
- Specifiche pilota: `EAF_GoldenZoeF` (deve riprodurre GoldenZoe v1.14: PROMUOVERE) e `EAF_IBS_D1` (mean reversion nota fallita: SCARTARE).
- `make_installer.py <pin>`: genera l'installatore PowerShell con SHA256 di tutti i file e la compilazione di tutti gli EA.
