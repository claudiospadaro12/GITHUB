# UBS R8: GoldJack su UBS 9.5 contro UBS 9.93 (criteri scritti prima, 30/11/2026)

**Domanda:** il motore UBS 9.93 (file `Ultimate_Breakout_EA_FES_V9.93.ex5`, SHA256 `ed9f6e09...46ef2`) si comporta come la 9.5 con il nostro set GoldJack (n. 4, `O04_XAUUSD_D1_GVD_SEL_p233`, XAUUSD D1)?

**Passate (4, deposito 100.000, lotto fisso 0,1, stesso set e parametri, terminale principale BCM, solo tester):** 9.5 e 9.93 a 1 minuto 2004-01..2012-12; 9.5 e 9.93 a tick reali 2025-01..2026-11-01. Il controllo 9.5 e rifatto nella stessa riga per escludere differenze di feed.

**Riferimenti 9.5 (R5/R4):** 1 minuto PF 2,89 con 130 operazioni; tick 2025-26 PF 2,42 con 28 operazioni.

**Esiti:**
- **Uguale:** stesso numero di operazioni (+-2%) e PF entro +-5% in entrambe le finestre. Motore e set compatibili: la 9.93 si puo usare per le prove, e si controlla se risolve gli "Invalid stops" del Dow.
- **Diverso:** operazioni o PF fuori soglia in una finestra. Restiamo sulla 9.5; si guarda quale parametro cambia (guida/changelog di Wim) prima di qualsiasi uso.
- **Non parte / errori di set:** il set V9.0 non e compatibile; si risalva con il formato nuovo (zip ufficiale 9.93).

**Previsione (scritta prima):** uguale al 60%: i nomi dei parametri vecchi esistono tutti nel formato nuovo (verificato sullo zip dei set), ma la 9.93 ha parametri nuovi (randomizzazione, limiti equity, ecc.) con valori predefiniti che potrebbero cambiare il comportamento.

**Limiti:** una sola famiglia (oro D1), un solo set; non misura il Dow (il Dow serve un'altra passata, dopo questa).
