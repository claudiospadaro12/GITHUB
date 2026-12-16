# Parser R72: python3 -I backtest_pipeline/ubs_r72_parse.py <cartella_estratta/> (slash finale), dalla radice del repo
import glob,re,sys,collections,datetime as D
import pandas as pd
B=sys.argv[1]; J=pd.read_csv('report/UBS_NOTTE/JOBS_R72.csv',sep=';',keep_default_na=False)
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
runs={};trades={}
for _,r in J.iterrows():
    g_=glob.glob(B+'UBSR72_%s_*/*/report/*.htm'%r.job)
    if not g_: runs[r.job]=None; continue
    t=open(g_[0],'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    def g(key):
        m=re.search(re.escape(key)+r'[^|]*\|([^|]*)\|',s); return m.group(1) if m else ''
    sec=t[t.find('<b>Affare</b>'):]
    ins=collections.deque(); tl=[]
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>',sec,re.S):
        c=[x.strip() for x in re.findall(r'<td[^>]*>(.*?)</td>',m.group(1),re.S)]
        if len(c)<13 or not c[2].startswith('TSLA'): continue
        ts,deal,sym,ty,io,vol,price,order,com,swp,pr,bal,cm=c[:13]
        if io=='in': ins.append((P(ts),ty,num(vol),num(price)))
        else:
            opp='buy' if ty=='sell' else 'sell'
            for j,x in enumerate(ins):
                if x[1]==opp: a=x; del ins[j]; break
            else: continue
            tl.append(dict(o=a[0],c=P(ts),v=a[2],px=a[3],net=num(com)+num(swp)+num(pr)))
    trades[r.job]=tl
    q=re.search(r'(\d+)',g('Qualità dello Storico'))
    runs[r.job]=dict(pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),qual=float(q.group(1)) if q else -1)
print('valide',sum(v is not None for v in runs.values()),'/',len(runs))
print('\nCONTROLLI PROP su TSLA13_T (finestra A, S) contro R67:')
for k,(o,n) in {'KIRP13AS':(133,2285.81),'ARTP13AS':(206,5234.88),'JACP13AS':(120,6908.22)}.items():
    r=runs.get(k); print(k, r, 'atteso',o,n)
FAM={'KIR':('KiraTsla',(1.25,1.46),136),'ART':('ArtuTsla',(1.45,1.28),107),'JAC':('JackTsla',(1.88,1.55),154)}
rows=[]
for fam,(nm,ref,ml) in FAM.items():
    for sp in ('83','122'):
        for w in 'AB':
            tl=[]; qual=[]
            for v in 'SI':
                j=f'{fam}M{sp}{w}{v}'; rv=runs.get(j)
                if rv is None: continue
                qual.append(rv['qual'])
                for x in trades[j]:
                    if (v=='S')==dst(x['o'].date()): tl.append(x)
            if not tl: continue
            nets=[x['net'] for x in tl]
            vol=100*sum(abs(x['v']-ml)<1e-9 for x in tl)/len(tl)
            # guadagno medio % del prezzo: net / (vol*px)
            gp=sum(x['net']/(x['v']*x['px']) for x in tl)/len(tl)*100
            ypos=collections.defaultdict(float)
            for x in tl: ypos[x['c'].year]+=x['net']
            rows.append(dict(ea=nm,spread=sp,fin=w,n=len(tl),pf=round(pf(nets),3),net=round(sum(nets)),px=round(sum(x['px'] for x in tl)/len(tl),1),vol_ok=round(vol,1),gain_pct=round(gp,3),qual=min(qual),anni_pos=f'{sum(v>0 for v in ypos.values())}/{len(ypos)}',ref_r68=ref[0 if w=="A" else 1]))
R=pd.DataFrame(rows); pd.set_option('display.width',250); print(R.to_string(index=False))
R.to_csv('report/UBS_NOTTE/RISULTATI_R72_2026-12-16.csv',sep=';',index=False)
print('\nGATE G3/G4 (PF>=1,20 in A e B):')
for nm in FAM.values():
    for sp,g in (('83','G3'),('122','G4')):
        x=R[(R.ea==nm[0])&(R.spread==sp)]; print(nm[0],g,'PASSA' if len(x)==2 and (x.pf>=1.2).all() and (x.n>=40).all() else 'NO',list(x.pf))
