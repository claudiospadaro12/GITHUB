# UBS R20 - 32 SET ORO H1/H4 SU 7 ANNI DI REGIMI DIVERSI (criteri e previsioni scritti PRIMA dei numeri, 03/12/2026)
Richiesta di Claudio: rifare i test per regime sugli anni usati mesi fa (2013 ribasso, 2018 laterale, 2020 volatilita/rialzo, 2025 rialzo) piu 3 anni (2015, 2022, 2021). 7 anni x 32 set = 224 passate.
Set: `UBS_NOTTE/CANDIDATI_R20_ORO_H1H4.csv` (i 32 gia 'confermati' a tick 2025-26 in R1b), tali e quali, deposito 100000, lotto 0,1, 1 minuto (Modello 1), EA UBS 9.5. Zip dei set: UBS_R1B_SET.zip (lo stesso di R1b). Jobs: `UBS_NOTTE/JOBS_R20.csv`. Anni: 2013, 2015, 2018, 2020, 2021, 2022, 2025 (anno intero).
Regimi (conoscenza generale, non verificata sui dati): 2013 ribasso forte, 2015 ribasso, 2021 calo, 2018 e 2022 laterali, 2020 e 2025 rialzo.

## Cancelli per set (soglie non abbassate; margine perche il 1 minuto gonfia i set veloci 1,2-3x)
1. Almeno 100 operazioni totali sui 7 anni.
2. PF raggruppato su tutti i 7 anni >= 1,30.
3. PF raggruppato sui 4 anni ostili (2013, 2015, 2018, 2022) >= 1,10 (il 2021 e di controllo).
4. Almeno 5 anni su 7 con netto positivo.
5. Punteggio = min(PF ostili raggruppato, PF 2020+2025 raggruppato); si ordinano i set per punteggio.
Famiglie: massimo 2 set per famiglia (stessa serie o stesso autore, es. MT5_longterm_*); si tengono i primi 6 per punteggio.

## Previsioni
- P1: al massimo il 40% dei 32 set passa il cancello 3 (i set da trend perdono nel laterale/ribasso) - 65%.
- P2: PF 2025 > PF 2013 per almeno l'80% dei set - 85%.
- P3: PF 2025 a 1 minuto >= 1,2 volte il PF tick 2025-26 di R1b in mediana (inflazione 1 minuto) - 70%.
- P4: dopo il taglio per famiglia restano al massimo 5 set - 70%.
- P5: nel 2013 (ribasso) piu della meta dei set ha netto negativo - 60%.

## Limiti
Replica dei set cosi come sono; 1 minuto non tick; anno singolo = poche operazioni (10-40), quindi si giudica sul raggruppato; regimi da conoscenza generale; set di terzi (nessun magic/commento propri prima del risultato); weekend e hard SL da controllare dopo.
Il PC: la riga ha la guardia selettiva e si ferma da sola se il terminale PRINCIPALE BCM e aperto (cioe se R19 e ancora in corso). Va lanciata dopo la fine di R19.
