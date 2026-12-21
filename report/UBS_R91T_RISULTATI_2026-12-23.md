# UBS R91T - sonda 2 petrolio: risultati (23/12/2026, zip ANNO_ORO_GRADINI_UBSR91T_20261221_2103)

3/3 passate eseguite (USOIL, 1 minuto, 2025-01-01..2025-04-01, deposito 100000, lotto 0,1).

| Passata | Set | Operazioni | PF | Netto | Giornale |
|---|---|---|---|---|---|
| T1 | P02 (H1/H12) con sabato e domenica 00:00-00:01 | 0 | - | 0 | nessun errore |
| T2 | P01 (D1) con sabato e domenica 00:00-00:01 | 0 | - | 0 | nessun errore |
| T3 | P13 (H4, com'e) | 26 | 0,33 | -205 | 1 modifica ordine fallita "Market closed" (22:55 del 24/02) |

**Esito:** l'errore "Start time must be less than end time for day 5/6" e SPARITO in T1 e T2 (la correzione 00:00 -> 00:01 lo toglie), ma i due set youknowho restano a **0 operazioni** su un trimestre. P13 opera (26 operazioni, PF 0,33 in 3 mesi, non giudicato): il resto del pacchetto, la riga e USOIL funzionano.
**Non posso dire se T1/T2 a 0 operazioni siano un difetto del set o semplicemente nessun segnale in 3 mesi** (P02 usa struttura H12 con L=8, P01 D1 con L=20 e countback 164: poche rotture per costruzione). Il trimestre e troppo corto per decidere. Strada decisa: rilancio di R91 sull'intera finestra 2024-01..2026-11 con lo zip dei 12 youknowho corretti (unica modifica: SaturdayEnd e SundayEnd 00:00 -> 00:01, dichiarata, non piu "come consegnati"); se a 35 mesi restano a 0, sono non misurabili e si chiudono come tali.

Previsioni (R91T_CRITERI): P1 T1 > 0 (70%) SBAGLIATA; P2 T2 > 0 (50%) SBAGLIATA; P3 T3 > 0 (55%) giusta; P4 errore sparito in T1 e T2 (80%) giusta. **2/4.**
Limiti: 3 mesi, P02 e P01 rappresentano 2 dei 12 youknowho. Contatore prove petrolio invariato (diagnosi, non misura).
