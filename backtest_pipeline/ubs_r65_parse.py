# Parser R65: python3 -I backtest_pipeline/ubs_r65_parse.py <cartella_estratta/> (slash finale), dalla radice del repo
import glob,re,sys,collections,statistics as st,datetime as D
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R65.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%','')) if x.strip() else float('nan')
P=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def pf(v):
    g=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return g/l if l>0 else float('inf')
DECL={'BKA':(1.53,792),'BKB':(1.73,724),'BKC':(1.75,652),'BKD':(2.49,268),'V01':(1.56,889),'V02':(1.52,1929),'V08':(0.97,193),'V09':(2.00,325),'V12':(1.63,2516)}
rows=[]; allt={}
for _,r in J.iterrows():
    g_=glob.glob(B+'UBSR65_%s_*/*/report/*.htm'%r.job)
    k,w=r.job[:3],r.job[3]
    base=dict(set=k,w=w,job=r.job,file=r.file[:30])
    if not g_: rows.append(dict(base,ok=0)); continue
    t=open(g_[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(key):
        m=re.search(re.escape(key)+r'[^|]*\|([^|]*)\|',s); return m.group(1) if m else ''
    i=t.find('Affari</b>'); i2=t.find('<b>Affare</b>')
    ordsec=t[:i2] ; dealsec=t[i2:]
    # ordini: numero -> (sl,tp)
    ords={}
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>',ordsec,re.S):
        c=re.findall(r'<td[^>]*>(.*?)</td>',m.group(1),re.S)
        if len(c)>=11 and c[2]=='TSLAD_T':
            try: ords[c[1]]=(num(c[6]),num(c[7]))
            except: pass
    ins=collections.deque(); tl=[]; stp=[]
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>',dealsec,re.S):
        c=[x.strip() for x in re.findall(r'<td[^>]*>(.*?)</td>',m.group(1),re.S)]
        if len(c)<13 or c[2]!='TSLAD_T': continue
        ts,deal,sym,ty,io,vol,price,order,com,swp,pr,bal,cm=c[:13]
        if io=='in':
            ins.append((P(ts),ty,float(vol),num(price),order))
        else:
            net=num(com)+num(swp)+num(pr)
            opp='buy' if ty=='sell' else 'sell'
            for j,x in enumerate(ins):
                if x[1]==opp:
                    a=x; del ins[j]; break
            else: continue
            o,l=ords.get(a[4],(float('nan'),float('nan')))
            sl_pct=abs(a[3]-o)/a[3]*100 if o==o and o>0 else float('nan')
            tp_pct=abs(a[3]-l)/a[3]*100 if l==l and l>0 else float('nan')
            tl.append(dict(o=a[0],c=P(ts),v=a[2],ep=a[3],net=net,sl=sl_pct,tp=tp_pct,side=('short' if a[1]=='sell' else 'long'),sw=num(swp),cm=num(com),pr=num(pr)))
    allt[r.job]=tl
    pnl=[x['net'] for x in tl]; v=sorted(pnl,reverse=True)
    yr=collections.defaultdict(float)
    for x in tl: yr[x['c'].year]+=x['net']
    wk=0
    for x in tl:
        d=x['o'].date(); e=x['c'].date(); y=False
        while d<=e:
            if d.weekday()==5: y=True;break
            d+=D.timedelta(days=1)
        wk+=y
    on=sum(1 for x in tl if x['o'].date()!=x['c'].date())
    ddraw=g('Equità Drawdown Massima'); q=re.search(r'(\d+)',g('Qualità dello Storico'))
    lots=[x['v'] for x in tl]
    # stop% per primo e ultimo anno
    ys=sorted(set(x['c'].year for x in tl)); 
    def med(f,sel): 
        a=[x[f] for x in tl if sel(x) and x[f]==x[f]]; return round(st.median(a),2) if a else None
    rows.append(dict(base,ok=1,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
        pf_no3=round(pf(v[3:]),2) if len(v)>3 else -1,ddp=num(ddraw.split('(')[1].replace(')','')) if '(' in ddraw else -1,
        qual=float(q.group(1)) if q else -1,wk=round(100*wk/max(len(tl),1),1),on=round(100*on/max(len(tl),1),1),
        lot_med=round(st.median(lots),1) if lots else 0,lot_min=min(lots) if lots else 0,lot_max=max(lots) if lots else 0,
        sl_pct=med('sl',lambda x:True),tp_pct=med('tp',lambda x:True),
        sl_first=med('sl',lambda x:x['c'].year==ys[0]) if ys else None,sl_last=med('sl',lambda x:x['c'].year==ys[-1]) if ys else None,
        pf_long=round(pf([x['net'] for x in tl if x['side']=='long']),2),pf_short=round(pf([x['net'] for x in tl if x['side']=='short']),2),
        n_long=sum(1 for x in tl if x['side']=='long'),swap=round(sum(x['sw'] for x in tl)),comm=round(sum(x['cm'] for x in tl)),
        hold_h=round(st.median([(x['c']-x['o']).total_seconds()/3600 for x in tl]),1) if tl else 0,
        yrs={y:round(p) for y,p in sorted(yr.items())}))
R=pd.DataFrame(rows); print('valide',int(R.ok.sum()),'/',len(R))
pd.set_option('display.width',260); pd.set_option('display.max_columns',40)
print(R.drop(columns=['yrs','file']).round(2).to_string(index=False))
# gates per set
out=[]
for k,gp in R[R.ok==1].groupby('set'):
    d={x.w:x for x in gp.itertuples()}
    if not all(w in d for w in 'PAB'): continue
    A,Bb,Pp=d['A'],d['B'],d['P']
    yy={}
    for w in 'AB':
        for y,p in d[w].yrs.items(): yy[y]=yy.get(y,0)+p
    yy={y:p for y,p in yy.items() if 2021<=y<=2026}
    ypos=sum(p>0 for p in yy.values())
    G0=A.op>=40 and Bb.op>=40; G1=A.pf>=1.20; G2=Bb.pf>=1.20; G3=ypos>=5
    pas=G0 and G1 and G2 and G3
    dc=DECL.get(k); ratio=round((A.op+Bb.op)/dc[1],2) if dc else None
    out.append(dict(set=k,pfP=Pp.pf,pfA=A.pf,pfB=Bb.pf,opP=Pp.op,opA=A.op,opB=Bb.op,ratio_decl=ratio,ypos=f'{ypos}/{len(yy)}',G0=G0,G1=G1,G2=G2,G3=G3,PASSA=pas,pf_no3_A=A.pf_no3,pf_no3_B=Bb.pf_no3))
O=pd.DataFrame(out); print(); print(O.round(2).to_string(index=False))
print('\nPASSANO:',list(O[O.PASSA].set))
R.drop(columns=['yrs']).to_csv('report/UBS_NOTTE/RISULTATI_R65_2026-12-15.csv',sep=';',index=False)
O.to_csv('report/UBS_NOTTE/CANCELLI_R65_2026-12-15.csv',sep=';',index=False)
for x in R[R.ok==1].itertuples():
    if x.w in 'AB': print(x.job,x.yrs)

print('\n--- lato, swap, stop% ---')
print(R[R.ok==1][['job','pf','pf_long','pf_short','n_long','op','swap','comm','hold_h','sl_pct','tp_pct','sl_first','sl_last']].round(2).to_string(index=False))
# correlazione mensile fra i set (finestre A e B insieme, 2021-2026)
mp={}
for k in J.job.str[:3].unique():
    ser=collections.defaultdict(float)
    for w in 'AB':
        for x in allt.get(k+w,[]): ser[(x['c'].year,x['c'].month)]+=x['net']
    mp[k]=pd.Series(ser)
M=pd.DataFrame(mp).fillna(0)
C=M.corr().round(2); print('\ncorrelazione mensile (profitti chiusi, 2021-2026):'); print(C.to_string())
print('media correlazione fra set:',round((C.values.sum()-len(C))/(len(C)*(len(C)-1)),2))
M.to_csv('report/UBS_NOTTE/R65_MENSILI_2026-12-15.csv',sep=';')

# sensibilita ai costi: spread fisso 0,13 USD = ~11,9 EUR per giro con 99 azioni; raddoppio = altri 11,9 EUR per operazione
EX=0.13*99/1.093
print('\n--- costi x2 (altri %.1f EUR a operazione) ---'%EX)
cx=[]
for k in J.job.str[:3].unique():
    d={}
    for w in 'AB':
        v=[x['net']-EX for x in allt.get(k+w,[])]; d[w]=round(pf(v),2) if v else None
    cx.append(dict(set=k,pfA_x2=d['A'],pfB_x2=d['B']))
CX=pd.DataFrame(cx); print(CX.to_string(index=False)); CX.to_csv('report/UBS_NOTTE/R65_COSTI_X2_2026-12-15.csv',sep=';',index=False)
