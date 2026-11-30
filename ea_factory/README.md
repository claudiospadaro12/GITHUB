# EA FACTORY (avviata 30/11/2026)
Obiettivo: generare, compilare, testare e validare EA proprietari per le prop. Stato: STEP 1 (Shield) scritto, NON compilato.
- `mql5/Include/EAF/PropFirmShield.mqh` v1.00: SL obbligatorio, lotto da rischio %, Max Daily/Total DD con flottante, spread, sessione, chiusura venerdi, tetto richieste.
- `mql5/Experts/EAF_ShieldSmoke.mq5`: EA di collaudo dello Shield (non e una strategia).
- Prossimi: `strategy_blocks/` (Modulo 1), `mql5_generator.py` (2), runner PowerShell (3), validatore = `ea_triage_routine` + contatore prove (4), portfolio (5).
- Architettura ibrida: il PC esegue MT5 (PowerShell) e produce zip; il cloud valuta con Python (nessun pandas serve sul PC).
Config e soglie: `config/factory.json` (stesse di `ea_triage_routine/config/soglie.json`).
