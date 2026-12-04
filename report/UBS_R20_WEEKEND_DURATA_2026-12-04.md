# R20: durata posizioni e weekend dei 32 set oro H1/H4 (04/12/2026)
Dai report R20 (1 minuto, 7 anni, set originali). Script `backtest_pipeline/ubs_r20_weekend.py`, dati `UBS_NOTTE/R20_WEEKEND_2026-12-04.csv`. Abbinamento ingresso/uscita FIFO (approssimato), 'weekend' = posizione aperta attraverso un sabato.
Primi 6 di R20: K035 MT5_A 4,0% weekend (mediana 0,1 h, p90 10,8 h); K033 MT4A 4,8% (0,1 h; 12,6 h); K064 strategy4 H4 10,6% (5,0 h; 59 h); K030 basa 0,8% (0,4 h; 4,3 h); K015 Till H4 0,6% (0,4 h; 2,3 h); K014 Till H1 0,8% (0,5 h; 3,6 h).
Altri a basso weekend (<= 3%): K024-K029, K031, K057, K065, K066. Alti (> 10%): K045-K051, K053-K056, K037 (33%, PF 0,92).
Lettura: i primi 6 sono quasi tutti intraday (mediana minuti), ma un 1-5% attraversa il weekend e K064 oltre il 10%: per FTMO Standard serve la chiusura del venerdi (da verificare nei parametri UBS o con un gestore). Non misurato l'effetto della chiusura sul PF.
