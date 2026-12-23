# Comune per lo stress test del laterale e l'hedge sull'oro (23/12/2026). Dati: M1 oro FTMO, report del tester (liste dei trade).
import glob,re,os,collections,datetime as dt,subprocess
import numpy as np, pandas as pd
W='/tmp/claude-0/s/543974571352/scratchpad/orolat/'
REPO='/home/user/GITHUB/'
def num(x): return float(x.replace(' ','').replace('\xa0',''))
RX=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def nth_sunday(y,mo,n):
    d=dt.date(y,mo,1); s=[d+dt.timedelta(i) for i in range(31) if (d+dt.timedelta(i)).month==mo and (d+dt.timedelta(i)).weekday()==6]; return s[n]
_dst={}
def us_dst_bcm(t):
    y=t.year
    if y not in _dst: _dst[y]=(dt.datetime.combine(nth_sunday(y,3,1),dt.time(7)),dt.datetime.combine(nth_sunday(y,11,0),dt.time(6)))
    u=t-dt.timedelta(hours=1); a,b=_dst[y]; return a<=u<b
def to_ftmo(t):  # ora BCM (UTC+1 fisso) -> ora server FTMO (NY+7: UTC+3 con ora legale USA, UTC+2 altrimenti)
    return t-dt.timedelta(hours=1)+dt.timedelta(hours=3 if us_dst_bcm(t) else 2)
def trades_from_htm(h):
    t=open(h,'rb').read().decode('utf-16'); opens=collections.defaultdict(list); out=[]
    for m in RX.finditer(t):
        ts=dt.datetime.strptime(m.group(1),'%Y.%m.%d %H:%M:%S'); typ,dr=m.group(2),m.group(3)
        vol=float(m.group(4)); px=float(m.group(5)); g=m.groups(); net=sum(num(x) for x in g[5:]); swp=num(g[6])
        if dr=='in': opens[typ].append((ts,px,vol))
        else:
            k='sell' if typ=='buy' else 'buy'
            e,epx,ev=opens[k].pop(0) if opens[k] else (ts,px,vol)
            out.append(dict(entry=e,exit=ts,dir=k,epx=epx,xpx=px,vol=ev,net=net,swap=swp))
    return pd.DataFrame(out)
def exit_stop(setpath):
    t=subprocess.run(['iconv','-f','UTF-16','-t','UTF-8',setpath],capture_output=True).stdout.decode('utf-8','ignore').replace('\r','')
    m=re.search(r'^Exit_stop=([\d.]+)',t,re.M); return float(m.group(1))*0.01   # punti oro 0,01 -> USD
def load_m1():
    fr=[]
    for f in sorted(glob.glob(W+'oro/XAU_M1_*.csv')):
        d=pd.read_csv(f,sep=';'); d['time']=pd.to_datetime(d['time'],format='%Y.%m.%d %H:%M'); fr.append(d)
    d=pd.concat(fr).drop_duplicates('time').set_index('time').sort_index(); return d
def er20(m1):
    cl=m1.close.groupby(m1.index.date).last(); cl.index=pd.to_datetime(cl.index)
    a=cl.values; n=len(a); er=np.full(n,np.nan)
    ab=np.abs(np.diff(a,prepend=a[0]))
    cs=np.cumsum(ab)
    for i in range(21,n):
        # dati fino al giorno prima (i-1): |C[i-1]-C[i-21]| / sum_{j=i-20}^{i-1}|C[j]-C[j-1]|
        s=cs[i-1]-cs[i-21]
        er[i]=abs(a[i-1]-a[i-21])/s if s>0 else np.nan
    return pd.Series(er,index=cl.index)
LEGS_UBS=[('GoldenCla','R25','T02B','R20_SET_NOSTRI_V3/GoldenCla_MEDIO.set'),('GoldenMax','R25','T04B','R20_SET_NOSTRI_V3/GoldenMax_MEDIO.set'),
 ('GoldenTommy','R25','T06B','R20_SET_NOSTRI_V3/GoldenTommy_MEDIO.set'),('GoldenLory','R25','T08B','R20_SET_NOSTRI_V3/GoldenLory_MEDIO.set'),
 ('GoldenNiky','R25','T10B','R20_SET_NOSTRI_V3/GoldenNiky_MEDIO.set'),('GoldenEmily','R25','T12B','R20_SET_NOSTRI_V3/GoldenEmily_MEDIO.set'),
 ('ArtuGolden','R37','S1MB','R37_SET_NOSTRI/ArtuGolden_MEDIO.set'),('ZoeGoldie','R37','S2MB','R37_SET_NOSTRI/ZoeGoldie_MEDIO.set'),
 ('StefyGold','R37','S3MB','R37_SET_NOSTRI/StefyGold_MEDIO.set'),('GoldHarbor','R37','S4MB','R37_SET_NOSTRI/GoldHarbor_MEDIO.set'),
 ('MaxGold','R37','S5MB','R37_SET_NOSTRI/MaxGold_MEDIO.set'),('ClauOro','R37','S6MB','R37_SET_NOSTRI/ClauOro_MEDIO.set')]
def load_legs():
    fr=[]
    for name,rd,job,sp in LEGS_UBS:
        h=glob.glob(W+'corr/UBS%s/UBS%s_%s_*/*/report/*.htm'%(rd,rd,job))[0]
        d=trades_from_htm(h); d['leg']=name; d['S']=exit_stop(REPO+'forward_demo/'+sp); d['tipo']='UBS'; fr.append(d)
    for name,files in (('GoldichiClau',['EA_ICHIMOKUVEN_20261202_213517/ICHIMOKUVEN_M1LUNGO_20261202_213517.htm','EA_ICHIMOKUVEN_20261202_213517/ICHIMOKUVEN_TICK_20261202_213517.htm']),
                       ('GoldenZoe',['EA_EAF_RUN_pilota1_20261201_0022/P1_ORIG_OOS.htm','EA_EAF_RUN_pilota1_20261201_0022/P1_ORIG_HO.htm']),
                       ('GoldenArtu',['EA_GOLDENARTU_20261201_131027/GOLDENARTU_TICK_20261201_131027.htm'])):
        for f in files:
            d=trades_from_htm(W+'corr/'+f); d['leg']=name; d['S']=np.nan; d['tipo']='NOSTRO'; fr.append(d)
    T=pd.concat(fr).sort_values(['leg','exit']).reset_index(drop=True)
    return T
def pf(v):
    v=np.asarray(v,float); g=v[v>0].sum(); l=-v[v<0].sum(); return g/l if l>0 else (np.inf if g>0 else np.nan)
def maxdd(v):
    c=np.cumsum(v); return float((np.maximum.accumulate(np.r_[0,c])[1:]-c).max()) if len(c) else 0.0
def maxcl(v):
    mx=cur=0
    for x in v:
        cur=cur+1 if x<0 else 0; mx=max(mx,cur)
    return mx
