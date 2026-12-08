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

## Moduli 3b e 4 automatici (01/12/2026)
- `fastsim.py`: simulatore Python che esegue la specifica JSON con la stessa logica di `Engine.mqh` (verificato: GoldenZoeF 232/170/98 operazioni, PF 1,26 / 1,23 / 2,02 contro la replica separata 230/171/96, 1,27 / 1,20 / 2,17). Mercati: `XAUUSD`, `NASUSD`, `SPXUSD` e i 33 D1 lunghi (`D1_*`).
- `tribunale.py specs/NOME.json`: tribunale automatico (PF IS/OOS, operazioni, anni positivi, costi x2, plateau dei vicini +-20/40%, controllo ingressi casuali, contatore prove) -> `verdetti/NOME_<data>.md`. Circa 45 secondi per specifica.
- `trial_counter.json`: contatore dei candidati valutati (il rango casuale richiesto sale col numero di candidati della famiglia).

## Campagna FX / materie prime (08/12/2026)
`fxcom_prep.py` (dati D1: FX da H1 BCM, materie prime Yahoo ripulite), `fxcom_specs.py` (40 specifiche in `specs/fxcom/`), `fxcom_ratio.py` + `fxcom_ratio_lever.py` (rapporti a reversione), `fxcom_season.py` (stagionalita'), `fxcom_common.py`. `fastsim.py` ora ha gli ingressi `zscore` e `thrust`, il filtro `er`, `swap_short` e i mercati `FXD_*` / `CMD_*`; `tribunale.py` tratta `zscore`/`thrust` come pattern. Esiti: 0 candidati (`report/FACTORY_FX_COMMODITIES_RISULTATI_2026-12-08.md`).
