# Parser R79: python3 -I backtest_pipeline/ubs_r79_parse.py <cartella_estratta/> (slash finale), da /home/user/GITHUB
# Misura: PF, operazioni, netto, DD, pendenti vivi a cavallo di un sabato (e quanti si riempiono dopo), posizioni a cavallo del weekend. Confronto KP0/KP1 e controlli R38.
import glob,re,sys,datetime as D
import pandas as pd
B=sys.argv[1]; PAT=sys.argv[2] if len(sys.argv)>2 else 'UBSR79_%s_*/*/report/*.htm'
J=pd.read_csv('report/UBS_NOTTE/JOBS_R79.csv',sep=';',keep_default_na=False) if len(sys.argv)<=3 else pd.DataFrame({'job':sys.argv[3].split(',')})
num=lambda x: float(x.replace(' ','').replace('\xa0','').replace('%',''))
dtp=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
deal=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td>')
ordr=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>((?:buy|sell) (?:stop|limit)(?: limit)?)</td><td colspan="2">[^<]*</td><td>[^<]*</td><td>[^<]*</td><td>[^<]*</td><td colspan="2">(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\w+)</td>')
def pasqua(y):
    a=y%19;b=y//100;c=y%100;d=b//4;e=b%4;f=(b+8)//25;g=(b-f+1)//3;h=(19*a+b-d-g+15)%30;i=c//4;k=c%4;l=(32+2*e+2*i-h-k)%7;m=(a+11*h+22*l)//451
    mo=(h+l-7*m+114)//31; da=(h+l-7*m+114)%31+1; return D.date(y,mo,da)
def festivo(sab):
    # sab = data del sabato; si guarda il venerdi: Venerdi Santo, Black Friday, 3-4 luglio, 19 giugno, 23 dic-3 gen, 10/01/2025 (caso osservato in R78 con KillPending=true)
    f=sab-D.timedelta(days=1)
    if f==pasqua(f.year)-D.timedelta(days=2): return True
    n=[x for x in (D.date(f.year,11,d) for d in range(1,31)) if x.weekday()==3][3]
    if f==n+D.timedelta(days=1): return True
    return (f.month==7 and f.day in (3,4)) or (f.month==6 and f.day==19) or (f.month==12 and f.day>=23) or (f.month==1 and f.day<=3) or f==D.date(2025,1,10)
def sabati(a,b):
    d=a.date(); out=[]
    while d<b.date():
        d+=D.timedelta(days=1)
        if d.weekday()==5: out.append(d)
    return out
CTRL={'MK0A':(172,1.85),'MK0B':(348,2.08),'MK0T':(82,2.43)}
rows=[]
for _,r in J.iterrows():
    hs=glob.glob(B+PAT%r.job)
    if not hs: print(r.job,'MANCA'); continue
    t=open(hs[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    ddraw=g('Equità Drawdown Massima')
    ins=[];outs=[];vi=[];vo=[]
    for m in deal.finditer(t):
        ts,ty,io,vol=m.groups(); dt=dtp(ts)
        (ins if io=='in' else outs).append(dt); (vi if io=='in' else vo).append(float(vol))
    ev=sorted([(i,v) for i,v in zip(ins,vi)]+[(o,-v) for o,v in zip(outs,vo)]); cum=0.0; wp=[]
    for k in range(len(ev)-1):
        cum+=ev[k][1]
        if cum>1e-9 and (ev[k+1][0].date()-ev[k][0].date()).days>=1:
            for sb in sabati(ev[k][0],ev[k+1][0]): wp.append((sb.strftime('%Y-%m-%d'),festivo(sb)))
    wo=[];wf=[]
    for m in ordr.finditer(t):
        a,ty,e,st=m.groups(); a=dtp(a); e=dtp(e)
        for sb in sabati(a,e):
            fe=festivo(sb); wo.append((sb.strftime('%Y-%m-%d'),fe,st))
            if st=='filled': wf.append((sb.strftime('%Y-%m-%d'),fe,e.strftime('%m-%d %a %H:%M')))
    rows.append(dict(job=r.job,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
        dd_usd=num(ddraw.split('(')[0]),qual=float(re.search(r'(\d+)',g('Qualità dello Storico')).group(1)),pend_nf=sum(1 for x in wo if not x[1]),pend_nf_dates=len(set(x[0] for x in wo if not x[1])),pend_fest=sum(1 for x in wo if x[1]),filled_nf=sum(1 for x in wf if not x[1]),filled_all=len(wf),pos_nf=sum(1 for x in wp if not x[1]),pos_fest=sum(1 for x in wp if x[1]),pend_list=' | '.join(x[0]+' '+x[2] for x in wo if not x[1])[:600],filled_list=' | '.join(x[0]+'>'+x[2]+(' [fest]' if x[1] else '') for x in wf),pos_list=' | '.join(x[0]+(' [fest]' if x[1] else '') for x in wp)))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R79_2026-12-19.csv',sep=';',index=False)
pd.set_option('display.width',250)
print(R.drop(columns=['pend_list','filled_list','pos_list']).round(2).to_string(index=False))
for _,x in R.iterrows():
    if x.pend_nf or x.pos_nf or x.filled_all: print(x.job,'PEND:',x.pend_list,'| RIEMPITI:',x.filled_list,'| POS:',x.pos_list)
# controlli e confronti
d=R.set_index('job')
print('--- G0 controlli R38'); 
for k,(op,pf) in CTRL.items():
    if k in d.index: print(k,'op',int(d.loc[k,'op']),'vs',op,'PF',d.loc[k,'pf'],'vs',pf)
print('--- G4 KP1 contro KP0')
for a,b in (('MK0A','MK1A'),('MK0B','MK1B'),('MK0T','MK1T'),('RK0B','RK1B')):
    if a in d.index and b in d.index:
        x,y=d.loc[a],d.loc[b]; print(b,'op %.0f%%'%(100*y.op/x.op),'PF %+.2f'%(y.pf-x.pf),'netto %.0f%%'%(100*y.net/x.net),'DD %.2fx'%(y.dd_usd/x.dd_usd))
