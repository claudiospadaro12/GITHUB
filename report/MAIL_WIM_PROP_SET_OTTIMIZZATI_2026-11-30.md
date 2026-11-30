# Mail per Wim: set UBS ottimizzati e prop firm (30/11/2026)

Bozza in inglese, da inviare a cura di Claudio. Nessuna password o dato personale dentro.

---

**Subject:** Question about prop firms and UBS sets with my own optimized parameters

Hi Wim,

I hope you're well. I have a question about using UBS on prop firm accounts, and I'd like your honest opinion before I pay for any challenge.

I use the UBS engine (V9.x) and run my own optimization with the UBS Optimizer. My own sets have different parameters from yours (periods, thresholds, SL/TP, lot size). The engine and the logic are still UBS, and I don't modify or copy the .ex5 in any way.

My questions:

1. **Do the prop firms that allow EAs also accept UBS EAs running with parameters I changed through my own optimization?** Do you know of firms where this works without problems?
2. **Can a prop firm ban me for it?** Some firms (for example FTMO) ask for a unique strategy and don't allow the same third-party EA or set used by many traders. Some UBS users in the group report bans. Do you know whether this comes from the EA itself being detected, from the shared set files, or from the trading behaviour (for example news trading or many orders)?
3. **Is there anything in UBS that a firm can detect?** For example the comment, the magic number, the order pattern or the licence. Am I allowed to change the comment and magic number for my own sets, and does that matter for the licence?
4. **Which prop firms have your users used successfully with UBS**, and which ones should I avoid? If you can, tell me what settings worked there (maximum risk per strategy, news filter, and so on).

I'm not asking for any guarantee, just what you know from your experience and from your users. I will also ask the prop firms directly, but you know the product better than anyone.

Thank you very much,
Claudio

*P.S. (optional, delete if you prefer):* on the Dow (US30) with my broker I get "Invalid stops" because the tick size is 0.1 instead of 0.01. Does UBS 9.91 normalize SL/TP to the tick size? If not, is there a setting that fixes it?

---

## Nota in italiano

- La mail chiede 4 cose: (1) se le prop che ammettono gli EA accettano anche UBS con i parametri cambiati dalla nostra ottimizzazione; (2) se possono bannarti e da cosa nascono i ban segnalati nel gruppo; (3) se c'e qualcosa di rilevabile (commento, magic, licenza) e se si possono cambiare; (4) con quali prop i suoi utenti hanno avuto successo.
- Wim ha gia scritto che per UBS non esistono set prop: la sua risposta e comunque esperienza sua, non una regola delle prop. Le regole vere si leggono nei termini ufficiali (`report/PROP_TERMINI_UFFICIALI_2026-11-28.md`) e vanno chieste alle prop stesse.
- Il P.S. sul Dow riguarda il blocco "Invalid stops" del Dow Raptor `g` sul simbolo BCM.
