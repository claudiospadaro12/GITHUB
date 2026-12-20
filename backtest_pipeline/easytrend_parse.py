import re,glob,json,math,datetime as dt,statistics as st,sys
def load(f):
    b=open(f,'rb').read(); t=b.decode('utf-16') if b[:2]==b'\xff\xfe' else b.decode('utf-8','ignore')
    t=re.sub(r'<[^>]+>','|',t); t=re.sub(r'\s+',' ',t); return re.sub(r'(\| ?)+','|',t)
def num(s): return float(s.replace(' ','').replace('\u00a0',''))
def g(t,k,pct=False):
    m=re.search(re.escape(k)+r':\|([^|]+)\|',t); return m.group(1) if m else None
def wilson(w,n,z=1.96):
    if n==0: return (0,0)
    p=w/n; d=1+z*z/n; c=p+z*z/(2*n); a=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)); return ((c-a)/d,(c+a)/d)
out={}
for f in sorted(glob.glob('EASYTREND_ET101_*.htm')):
    tag=re.search(r'ET101_(S\d_[A-Z0-9_]+?)_2026',f).group(1)
    t=load(f)
    r={}
    r['q']=g(t,'Qualità dello Storico'); r['pf']=g(t,'Fattore di Profitto'); r['n']=int(g(t,'Numero di Operazioni di Trading Totali'))
    r['net']=num(g(t,'Profitto Totale Netto')); r['ddE']=g(t,'Equità Drawdown Massima'); r['sh']=g(t,'Operazioni di Trading Short (vincenti %)'); r['lo']=g(t,'Operazioni di Trading Long (vincenti %)')
    r['win']=g(t,'Operazioni di Trading in Profitto (% del totale)'); r['avgw']=g(t,'Media operazione di trading in profitto'); r['avgl']=g(t,'Media operazione di trading in perdita')
    r['hold']=g(t,'Tempo medio di tenuta della posizione')
    i=t.find('Ordini|'); j=t.find('Affari|')
    ordtxt=t[i:j]; 
    # righe ordini: split a ogni data
    parts=re.split(r'\|(?=\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d\|\d+\|EURUSD)',ordtxt)
    types={}; sls=[]
    for p in parts[1:]:
        c=p.split('|')
        if len(c)>5: types[c[3]]=types.get(c[3],0)+1
    r['ordtypes']=types
    dtx=t[j:]
    parts2=re.split(r'\|(?=\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d\|\d+\|EURUSD)',dtx)
    trades=[]; cur=None
    for p in parts2[1:]:
        c=p.split('|')
        tm,dl,sy,ty,di,vol,px,od,co,sw,pr,ba=c[:12]; cm=c[12] if len(c)>12 else ''
        T=dt.datetime.strptime(tm,'%Y.%m.%d %H:%M:%S')
        if di=='in': cur=dict(t0=T,side=('L' if ty=='buy' else 'S'),vol=float(vol),px0=float(px),co=num(co),cm=cm)
        elif cur:
            cur['t1']=T; cur['px1']=float(px); cur['pnl']=num(pr)+num(co)+num(sw)+cur['co']; cur['sw']=num(sw); cur['co']+=num(co); cur['ex']=(cm.split(' ')[0] if cm else 'chiusura'); trades.append(cur); cur=None
    r['trades']=trades
    # statistiche
    def pf(ts):
        gp=sum(x['pnl'] for x in ts if x['pnl']>0); gl=-sum(x['pnl'] for x in ts if x['pnl']<0); return gp/gl if gl>0 else float('nan')
    r['pfcalc']=pf(trades)
    for sd in 'LS':
        ts=[x for x in trades if x['side']==sd]; r['pf'+sd]=pf(ts); r['n'+sd]=len(ts); r['w'+sd]=sum(1 for x in ts if x['pnl']>0)
    w=sum(1 for x in trades if x['pnl']>0); r['w']=w; r['wil']=wilson(w,len(trades))
    wk=0
    for x in trades:
        d=x['t0'].date(); e=x['t1'].date()
        sat=d+dt.timedelta(days=(5-d.weekday())%7)
        if sat<=e and x['t1']>dt.datetime.combine(sat,dt.time(0,0)): wk+=1
    r['weekend']=wk
    yrs={}
    for x in trades: yrs[x['t1'].year]=yrs.get(x['t1'].year,0)+x['pnl']
    r['yrs']=yrs; r['ypos']=sum(1 for v in yrs.values() if v>0); r['ny']=len(yrs)
    # costi x2: commissioni+swap raddoppiati
    cs=sum(x['co']+x['sw'] for x in trades)
    t2=[dict(x,pnl=x['pnl']+x['co']+x['sw']) for x in trades]; r['pf_x2cs']=pf(t2); r['cs']=cs
    r['gross']=sum(x['pnl'] for x in trades)
    out[tag]=r
import pickle; pickle.dump(out,open('../et_out.pkl','wb'))
print('tag      q    n    PF(rep) PFcalc  net      ddEq        win%  L(n,PF)       S(n,PF)      wkend ex-ty        anni+  x2cs  hold')
for k,r in out.items():
    print(f"{k:14s} {r['q']:>4s} {r['n']:4d} {r['pf']:>5s} {r['pfcalc']:.2f} {r['net']:9.0f} {r['ddE']:>16s} {100*r['w']/max(1,r['n']):.0f}% [{100*r['wil'][0]:.0f}-{100*r['wil'][1]:.0f}] L{r['nL']},{r['pfL']:.2f} S{r['nS']},{r['pfS']:.2f} wk{r['weekend']} {r['ordtypes']} {r['ypos']}/{r['ny']} x2={r['pf_x2cs']:.2f}")
