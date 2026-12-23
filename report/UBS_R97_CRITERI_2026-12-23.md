# UBS R97 - gli altri 7 ORB Master (DAX_M15_f, US500_M15_a/d, USTEC_M15_g, US30_M15_c/f/h) con l'OROLOGIO CORRETTO: criteri e previsioni scritti PRIMA (23/12/2026)

**Perche:** R75 (17/12) ha rifatto 4 ORB Master con l'orologio giusto: 0 candidati, ma DAX_a replicava Wim nei primi 9 mesi del 2025 (tick PF 2,02) e poi decadeva. In R22/R30/R64/R92 gli altri ORB Master erano stati provati con l'orologio sbagliato o esclusi (US30_M15_f/h e US500_M15_a/d/DAX_M15_f mai misurati; US30_M15_c visto solo a tick sbagliato). R97 completa la famiglia con lo stesso metodo di R75. Nessun cancello cambia.

**Orologio (identico a R75):** i set sono scritti per un server tipo IC/FTMO (GMT+2 con ora solare USA, GMT+3 con ora legale USA = New York +7); il BCM e GMT+1 fisso. Versione **A = tutti gli orari -1 h** (vale con ora solare USA), **B = -2 h** (ora legale USA). Ogni versione gira su tutto il periodo; in analisi si tengono le operazioni della versione giusta per data d'ingresso (ora legale USA 2024: 10/03-03/11; 2025: 09/03-02/11; 2026: 08/03-01/11).
**Set (V9.8_5, parametri uguali agli originali, solo finestre cambiate; `UBS_R97_SET.zip`, 14 file):** `DAXf_A/B` (DAX_M15_f, 09:00-10:30), `US5a_A/B` (US500_M15_a, 15:30-17:00), `US5d_A/B` (US500_M15_d), `UTEg_A/B` (USTEC_M15_g), `US3c_A/B`, `US3f_A/B`, `US3h_A/B` (US30_M15_c/f/h). Simboli `D30EUR_T`, `SPXUSD_T`, `NASUSD_T`, `U30USD_T` (tick size 0,1: stesso clone di R60/R92). Lotto 0,1, deposito 80.000.
**Passate (28, `UBS_NOTTE/JOBS_R97.csv`):** per ogni set e versione 1 minuto 2024.01.01-2026.11.13 (dati dei cloni dal 26/09/2024) e tick reali 2025.01.01-2026.11.13.

## Cancelli (soglie invariate rispetto a R75/R30; sulle operazioni unite per data)
0. **Controllo dell'orologio (diagnostico):** >= 95% degli ingressi dentro la finestra IC: DAX 08:00-09:30 CET, USA 08:30-10:00 New York. Se fallisce per un set, quel set non e giudicabile.
1. >= 50 operazioni a tick 2025-26 e >= 100 a 1 minuto 2024-26.
2. PF tick >= 1,15; PF 1 minuto 2024-26 >= 1,20; rapporto PF tick / PF 1 minuto (stessa finestra 2025-26) >= 0,75.
3. DD equity a tick <= 1,5 x il DD a 1 minuto.
4. Candidato = tutti i cancelli. Resta da confermare (26 mesi, set di Wim con IS 2020-2023, nessun hold-out lungo); non e una promozione. Il DAX_a di R75 e fuori da questo giro (gia misurato).

## Riferimenti esterni (non sono cancelli)
Telegram (report di terzi, tick reali): DAX ORB a/c 2018-2025 PF 1,79/1,73; US500 Daily a/f 2018-25 PF 1,49/1,86 (non confrontabili: broker e periodo diversi). R75: DAX_a tick 2025-26 1,07, DAX_c 0,81, US500_c 0,90, USTEC_a 0,92.

## Previsioni (prima dei numeri)
P1 il controllo dell'orologio passa per tutti e 7 i set: 80%. P2 almeno 1 dei 7 set supera tutti i cancelli: 30%. P3 almeno 3 su 7: 5%. P4 DAX_f ripete lo schema di DAX_a (PF tick 2025-01..09 >= 1,5 e 2025-10..2026-11 < 1,0): 35%. P5 i 3 US30 (c, f, h) hanno PF tick >= 1,0: 40%. P6 almeno 1 US500 (a o d) ha PF tick >= 1,15: 30%. P7 USTEC_g PF tick >= 1,15: 25%. P8 in media il PF a 1 minuto supera quello a tick (rapporto tick/1 minuto < 1): 75%. P9 la versione giusta per data ha PF migliore di quella sbagliata nel 70% dei set: 60%.
Limiti attesi: 26 mesi, un solo regime; set ottimizzati da Wim su altri periodi/broker; cloni BCM con spread BCM; i tre US30 sono varianti vicine fra loro (correlazione probabile alta); contatore prove famiglia ORB Master +14 set-versione (28 passate).
