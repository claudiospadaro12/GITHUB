# Gap dell'oro: risultati (30/11/2026)

Criteri scritti prima: `GOLDEN_GAP_CRITERI_2026-11-30.md`. Script `backtest_runner/simulatore/gold_gap.py`, griglia `GOLDEN_GAP_GRIGLIA_2026-11-30.csv`, cluster `GOLDEN_GAP_CLUSTER_2026-11-30.csv`. Oro M1 FTMO 2004-26, 72 celle (weekend 1.129 eventi, pausa giornaliera 3.932).

**Verdetto (cancelli scritti prima, costo 0,80 USD/oz): 0 celle e 0 cluster passano.**

PF mediano per famiglia e direzione (IS 2004-14 / OOS 2015-22): pausa giornaliera fade 0,86 / 1,12; pausa giornaliera continuazione 0,32 / 0,41; weekend fade 0,75 / 0,86; weekend continuazione 0,68 / 0,52.

**Cosa e emerso (descrittivo, non nuove prove):** la continuazione del gap perde sempre (il gap tende a rientrare). A costo ZERO il fade della pausa giornaliera ha PF IS 1,47 / OOS 1,61 mediano (14 celle e 3 cluster passerebbero): c'e un effetto lordo reale, ma i costi lo consumano. Sensibilita al costo del fade della pausa giornaliera (PF mediano IS / OOS): costo 0,35 USD: 1,12 / 1,35 (2 celle isolate passano, 0 cluster); 0,50: 1,02 / 1,26 (0 celle); 0,65: 0,94 / 1,18; 0,80: 0,86 / 1,12. Lo spread misurato alla riapertura nei dati e circa 0,27-0,31 USD nel 2015-26 (circa 30% sopra il normale; nel 2004-14 il campo spread e 0, quindi non misurabile): ingresso piu uscita piu commissione stanno intorno a 0,5-0,6 USD, dove nessuna cella passa. La sensibilita al costo e un'analisi post hoc: non sposta il verdetto.

**Previsioni:** P1 (al massimo 2 celle passano) giusta (0). P2 (fade del weekend con target = gap ha PF > 1,1 nel 2004-14) **sbagliata** (0,82 con E3; il fade del weekend e il meno efficace). P3 (nessun vantaggio nella pausa giornaliera) **in parte sbagliata**: c'e un vantaggio lordo ma non sopravvive ai costi. P4 giusta.

**Limiti:** ingresso all'apertura della prima barra (nessuno slittamento oltre il costo), spread storico incompleto prima del 2015, costo stimato; il fade della pausa e lordo credibile ma di piccola taglia per operazione (gap mediano 0,03 ATR giornaliero).

**Conclusione:** famiglia gap CHIUSA come EA (72 prove, 0 candidati). L'effetto lordo del fade della pausa giornaliera resta una curiosita: servirebbe uno spread alla riapertura < 0,2 USD (non e il caso su FTMO/BCM) per diventare utile. Prossime famiglie sull'oro: compressione H4/H1 e pullback nel trend.
