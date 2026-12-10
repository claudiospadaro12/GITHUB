# UBS R45 - criteri e previsioni (scritti PRIMA dei risultati, 10/12/2026)

**Cosa:** set v2 con lotti corretti dopo R38 per **TommyPhantom** (oro H1, `MaxAllowedDD` 3/9/15 -> **9/16/23**) e **MaxBotOro** (oro D1, `MaxRiskPerStrategy` 0,3/0,6/1,0 -> **0,8/1,5/2,5**). Fattori = obiettivo 3/6/10% diviso il DD peggiore di R38 (Phantom 3,0 / 1,75 / 1,55; MaxBotOro 2,68 / 2,57 / 2,53), arrotondati. Cambia SOLO quel parametro (verificato con diff); magic 990011-13 e 988011-13, commenti e venerdi invariati (set mai usati dal vivo). Reaper escluso: ALTO non passa, PROP/MEDIO gia ok. Daytrade Pro fuori flotta.

26 passate (deposito 80.000, XAUUSD): 2 EA x 3 profili x 4 anni interi (2013, 2018, 2020, 2025) a 1 minuto = 24, piu MEDIO a tick reali 2025-01..2026-11 = 2. Stima 2-5 ore. Set `forward_demo/PHANTOM_SET_NOSTRI_V2/`, `GOLDBOT_SET_NOSTRI_V2/` (+ `FTMO/`), zip `UBS_R45_SET.zip`.

## Cancelli (per set)
1. **DD** (equity/80.000): ordine PROP < MEDIO < ALTO; rapporto con 3/6/10% **nel peggior anno fra 0,8 e 1,3** (la v2 e tarata sul peggiore: sopra 1,3 il lotto e troppo alto, sotto 0,8 non ha funzionato la scala).
2. **Linearita**: DD v2 / DD v1 (R38, stesso anno) entro +-25% del fattore applicato. Se il lotto e quantizzato (0,01) puo fallire nel 2025.
3. **Lotto reale** da leggere nel report; resta variabile col prezzo (nessun cancello, si riporta il rapporto fra anni).
4. **Venerdi**: 0 posizioni nel weekend (festivi esclusi).
5. **Peggior giorno chiuso** < 4% a ALTO (informativo; FTMO 5%).
6. **Tick** MEDIO 2025-26: PF >= 1,15 e rapporto col 1 minuto 2025 >= 0,75 (n op >= 30 Phantom, >= 15 MaxBotOro).

## Previsioni (probabilita che siano GIUSTE)
- P1 Phantom DD peggiore anno entro 0,8-1,3x l'obiettivo per tutti e 3 i profili. **55%** (il lotto e quantizzato e Phantom nel 2025 aveva 0,01 lotti).
- P2 MaxBotOro idem. **60%**.
- P3 DD v2 proporzionale al fattore (cancello 2) per tutti i set. **45%**.
- P4 Phantom ALTO peggior giorno chiuso < 4%. **75%**; MaxBotOro ALTO < 4%. **85%**.
- P5 PF per anno resta quello di R38 entro +-0,15 (il lotto non cambia il segnale). **70%**.
- P6 Il PF del 2018 di MaxBotOro resta sotto 1,3. **80%**.
- P7 Tick: PF Phantom MEDIO >= 1,15 e rapporto >= 0,75. **70%**; MaxBotOro >= 1,15 con >= 15 op. **60%**.

## Limiti
Set di Wim (in campione), 1 minuto per i 4 anni, DD chiuso+equity del report, giorno peggiore senza flottante, un solo carico di lotti per profilo; nessun consiglio su taglie. Se un set non passa si fa una v3, non si cambia soglia.
