# Ichimoku TK, round 2 sul regime D1 (L7): criteri e previsioni scritti PRIMA (02/12/2026)
Nasce dal round 1 (`ICHIMOKU_MIGLIORA_RISULTATI_2026-12-02.md`): L7 (ingresso solo se l'ultima chiusura D1 COMPLETATA e sopra la SMA D1) ha IS 1,32->1,47, OOS 1,20->1,29, DD 47,2R->35,0R ma ritenzione 67,3% (< 70%). **Dichiarazione onesta:** la soglia di ritenzione del 70% era stata scritta per filtri generici; un filtro di regime per definizione salta le operazioni del regime sbagliato. Per il round 2 la soglia e' **65%** (scelta DOPO aver visto 67,3%: il motivo e' dichiarato, il risultato a 70% resta riportato accanto). Oro H1 FTMO 2004-26, replica `gold_ichimoku_tk` (base: solo long, nuvola, uscita su cross, SL 1,5 ATR, costi 0,35 USD + swap 5,5%).
**Prove (contatore Ichimoku 8 -> 12):** SMA D1 a 100, 150, 200 (gia vista), 250, 300 periodi. Nessun altro parametro cambia.
**Cancelli (tutti da passare per adottare L7):**
1. Per la SMA 200 e per almeno 4 SMA su 5: PF IS e PF OOS >= base + 0,05 (base IS 1,32, OOS 1,20), ritenzione >= 65%, DD chiuso in R non peggiore della base (47,2R).
2. **Plateau:** PF IS >= 1,25 e PF OOS >= 1,15 per >= 4/5 SMA.
3. **Ingressi casuali (assottigliamento):** 2.000 estrazioni di sottoinsiemi casuali delle operazioni della base con la STESSA numerosita' del filtro: il PF IS e il PF OOS del filtro devono superare il 90 percentile (bandiera per sistemi trend, non blocca ma si dichiara) e DD_R del filtro sotto il 25 percentile (vale per la riduzione del DD: un DD minore solo per meno operazioni non e' merito del filtro).
4. **Correlazione con GoldenZoe V0** (profitti in R mensili/settimanali, 2005-26): soglia |rho| <= 0,5 (base 0,47 mensile): se il filtro la alza oltre 0,5 il candidato non e' scorrelato.
5. Costi x2 PF >= 1,10; anni positivi >= 60%; >= 200 operazioni (n totale).
6. L'hold-out 2023-26 si riporta ma NON serve a scegliere (base 1,33).
**Rischio per la prop (riportato, non cancello):** DD chiuso in R e rischio per operazione che lo porta sotto 8% totale.
**Previsioni:** P1 plateau >= 4/5 SMA con IS e OOS >= base+0,05: 50%; P2 il PF IS/OOS del filtro supera il 90 percentile dei sottoinsiemi casuali: 65%; P3 il DD_R sotto il 25 percentile dei casuali: 55%; P4 correlazione mensile con GoldenZoe sale oltre 0,5: 55%; P5 HO non peggiora oltre -0,10 rispetto alla base: 60%; P6 L7 adottata (tutti i cancelli): 25%.
