# Petrolio: correlazione con la flotta + significativita statistica (criteri e previsioni scritti PRIMA, 26/12/2026)

**Domanda (Claudio 26/12: "parti con correlazione e ingressi casuali").** I 6 set del petrolio (P19, P20, P21, P24, P35, XT207) sono scorrelati dalla flotta? E il loro vantaggio e piu grande del caso?

## Cambiamento dichiarato: il controllo con ingressi casuali NON si puo fare ora
Servirebbero i prezzi M1 del petrolio per rigiocare le uscite (SL, TP, trailing) su ingressi casuali. Nel cloud non ci sono: lo zip del download contiene solo ANNI.csv, i file `OILD_<anno>.csv` stanno sul PC (Common\Files). **Sostituto, dichiarato diverso: bootstrap a blocchi settimanali sulle operazioni di R111 (probabilita che il PF aggregato sia <= 1 e PF al 5 percentile).** Misura se il guadagno e distinguibile dal caso come risultato, non se l'ingresso e meglio di uno casuale. Il controllo vero richiede l'export compatto dei prezzi (riga da preparare, solo se Claudio vuole).

## Metodo
- **Correlazione:** profitti realizzati (per data di chiusura) dei 6 set su `USOILD_T` (blocchi d 2021-01..2024-08 e k 09/2024-11/2026 di R111) contro 21 gambe della flotta (6 Golden, ArtuGolden, ZoeGoldie, StefyGold, GoldHarbor, MaxGold, ClauOro, YenZoe, DowCla, ScalpTommy, DowMax, NasLory, LoryDaq, KiraTsla, ArtuTsla, JackTsla), set MEDIO con venerdi dai report del tester, mensile e settimanale, IC 90% di Fisher. Tre finestre: D (2021-01..2024-08), K (2024-09..2026-10), T = D+K (2021-01..2026-08). Anche contro la somma della flotta (tutta, solo oro, non-oro) e fra i 6 set.
- **Bootstrap:** operazioni di tutti i blocchi a-d (2012-08/2024) e k, raggruppate per settimana di chiusura, 5.000 ricampionamenti; PF aggregato, 5 percentile, P(PF <= 1); anche con costo extra di 1/4 e 1/2 spread (0,1225 e 0,245 USD per operazione).

## Cancelli
- **C1 (scorrelazione):** |rho| < 0,5 (IC 90% basso < 0,5) fra ciascun set e ciascuna gamba, mensile e settimanale, nelle tre finestre; e |rho| < 0,5 con la somma della flotta.
- **C2 (significativita):** P(PF <= 1) < 5% e PF al 5 percentile >= 1,05 a costo 0, per il set; con 1/4 di spread extra PF al 5 percentile >= 1,00.
- Un set passa il C2 solo se il bootstrap lo dice; passare non e promozione ne categoria B.

## Previsioni (probabilita che si verifichino)
| # | Previsione | Prob. |
|---|---|---|
| P1 | nessuna coppia set-gamba ha |rho| >= 0,5 in finestra T (mensile e settimanale) | 80% |
| P2 | il massimo |rho| settimanale e < 0,25 | 75% |
| P3 | la correlazione fra i 6 set del petrolio (mensile, 2012-2026) e >= 0,5 per almeno meta delle coppie | 70% |
| P4 | P24 e P35 hanno rho con la somma della flotta (mensile, T) fra -0,2 e +0,2 | 70% |
| P5 | tutti e 6 passano il C2 a costo 0 | 60% |
| P6 | con 1/4 di spread extra passano il C2 (5 percentile >= 1,00) almeno 4 set su 6 | 40% |
| P7 | P20 e il set con il 5 percentile piu basso | 50% |
