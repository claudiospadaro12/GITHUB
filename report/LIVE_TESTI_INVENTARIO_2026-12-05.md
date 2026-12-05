# Trascrizione delle live di Emiliano e Paolo: inventario (05/12/2026)
Zip ricevuto `LIVE_TESTI_20261205_1133.zip` (riga `RIGA_LIVE_TESTO.txt`, faster-whisper modello `small` su CPU, italiano). Testi in `report/LIVE_TESTI_TXT_20261205.zip` (solo .txt con orari + progresso.csv + errori.txt; gli .srt non copiati).

## Numeri
- 139 registrazioni trascritte (220,2 ore di video), 129 con testo utile (~1,35 milioni di parole), 10 praticamente VUOTE, 2 non leggibili.
- Parole chiave (conteggi grezzi, non regole): Supertrend 942, notte/Asia 1.398, DAX 1.114, rischio 760, oro 596, media 200 511, Fibonacci 402, Nasdaq 232, ORB 213, stop loss 144, take profit/target 153, "bulge" 0 (probabile trascrizione sbagliata: Whisper small non conosce il termine).
## Da rifare
VUOTE (audio assente o non decodificato, es. 105 min in 30-41 s): WEBINAR EMILIANO 21.10.26 (9,5 min); LIVE EMILIANO 03.06 (33 min), 12.06 (53 min), 17.06 mattina (80 min), 28.10 (105 min), 06.11 (105 min), 09.11 (13 min); LIVE PAOLO 23.06 (30 min), 14.07 (13 min), 12.11 (15 min).
NON LEGGIBILI (ffmpeg "Invalid data"): LIVE EMILIANO 25.05.26, LIVE PAOLO 15.09.26.
## Limiti
Trascrizione automatica `small`: errori sui termini tecnici e sui numeri; nessun fotogramma (cosa Emiliano mostra a schermo manca). Le regole operative vanno estratte con criteri scritti prima e dichiarando le regole mancanti; non sono ancora state lette.
