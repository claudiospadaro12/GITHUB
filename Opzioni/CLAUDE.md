# Progetto "Opzioni" - regole fisse

## Ambito
- **Focus esclusivo sul trading in opzioni**: Call, Put, strategie direzionali e non direzionali, Greche, volatilita implicita, gestione del rischio e dimensionamento delle posizioni. Ignora gli altri argomenti non inerenti.
- Obiettivo: analizzare registrazioni video di live operative con una pipeline automatica (trascrizione audio con timestamp + un fotogramma ogni 2 secondi) per ricostruire metodo, setup, regole di ingresso/uscita e gestione del rischio, senza dipendere da un corso strutturato.

## Come leggere una live elaborata dalla pipeline
- Incrocia **SEMPRE** i timestamp della trascrizione con i fotogrammi estratti in quel preciso secondo.
- I fotogrammi sono `output_analisi/<nome_live>/frames/frame_XXXX.jpg`: la pipeline li numera da 0 con un fotogramma ogni 2 secondi, quindi `frame_0000` = 00:00:00 e `frame_NNNN` = secondo `NNNN x 2` (per esempio `frame_0377` = 00:12:34).
- La trascrizione (`trascrizione/trascrizione.txt`) riporta per ogni segmento l'orario e il fotogramma corrispondente: `[HH:MM:SS | frame_NNNN]`. Il file `.srt` ha gli stessi orari.
- Guarda i fotogrammi dove compaiono option chain, payoff, Greche e ordini: numeri e strike letti dallo schermo hanno la precedenza su quelli detti a voce. Se un numero e illeggibile, scrivilo come illeggibile e indica il fotogramma.

## Report per ogni live
Per ogni live analizzata produci in `output_analisi/<nome_live>/report/` un file Markdown con:
1. **Contesto di mercato:** sottostante, trend, VIX / IV Rank se visibili.
2. **Ogni operazione vista o spiegata:** sottostante, tipo (Call / Put / Spread / Iron Condor / ecc.), strike, scadenza (DTE), premio, delta/greche se visibili, motivo dell'ingresso, stop loss / aggiustamento, target / uscita.
3. **Regole di money management e psicologia** menzionate.
4. **Dubbi o passaggi poco chiari** da rivedere nel video originale, **indicando il minuto esatto**.

## Playbook
- Aggiorna progressivamente `playbook/regole_estratte.md`, **consolidando le regole ricorrenti che funzionano davvero**.

## Stile
- Rispondi sempre in italiano, in modo tecnico, diretto e orientato all'operativita concreta.
