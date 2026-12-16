# Midas V4 col CICLO VERO (PL_CICLO_HTF_V08_8 esportato dal tester BCM). Criteri: report/MIDA_CICLO_VERO_CRITERI_2026-12-16.md
import sys, glob, math, time, json
import numpy as np, pandas as pd
DIR = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/543974571352/scratchpad/oro/x'
OUT = sys.argv[2]
GD = sys.argv[3]
T0 = time.time()
def lg(*a):
    print(*a, flush=True)
# ---------- dati
fr = []
for y in range(2017, 2027):
    d = pd.read_csv(f'{DIR}/XAU_M1_{y}.csv', sep=';')
    fr.append(d)
m1 = pd.concat(fr)
m1['time'] = pd.to_datetime(m1['time'], format='%Y.%m.%d %H:%M')
m1 = m1.drop_duplicates('time').sort_values('time').reset_index(drop=True)
m1 = m1[m1.time >= '2017-07-01'].reset_index(drop=True)
N = len(m1); lg('barre M1', N, m1.time.iloc[0], m1.time.iloc[-1], round(time.time() - T0))
tt = m1.time.values.astype('datetime64[m]')
O = m1.open.values; H = m1.high.values; L = m1.low.values; C = m1.close.values
mod = (m1.time.dt.hour * 60 + m1.time.dt.minute).values
day = (m1.time.dt.year * 10000 + m1.time.dt.month * 100 + m1.time.dt.day).values
year = m1.time.dt.year.values
def agg(mins):
    r = m1.set_index('time')[['open', 'high', 'low', 'close']].resample(f'{mins}min').agg({'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last'}).dropna()
    r['closet'] = (r.index + pd.Timedelta(minutes=mins)).values
    return r
def stoch(d, K, S):
    hh = d.high.rolling(K).max(); ll = d.low.rolling(K).min()
    return ((d.close - ll) / (hh - ll) * 100).rolling(S).mean()
PS = [(5, 3, 4.1), (14, 3, 2.5), (45, 14, 1.0), (75, 20, 4.0)]
def cycle(d):
    c = sum(w * stoch(d, K, S) for K, S, w in PS) / sum(p[2] for p in PS)
    return (c - c.rolling(9).mean()) * 1.37
def pivot_trend(d):
    h = d.high.values; l = d.low.values; n = len(d)
    tr = np.zeros(n, dtype=np.int8)
    ph = []; pl = []
    for k in range(n):
        j = k - 2
        if j >= 2:
            if h[j] > h[j - 1] and h[j] > h[j - 2] and h[j] >= h[j + 1] and h[j] >= h[j + 2]: ph.append(h[j])
            if l[j] < l[j - 1] and l[j] < l[j - 2] and l[j] <= l[j + 1] and l[j] <= l[j + 2]: pl.append(l[j])
        if len(ph) >= 2 and len(pl) >= 2:
            if ph[-1] > ph[-2] and pl[-1] > pl[-2]: tr[k] = 1
            elif ph[-1] < ph[-2] and pl[-1] < pl[-2]: tr[k] = -1
    return tr
dec = tt + np.timedelta64(1, 'm')   # istante di decisione = chiusura della barra M1
def mapto(d, series):
    ct = d.closet.values.astype('datetime64[m]')
    idx = np.searchsorted(ct, dec, side='right') - 1
    ok = idx >= 0
    out = np.full(N, np.nan); out[ok] = np.asarray(series)[idx[ok]]
    return out
d5 = agg(5); d15 = agg(15); d60 = agg(60)
cy1 = cycle(m1.rename(columns={})).values
cy5 = mapto(d5, cycle(d5).values); cy15 = mapto(d15, cycle(d15).values)
tr15 = mapto(d15, pivot_trend(d15)); tr60 = mapto(d60, pivot_trend(d60))
rc1, rc5, rc15 = cy1.copy(), cy5.copy(), cy15.copy()   # ricostruzione (per confronto)
def realser(tf, idx):
    c = pd.read_pickle(f'{GD}/cy_{tf}.pkl').drop_duplicates('ft').set_index('ft')['b0']
    return c.reindex(idx).values
cy1 = realser('M1', m1.time)
cy5 = mapto(d5, realser('M5', d5.index)); cy15 = mapto(d15, realser('M15', d15.index))
CY_RECON = (rc1, rc5, rc15)

lg('--- G0c copertura e concordanza di segno ---')
_w = {'W6':(450,600),'S7':(480,600),'A':(450,480),'B':(600,660),'C':(510,630),'D':(450,570)}
for k,(a,b) in _w.items():
    sel=(mod>=a)&(mod<b)&(year>=2018)
    cov=[float(np.mean(~np.isnan(x[sel]))*100) for x in (cy1,cy5,cy15)]
    allc=float(np.mean(~np.isnan(cy1[sel])&~np.isnan(cy5[sel])&~np.isnan(cy15[sel]))*100)
    ag=[]
    for r,v in zip(CY_RECON,(cy1,cy5,cy15)):
        ok=sel&~np.isnan(v)&~np.isnan(r)&(v!=0); ag.append(float(np.mean(np.sign(r[ok])==np.sign(v[ok]))*100))
    lg(f'{k}: copertura M1 {cov[0]:.2f} M5 {cov[1]:.2f} M15 {cov[2]:.2f} tutti {allc:.2f} | concordanza segno recon/vero M1 {ag[0]:.1f} M5 {ag[1]:.1f} M15 {ag[2]:.1f}')

def slope(x): s = np.full(N, np.nan); s[1:] = np.sign(np.diff(x)); return s
# pendenza dei cicli HTF: confronto della barra HTF chiusa con la precedente
def htf_slope(d):
    v = cycle(d).values; s = np.full(len(v), np.nan); s[1:] = np.sign(np.diff(v)); return s
sl1 = slope(cy1); sl5 = mapto(d5, htf_slope(d5)); sl15 = mapto(d15, htf_slope(d15))
lg('cicli e trend pronti', round(time.time() - T0))
def ema(x, n): return pd.Series(x).ewm(span=n, adjust=False).mean().values
def supertrend(p, m):
    tr = np.maximum(H - L, np.maximum(np.abs(H - np.roll(C, 1)), np.abs(L - np.roll(C, 1)))); tr[0] = H[0] - L[0]
    atr = pd.Series(tr).ewm(alpha=1.0 / p, adjust=False).mean().values
    hl2 = (H + L) / 2; ub = (hl2 + m * atr).tolist(); lb = (hl2 - m * atr).tolist(); cl = C.tolist()
    fu = ub[:]; fl = lb[:]; dr = [1] * N
    for i in range(1, N):
        fu[i] = ub[i] if (ub[i] < fu[i - 1] or cl[i - 1] > fu[i - 1]) else fu[i - 1]
        fl[i] = lb[i] if (lb[i] > fl[i - 1] or cl[i - 1] < fl[i - 1]) else fl[i - 1]
        if dr[i - 1] == 1: dr[i] = -1 if cl[i] < fl[i] else 1
        else: dr[i] = 1 if cl[i] > fu[i] else -1
    return np.array(dr, dtype=np.int8)
def sar(step, mx):
    h = H.tolist(); l = L.tolist(); nxt = [0.0] * N; up = [1] * N
    cur = l[0]; af = step; ep = h[0]; u = True
    for i in range(1, N):
        if u and l[i] <= cur:
            u = False; n_ = ep; ep = l[i]; af = step
        elif (not u) and h[i] >= cur:
            u = True; n_ = ep; ep = h[i]; af = step
        else:
            if u and h[i] > ep: ep = h[i]; af = min(af + step, mx)
            if (not u) and l[i] < ep: ep = l[i]; af = min(af + step, mx)
            n_ = cur + af * (ep - cur)
            if u: n_ = min(n_, l[i], l[i - 1])
            else: n_ = max(n_, h[i], h[i - 1])
        nxt[i] = n_; up[i] = 1 if u else -1; cur = n_
    return np.array(nxt), np.array(up, dtype=np.int8)
cache = {}
def get_st(p, m):
    k = ('st', p, m)
    if k not in cache: cache[k] = supertrend(p, m)
    return cache[k]
def get_sar(s):
    k = ('sar', s)
    if k not in cache: cache[k] = sar(s, 0.2)
    return cache[k]
def get_ema(n):
    k = ('ema', n)
    if k not in cache: cache[k] = ema(C, n)
    return cache[k]
Ol = O.tolist(); Hl = H.tolist(); Ll = L.tolist(); Cl = C.tolist(); modl = mod.tolist(); dayl = day.tolist()
# ---------- gestione di un trade
def trade(i, d, sar_n, R, entry, cost, scale, partial=True, tp=3.0):
    """i = barra di segnale; entrata a Ol[i+1]. d=+1 long, -1 short. Ritorna (R netto, aperta fino a indice)."""
    stop = entry - d * R; tg = entry + d * tp * R; one = entry + d * R
    part = False; rem = 1.0; res = 0.0
    j = i + 1
    while True:
        if j >= N - 1: return res + rem * d * (Cl[j] - entry) / R - cost / R, j
        if modl[j] >= CLOSEM and j > i + 1:
            ex = Ol[j]; return res + rem * d * (ex - entry) / R - cost / R, j
        if dayl[j] != dayl[i + 1]:
            ex = Cl[j - 1]; return res + rem * d * (ex - entry) / R - cost / R, j - 1
        o, h, l, c = Ol[j], Hl[j], Ll[j], Cl[j]
        if d == 1:
            if l <= stop and not (part and False):
                ex = min(o, stop); return res + rem * (ex - entry) / R - cost / R, j
            if partial and (not part) and h >= one:
                part = True; res += 0.5 * 1.0; rem = 0.5; stop = max(stop, entry)
                if l <= stop: return res + rem * (stop - entry) / R - cost / R, j
            if h >= tg:
                ex = max(o, tg); return res + rem * (ex - entry) / R - cost / R, j
            if part: stop = max(stop, sar_n[j])
        else:
            if h >= stop:
                ex = max(o, stop); return res + rem * (entry - ex) / R - cost / R, j
            if partial and (not part) and l <= one:
                part = True; res += 0.5 * 1.0; rem = 0.5; stop = min(stop, entry)
                if h >= stop: return res + rem * (entry - stop) / R - cost / R, j
            if l <= tg:
                ex = min(o, tg); return res + rem * (entry - ex) / R - cost / R, j
            if part: stop = min(stop, sar_n[j])
        j += 1
CLOSEM = 1140
DOW = m1.time.dt.dayofweek.values
DOWOK = np.ones(N, dtype=bool)
INW = ((mod >= 600) & (mod < 810)) | ((mod >= 900) & (mod < 1110))   # minuto di apertura della barra
def build(par):
    st = get_st(par['stp'], par['stm']); sn, su = get_sar(par['sarstep'])
    e9, e21, e50 = (get_ema(n) for n in par['ema']); e200 = get_ema(200)
    flip = np.zeros(N, dtype=bool); flip[1:] = su[1:] != su[:-1]
    up_o = (e9 > e21) & (e21 > e50); dn_o = (e9 < e21) & (e21 < e50)
    mode = par['cyc']
    if mode == 'none': cl = cs = np.ones(N, dtype=bool); cL = cS = np.ones(N, dtype=bool)
    elif mode == 'sign3': cL = (cy1 > 0) & (cy5 > 0) & (cy15 > 0); cS = (cy1 < 0) & (cy5 < 0) & (cy15 < 0)
    elif mode == 'sign2': cL = (cy1 > 0) & (cy15 > 0); cS = (cy1 < 0) & (cy15 < 0)
    elif mode == 'slope3': cL = (sl1 > 0) & (sl5 > 0) & (sl15 > 0); cS = (sl1 < 0) & (sl5 < 0) & (sl15 < 0)
    base_in = np.zeros(N, dtype=bool); base_in[:-1] = (INW & DOWOK)[1:]
    L_state = (st == 1) & up_o & (tr15 == 1) & (tr60 == 1) & base_in
    S_state = (st == -1) & dn_o & (tr15 == -1) & (tr60 == -1) & base_in
    return dict(sn=sn, su=su, flip=flip, e200=e200, L_state=L_state, S_state=S_state, cL=cL, cS=cS)
def run(par, cost=0.35, partial=True, tp=3.0, cap=3.0, mincap=0.5, signals=None, with_stats=False, fixed=False):
    B = build(par) if signals is None else signals
    sn, su = B['sn'], B['su']
    sigL = np.nonzero(B['flip'] & (su == 1) & B['L_state'] & B['cL'])[0]
    sigS = np.nonzero(B['flip'] & (su == -1) & B['S_state'] & B['cS'])[0]
    sig = sorted([(int(i), 1) for i in sigL] + [(int(i), -1) for i in sigS])
    trades = []; busy = -1; skipcap = 0; nsig = 0
    for i, d in sig:
        if i <= busy or i + 1 >= N - 1: continue
        if tt[i + 1] != tt[i] + np.timedelta64(1, 'm'): continue
        nsig += 1
        entry = Ol[i + 1]; scale = 1.0 if fixed else entry / 3650.0
        stop = sn[i] - d * 0.10 * scale
        R = d * (entry - stop)
        if R > cap * scale or R < mincap * scale:
            skipcap += 1; continue
        e200 = B['e200'][i]
        if d == 1 and e200 > entry and (e200 - entry) < 3 * R: continue
        if d == -1 and e200 < entry and (entry - e200) < 3 * R: continue
        r, j = trade(i, d, sn, R, entry, cost * scale / scale * 1.0 if False else cost, scale, partial, tp)
        busy = j
        trades.append((int(year[i + 1]), r, R / scale, d, 0.35 / R, tt[i + 1], tt[min(j, N - 1)], R))
    t = pd.DataFrame(trades, columns=['year', 'r', 'Rs', 'd', 'cR', 't_in', 't_out', 'Rusd'])
    return t, dict(nsig=nsig, skipcap=skipcap)
def stats(t, lo, hi):
    x = t[(t.year >= lo) & (t.year <= hi)]
    if len(x) == 0: return dict(n=0)
    gp = x.r[x.r > 0].sum(); gl = -x.r[x.r < 0].sum()
    yr = x.groupby('year').r.sum()
    return dict(n=len(x), pf=round(gp / gl, 3) if gl > 0 else 9.99, sumR=round(x.r.sum(), 1), win=round((x.r > 0).mean() * 100, 1),
                avgR=round(x.r.mean(), 3), yearspos=f'{int((yr > 0).sum())}/{len(yr)}', costR=round((0.35 / (x.Rs * 3650.0 / 3650.0)).median() if False else 0, 3))
PERIODS = {'IS 2018-22': (2018, 2022), 'OOS 2023-24': (2023, 2024), 'HO 2025-26': (2025, 2026)}
BASE = dict(stp=10, stm=3.5, sarstep=0.02, ema=(9, 21, 50), cyc='sign3')

out=[]
def P(x): out.append(x); lg(x)
ORIG=((mod >= 600) & (mod < 810)) | ((mod >= 900) & (mod < 1110))
def W(h0,m0,h1,m1): x=h0*60+m0; y=h1*60+m1; return (mod>=x)&(mod<y)
ALL=np.ones(N,dtype=bool)
CELLS=[('W6 07:30-10:00 srv = 06:30-09:00 IT',W(7,30,10,0),630),('S7 08:00-10:00 srv = 07:00-09:00 IT',W(8,0,10,0),630),('A 07:30-08:00 srv = 06:30-07:00 IT',W(7,30,8,0),510),('B 10:00-11:00 srv = 09:00-10:00 IT',W(10,0,11,0),690),('C 08:30-10:30 srv = 07:30-09:30 IT',W(8,30,10,30),660),('D 07:30-09:30 srv = 06:30-08:30 IT',W(7,30,9,30),600)]
GLOB={}
def block(tag):
  for vn,cyc in [('V4a ciclo','sign3'),('V4c senza','none')]:
    par=dict(BASE,cyc=cyc)
    for cn,inw,cm in CELLS:
        globals()['INW']=inw; globals()['DOWOK']=ALL; globals()['CLOSEM']=cm
        t,info=run(par); tg,_=run(par,cost=0.0); t2,_=run(par,cost=0.70)
        P(f'\n## {tag} {vn} | {cn} | segnali {info["nsig"]} scartati stop {info["skipcap"]}')
        for k,(a,b) in PERIODS.items():
            st_=stats(t,a,b); P(f'  {k}: n {st_.get("n")} PF netto {st_.get("pf")} sumR {st_.get("sumR")} anni+ {st_.get("yearspos")} | LORDO PF {stats(tg,a,b).get("pf")} sumR0 {stats(tg,a,b).get("sumR")} | costi x2 PF {stats(t2,a,b).get("pf")}')
block('STD')
GLOB['done']=1
P('\n## INFORMATIVO costo 0,12 $ (V4a vero)')
for cn,inw,cm in CELLS[:2]:
    globals()['INW']=inw; globals()['DOWOK']=ALL; globals()['CLOSEM']=cm
    t12,_=run(dict(BASE,cyc='sign3'),cost=0.12)
    P(cn+' | '+' | '.join(f'{k}: n {stats(t12,a,b).get("n")} PF {stats(t12,a,b).get("pf")} sumR {stats(t12,a,b).get("sumR")}' for k,(a,b) in PERIODS.items()))

HC_=((O+H+L+C)/4.0); hcl=HC_.tolist(); hol=[0.0]*N; hol[0]=float((O[0]+C[0])/2)
for k in range(1,N): hol[k]=(hol[k-1]+hcl[k-1])/2.0
HO_=np.array(hol); HH_=np.maximum(H,np.maximum(HO_,HC_)); HL_=np.minimum(L,np.minimum(HO_,HC_))
H=HH_; L=HL_; C=HC_; cache.clear()
block('HA')
open(OUT,'w').write('\n'.join(out))
