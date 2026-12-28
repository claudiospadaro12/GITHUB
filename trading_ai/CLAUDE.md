# trading_ai: Claude propone, tu autorizzi da Telegram, gli ordini passano da un MCP verso BCM

Regole fisse per l'assistente in questa cartella:
1. Conto ammesso: SOLO il demo BCM 50503635. Mai il reale, mai altri conti.
2. I limiti stanno in `limiti.json` e vengono applicati dal codice di `limiti/limiti.py` PRIMA di ogni ordine. L'assistente non modifica `limiti.json`, `limiti/limiti.py` ne il file `STOP`: li cambia solo Claudio.
3. Nessun ordine senza approvazione di Claudio dal bot Telegram. La proposta scade (secondi in `limiti.json`).
4. Token, password e chiavi stanno solo in `.env`: mai nel repo, mai in chat, mai nei log. Non leggere `.env` ad alta voce.
5. Ogni proposta, approvazione, rifiuto e ordine va nel diario (`diario/decisioni.csv`) con ora, simbolo, lotto, esito e motivo.
6. Nessun consiglio su lotti o taglie: li decide Claudio.
7. Nessuna strategia e considerata valida finche non e misurata con criteri scritti prima (vedi il resto del repo).
