# Mail per Wim: set UBS ottimizzati e prop firm (versione 2, 30/11/2026)

Bozza in inglese, da inviare a cura di Claudio. Nessuna password o dato personale dentro. Sostituisce la prima versione (stesso file).

---

**Subject:** Prop firms and UBS 9.93 with my own optimized sets: a few questions

Hi Wim,

I hope you're well. I have a few questions about using UBS on prop firm accounts. I'd like your honest opinion before I pay for any challenge.

I use the UBS engine and run my own optimization with the UBS Optimizer, so my sets have different parameters from yours (periods, thresholds, SL/TP, lot size). I also give each set its own magic number and comment, as the manual recommends. I don't modify or copy the .ex5 in any way. I just downloaded V9.93 from the members area and read the V9.8 manual.

1. **Do the prop firms that allow EAs also accept UBS EAs running with parameters changed through my own optimization?** Do you know of firms where this works without problems?
2. **Can a prop firm ban me for it?** Some firms (for example FTMO) ask for a unique strategy and don't allow the same third-party EA or set used by many traders. Some UBS users in the group report bans. Do you know whether those came from the EA being detected, from shared set files, or from the trading behaviour (news trading, many orders)?
3. **The manual (section 24) says that identical settings used by many people look like copy trading to a prop firm, and that "Max Randomization pips" helps.** In your experience, does the randomization actually work with prop firms? And did the users who got banned use it, or did they run the shared sets unchanged?
4. **Is there anything in UBS that a firm can detect?** The comment, the magic number, the order pattern or the licence? Is it fine to change comment and magic number for my own sets without problems with the licence?
5. **Which prop firms have your users passed successfully with UBS**, and which ones should I avoid? Which settings worked there (Max Risk Per Strategy, daily drawdown limit, news filter)?
6. **What changed in V9.93 compared with V9.5?** Do my older set files (saved with V9.0) load and behave the same on V9.93, or do I need to re-save them?

I'm not asking for any guarantee, just what you know from your experience and from your users. I will also ask the prop firms directly, but you know the product better than anyone.

Thank you very much,
Claudio

*P.S. (optional, delete if you prefer):* on the Dow (US30) with my broker I get "Invalid stops" because the tick size is 0.1 instead of 0.01. Does V9.93 normalize SL/TP to the tick size? If not, is there a setting that fixes it?

---

## Nota in italiano

- Domande: (1) prop che ammettono EA accettano set UBS con parametri cambiati; (2) rischio ban e da cosa nascono; (3) la randomizzazione funziona davvero e i ban-nati la usavano; (4) cosa e rilevabile (commento, magic, licenza); (5) con quali prop hanno passato; (6) cosa cambia nella 9.93 e se i set V9.0 vanno bene.
- Wim risponde con la sua esperienza, non e una regola delle prop. Le regole vere sono nei termini ufficiali (`report/PROP_TERMINI_UFFICIALI_2026-11-28.md`) e vanno chieste alle prop (la mail alle prop la invii tu).
- Dal manuale 9.8: sez. 24 (randomizzazione, equity min/max, daily drawdown con flottante) e sez. 3 (magic e commento diversi per ogni set).
