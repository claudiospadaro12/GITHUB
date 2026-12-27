# Assistente trading semi-automatico (MT5 + Claude Code + Telegram)

## Ambiente
- VPS Windows 24/7 (chiudere la finestra RDP non ferma il sistema).
- Cartella sul VPS: `C:\Users\Administrator\Desktop\TRADING AI`
- MT5 BCM Markets, conto demo. MT5 sempre aperto, "Mostra tutto" nella Vista del Mercato.
- Server MCP di MT5 (`terminal`, `marketdata`, `metaeditor`) in `.mcp.json`.
- Plugin Telegram ufficiale, bot privato, `policy allowlist`.
- Abbonamento Claude, modello Sonnet.

## Regole attive
- `CLAUDE.md`: analisi H4/H1/M15, stop 60 min prima/dopo news ad alto impatto (Forex Factory),
  rischio 1% del saldo, R:R minimo 1:2, SL e TP obbligatori.
- `scripts\Scan-Setups.ps1`: 24 simboli, EMA 9/21/200, Supertrend (ATR 10, x3.0).
  - Setup A: incrocio EMA 9/21 + cambio Supertrend, con trend H4 a favore.
  - Setup B: rimbalzo su EMA 200 o Supertrend, concorde con H4.
- Permessi: modalità manuale; ordini, modifiche e chiusure richiedono sempre `Allow`.
- `/loop 1h` al minuto :07; notifiche Telegram solo con setup validi.

## Roadmap
1. Verificare il loop alla riapertura dei mercati e il flusso Allow/Deny.
2. Diario di trading (`diario_trading.csv`).
3. Slide ABTG in `corso/`, lette una sola volta e distillate in `metodo_corso.md`.
