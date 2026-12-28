# trading_ai (scheletro)

Cartelle: `bot/` (bot Telegram, da copiare qui dal VPS), `mcp/` (configurazione MCP con BCM, senza chiavi), `scan_setups/` (Scan-Setups.ps1), `limiti/` (controlli in codice + test), `diario/` (decisioni), `logs/`.

Stato: SCHELETRO. Dentro non c'e ancora il tuo codice del bot ne la configurazione MCP: vanno copiati dal VPS (senza token) e inseriti nelle rispettive cartelle.

Passi:
1. Copia `config.example.env` in `.env` e compila (token Telegram, chat id ammesso, nome dell'MCP). Non committare `.env`.
2. Compila `limiti.json` (fino a quando e `null` il sistema rifiuta ogni ordine, voluto).
3. Prima di ogni ordine il tuo codice chiama `limiti.verifica(ordine, stato)`; se non e OK non invia nulla. Dopo, `limiti.registra(...)`.
4. Interruttore di emergenza: crea un file vuoto `STOP` in questa cartella e tutto si ferma.
5. Prova i controlli: `python limiti\test_limiti.py` (deve stampare TUTTI I TEST OK; i valori del test sono solo di prova).
