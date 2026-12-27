# Da fare sul VPS (Fase 2)

1. Copiare `diario_trading.csv` in `C:\Users\Administrator\Desktop\TRADING AI`.
2. Aggiungere il blocco seguente al `CLAUDE.md` di quella cartella.

---

## Diario di trading
- Ogni setup proposto va aggiunto come nuova riga in `diario_trading.csv` (separatore `;`),
  anche se rifiutato o ignorato.
- `stato`: PROPOSTO, APERTO, RIFIUTATO, SCADUTO, CHIUSO. Aggiornare la stessa riga, senza duplicarla.
- Prima di aggiungere una riga, controllare che lo stesso setup (simbolo, direzione, candela) non ci sia già.
- `data_ora_server` in ora del server BCM.
- A chiusura compilare `esito_eur` ed `esito_R` leggendo lo storico di MT5, mai a memoria.
- Ogni fine settimana riassumere: numero di setup, win rate, R medio, risultato per setup A/B e per simbolo.
