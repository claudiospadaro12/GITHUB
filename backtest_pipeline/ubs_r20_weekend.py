import glob,re,sys,datetime as dt,collections
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R20.csv',sep=';')
rx=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Z0-9]+</td><td>(buy|sell)</td><td>(in|out)</td>')
P=lambda s: dt.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
rows=[]
for _,r in J.iterrows():
    d=glob.glob(B+'UBSR20_%s_*'%r.job); h=glob.glob(d[0]+'/*/report/*.htm')[0]
    t=open(h,'rb').read().decode('utf-16'); ev=sorted((P(a),c) for a,b,c in rx.findall(t))
    q=collections.deque(); pos=[]
    for tm,c in ev:
        if c=='in': q.append(tm)
        elif q: pos.append((q.popleft(),tm))
    nweek=0
    for a,b in pos:
        # attraversa il venerdi sera/weekend: c'e un sabato 00:00 fra a e b
        d0=(a+dt.timedelta(days=1)).replace(hour=0,minute=0,second=0)
        x=d0; w=False
        while x<=b:
            if x.weekday()==5: w=True;break
            x+=dt.timedelta(days=1)
        nweek+=w
    hold=[(b-a).total_seconds()/3600 for a,b in pos]
    rows.append(dict(set=r.file,anno=r.anno,n=len(pos),weekend=nweek,hold=hold))
R=pd.DataFrame(rows); out=[]
for s,g in R.groupby('set'):
    n=g.n.sum(); w=g.weekend.sum(); h=pd.Series([x for l in g.hold for x in l])
    out.append(dict(set=s,n=n,weekend_pct=100*w/n if n else 0,hold_med_h=h.median(),hold_p90_h=h.quantile(.9)))
O=pd.DataFrame(out); O['k']=O.set.str.extract(r'^(K\d+)')[0]
O.to_csv('report/UBS_NOTTE/R20_WEEKEND_2026-12-04.csv',sep=';',index=False)
pd.set_option('display.width',200)
print(O.sort_values('k')[['k','n','weekend_pct','hold_med_h','hold_p90_h']].round(1).to_string(index=False))
