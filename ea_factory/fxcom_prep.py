#!/usr/bin/env python3
"""Prepara i dati D1 per la campagna FX/materie prime (08/12/2026): (1) FX D1 dai H1 BCM (barra giornaliera ancorata a +2h: la domenica 22:00 del file diventa lunedi 00:00),
(2) materie prime D1 Yahoo ripulite (close<=0 scartati, barre piatte h==l scartate, h/l riallineati a o/c, inizio dal primo anno con >=90% di barre non piatte)."""
import pandas as pd, numpy as np, os, glob
OUT = '/tmp/claude-0/fxcom'; os.makedirs(OUT, exist_ok=True)
for p in ('EURUSD','GBPUSD','AUDUSD','NZDUSD','USDCAD','USDCHF','EURGBP','USDJPY','EURJPY','GBPJPY'):
    d = pd.read_pickle('/tmp/claude-0/eaf_cache/FX_%s.pkl' % p); d = d[d.index.year >= 2004]; d = d.copy(); d.index = d.index + pd.Timedelta(hours=2)
    r = d.resample('1D').agg({'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last'}).dropna(); r = r[(r.index.day_of_week < 5) & (r.high > r.low)]
    r.index.name = 'date'; r.reset_index().to_csv('%s/FXD_%s.csv' % (OUT, p), sep=';', index=False); print(p, len(r), r.index[0].date(), r.index[-1].date())
for nome in ('Rame','Petrolio_Brent','Petrolio_WTI','Gas_naturale','Gasolio_riscaldamento','Benzina','Mais','Grano','Soia','Caffe','Zucchero','Cacao','Cotone','Oro'):
    d = pd.read_csv('/tmp/claude-0/d1/D1_%s.csv' % nome, sep=';', parse_dates=['date']).set_index('date').sort_index()[['open','high','low','close']]
    d = d[(d.close > 0) & (d.open > 0)]
    if nome == 'Petrolio_WTI': d = d[(d.index < '2020-04-01') | (d.index > '2020-06-30')]
    d['high'] = d[['open','high','low','close']].max(axis=1); d['low'] = d[['open','high','low','close']].min(axis=1)
    ok = (d.high > d.low).groupby(d.index.year).mean(); y0 = next((y for y in ok.index if ok.loc[y:].min() >= 0.9), ok.index[-1]); d = d[(d.index.year >= y0) & (d.high > d.low)]
    d.index.name = 'date'; d.reset_index().to_csv('%s/CMD_%s.csv' % (OUT, nome), sep=';', index=False); print(nome, len(d), d.index[0].date(), 'y0', y0)

# serie di sole chiusure (stagionalita' e rapporti), senza scartare barre piatte: close>0, WTI senza 2020-04..06
for nome in ('Rame','Platino','Palladio','Argento','Petrolio_Brent','Petrolio_WTI','Gas_naturale','Gasolio_riscaldamento','Benzina','Mais','Grano','Soia','Caffe','Zucchero','Cacao','Cotone','Oro'):
    d = pd.read_csv('/tmp/claude-0/d1/D1_%s.csv' % nome, sep=';', parse_dates=['date']).set_index('date').sort_index()[['close']]; d = d[d.close > 0]
    if nome == 'Petrolio_WTI': d = d[(d.index < '2020-04-01') | (d.index > '2020-06-30')]
    d.to_csv('%s/CLS_%s.csv' % (OUT, nome), sep=';')
