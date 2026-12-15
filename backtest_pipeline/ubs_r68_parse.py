# Parser R68: python3 -I backtest_pipeline/ubs_r68_parse.py <cartella_estratta_R68/> (slash finale), dalla radice del repo
import glob,re,sys,collections,datetime as D
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R68.csv',sep=';',keep_default_na=False)
R67=pd.read_csv('report/UBS_NOTTE/RISULTATI_R67_2026-12-15.csv',sep=';').set_index(['ea','prof'])
def num(x):
    x=x.replace(' ','').replace('\xa0','').replace('%','')
    try: return float(x)
    except: return float('nan')
P=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def pf(v):
    g=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return g/l if l>0 else float('inf')
def nth_sun(y,m,n):
    d=D.date(y,m,1); d+=D.timedelta(days=(6-d.weekday())%7); return d+D.timedelta(days=7*(n-1))
def dst(d): return nth_sun(d.year,3,2)<=d<nth_sun(d.year,11,1)
FAM={'KIR':('KiraTsla','BKD',(68,136,227),3491.0),'ART':('ArtuTsla','V07',(54,107,179),4425.0),'JAC':('JackTsla','SH4',(77,154,257),3076.0)}
PR={'P':('PROP',3.0,1.5,0),'M':('MEDIO',6.0,3.0,1),'H':('ALTO',10.0,5.0,2)}
runs={};trades={}
for _,r in J.iterrows():
    g_=glob.glob(B+'UBSR68_%s_*/*/report/*.htm'%r.job)
    if not g_: runs[r.job]=None; continue
    t=open(g_[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(key):
        m=re.search(re.escape(key)+r'[^|]*\|([^|]*)\|',s); return m.group(1) if m else ''
    sec=t[t.find('<b>Affare</b>'):]
    ins=collections.deque(); tl=[]
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>',sec,re.S):
        c=[x.strip() for x in re.findall(r'<td[^>]*>(.*?)</td>',m.group(1),re.S)]
        if len(c)<13 or c[2]!='TSLAD_T': continue
        ts,deal,sym,ty,io,vol,price,order,com,swp,pr,bal,cm=c[:13]
        if io=='in': ins.append((P(ts),ty,num(vol),num(price)))
        else:
            opp='buy' if ty=='sell' else 'sell'
            for j,x in enumerate(ins):
                if x[1]==opp: a=x; del ins[j]; break
            else: continue
            tl.append(dict(o=a[0],c=P(ts),v=a[2],px=a[3],net=num(com)+num(swp)+num(pr)))
    trades[r.job]=tl
    q=re.search(r'(\d+)',g('Qualità dello Storico')); dd=re.search(r'Equità Drawdown Massima:\|([\d ]+\.\d+) \(([\d.]+)%',s)
    runs[r.job]=dict(pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),qual=float(q.group(1)) if q else -1,
        ddeq=float(dd.group(1).replace(' ','')) if dd else float('nan'),open_left=len(ins))
ok=sum(v is not None for v in runs.values()); print('valide',ok,'/',len(runs))
rows=[]
for fam,(nm,r66k,shs,dd99) in FAM.items():
    for pc,(pn,tgt,wd_lim,pi) in PR.items():
        if pc=='P': continue
        sh=shs[pi]; ddmax=0; ddr=[]
        sel={};allv=[]
        for w in 'AB':
            tl=[]
            for v in 'SI':
                j=fam+pc+w+v; rv=runs.get(j)
                if rv is None: continue
                ddr.append(rv['ddeq'])
                for x in trades[j]:
                    if (v=='S')==dst(x['o'].date()): tl.append(x)
            sel[w]=sorted(tl,key=lambda x:x['o'])
        allt=sel['A']+sel['B']
        vols=[x['v'] for x in allt]; frac_lot=sum(abs(v-sh)<1e-9 for v in vols)/max(len(vols),1)
        qual=min(runs[fam+pc+w+v]['qual'] for w in 'AB' for v in 'SI')
        openleft=sum(runs[fam+pc+w+v]['open_left'] for w in 'AB' for v in 'SI')
        ops={w:len(sel[w]) for w in 'AB'}; pfs={w:pf([x['net'] for x in sel[w]]) for w in 'AB'}
        same=100*sum(x['o'].date()==x['c'].date() for x in allt)/max(len(allt),1)
        day=collections.defaultdict(float)
        for x in allt: day[x['c'].date()]+=x['net']
        worst=-min(day.values())/80000*100 if day else float('nan')
        ddm=max(ddr); dd_pct=ddm/80000*100
        yrs=collections.defaultdict(float)
        for x in allt: yrs[x['c'].year]+=x['net']
        ypos=sum(v>0 for v in yrs.values())
        rows.append(dict(ea=nm,prof=pn,sh=sh,lot_ok=round(100*frac_lot,1),opA=ops['A'],opB=ops['B'],pfA=round(pfs['A'],2),pfB=round(pfs['B'],2),dd_eur=round(ddm),dd_pct=round(dd_pct,2),dd_x=round(dd_pct/tgt,2),
            worst=round(worst,2),worst_lim=wd_lim,same=round(same,1),open_left=openleft,qual=qual,ypos=f'{ypos}/{len(yrs)}',netA=round(sum(x['net'] for x in sel['A'])),netB=round(sum(x['net'] for x in sel['B']))))
R=pd.DataFrame(rows); pd.set_option('display.width',250); print(R.to_string(index=False))
# gate
print('\n--- cancelli ---')
res=[]
KS={'KIR':'KIRPAS','ART':'ARTPAS','JAC':'JACPAS'}
for fam,(nm,r66k,shs,dd99) in FAM.items():
    s_=R[R.ea==nm].set_index('prof'); p67=R67.loc[(nm,'PROP')]; m67=R67.loc[(nm,'MEDIO')]
    # controllo PROP (A,S): confronto con R67 stessa passata
    cj=KS[fam]; rv=runs.get(cj)
    r67g=glob.glob('/tmp/claude-0/r67/z/UBSR67_%s_*/*/report/*.htm'%cj)
    t67=open(r67g[0],'rb').read().decode('utf-16'); s67=re.sub(r'<[^>]+>','|',t67); s67=re.sub(r'[\s|]*\|[\s|]*','|',s67)
    m_=re.search(r'Profitto Totale Netto[^|]*\|([^|]*)\|',s67); n67=num(m_.group(1)); m_=re.search(r'Numero di Operazioni di Trading Totali[^|]*\|([^|]*)\|',s67); o67=int(m_.group(1))
    G1=rv is not None and rv['op']==o67 and abs(rv['net']-n67)<=0.011
    G0=ok==27 and s_.qual.min()>=95 and s_.loc['MEDIO','opA']>=40 and s_.loc['MEDIO','opB']>=40
    G2=bool((s_.lot_ok>=95).all())
    G3=bool(((s_.dd_x>=0.8)&(s_.dd_x<=1.2)).all()) and p67.dd_eur<s_.loc['MEDIO','dd_eur']<s_.loc['ALTO','dd_eur']
    ratio=shs[2]/shs[0]; lin=s_.loc['ALTO','dd_eur']/p67.dd_eur; G4=abs(lin/ratio-1)<=0.25
    G5=bool((s_.worst<=s_.worst_lim).all())
    G6=bool((s_.same>=99).all()) and (s_.open_left==0).all()
    G7=all(s_.loc[p,'pf'+w]>=1.20 for p in ('MEDIO','ALTO') for w in 'AB') and all(abs(s_.loc[p,'pf'+w]-p67['pf'+w])<=0.03 for p in ('MEDIO','ALTO') for w in 'AB')
    G8=all(abs(s_.loc[p,'op'+w]-m67['op'+w])/m67['op'+w]<=0.01 for p in ('MEDIO','ALTO') for w in 'AB')
    nr=[(s_.loc[p,'netA']+s_.loc[p,'netB'])/(p67.netA+p67.netB)/(s_.loc[p,'sh']/p67.sh) for p in ('MEDIO','ALTO')]
    P11=all(abs(x-1)<=0.05 for x in nr)
    res.append(dict(ea=nm,G0=G0,G1=G1,G2=G2,G3=G3,G4=G4,G5=G5,G6=G6,G7=G7,G8=G8,lin=round(lin,2),ratio=round(ratio,2),net_rapporti=[round(x,2) for x in nr],P11=P11,PASSA=all([G0,G1,G2,G3,G4,G5,G6,G7,G8])))
G=pd.DataFrame(res); print(G.to_string(index=False))
R.to_csv('report/UBS_NOTTE/RISULTATI_R68_2026-12-15.csv',sep=';',index=False); G.to_csv('report/UBS_NOTTE/CANCELLI_R68_2026-12-15.csv',sep=';',index=False)
print('controlli PROP (A,S) =',{k:(runs[v]['op'],runs[v]['net']) for k,v in KS.items() if runs.get(v)})
# informativi: nozionale massimo e margine 30%
print('\n--- nozionale massimo (azioni x prezzo massimo d ingresso) e margine 30% su 80.000 ---')
for fam,(nm,r66k,shs,dd99) in FAM.items():
    px=max(x['px'] for w in 'AB' for v in 'SI' for x in trades[fam+'M'+w+v]) if False else max(x['px'] for k_,tl in trades.items() if k_.startswith(fam) for x in tl)
    for i,pn in enumerate(('PROP','MEDIO','ALTO')):
        n=shs[i]*px; print(nm,pn,shs[i],'azioni, prezzo max',round(px,1),'nozionale',round(n),'margine30%',round(n*0.3),'=',round(100*n*0.3/80000),'% di 80.000')
# correlazione mensile MEDIO
mp={}
for fam,(nm,*_) in FAM.items():
    ser=collections.defaultdict(float)
    for w in 'AB':
        for v in 'SI':
            for x in trades[fam+'M'+w+v]:
                if (v=='S')==dst(x['o'].date()): ser[(x['c'].year,x['c'].month)]+=x['net']
    mp[nm]=pd.Series(ser)
M=pd.DataFrame(mp).fillna(0); print('\ncorrelazione mensile MEDIO:'); print(M.corr().round(2).to_string())
# weekend/festivi residui
print('\nposizioni a cavallo di un weekend (selezione stagionale):')
for fam,(nm,*_) in FAM.items():
    wk=0
    for pc in 'MH':
        for w in 'AB':
            for v in 'SI':
                for x in trades[fam+pc+w+v]:
                    if (v=='S')!=dst(x['o'].date()): continue
                    d=x['o'].date()
                    while d<=x['c'].date():
                        if d.weekday()==5: wk+=1;break
                        d+=D.timedelta(days=1)
    print(nm,wk)
