# Uso: python3 ubs_r77_parse.py <zip_risultato> [data]   (criteri: report/UBS_R77_CRITERI_2026-12-17.md)
import zipfile,re,sys,collections,statistics,datetime as D,csv
import pandas as pd
Z=zipfile.ZipFile(sys.argv[1]); DATA=sys.argv[2] if len(sys.argv)>2 else '2026-12-17'
J=pd.read_csv('report/UBS_NOTTE/JOBS_R77.csv',sep=';'); E=pd.read_csv('report/UBS_NOTTE/CONTO_REALE_P3_ELENCO.csv',sep=';')
DEP=1409.28
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rep={}
for n in Z.namelist():
    if n.endswith('.htm'): rep[n.split('\\')[0].split('_')[1]]=Z.read(n).decode('utf-16')
print(J.columns.tolist())
cols=J.columns.tolist()
out=[]; series={}
for _,r in J.iterrows():
    jid=r['job']; t=rep.get(jid)
    if t is None: out.append(dict(job=jid,ko=1)); continue
    s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    day=collections.defaultdict(float); lots=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,pp=m.groups(); day[ts[:10]]+=num(c)+num(sw)+num(pp)
        if io=='in': lots.append(float(vol))
    dep=g('Deposito Iniziale') if 'Deposito Iniziale' in s else ''
    series[jid]=dict(day)
    out.append(dict(job=jid,ko=0,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
        dd=num(g('Equità Drawdown Massima').split('(')[0]),lot_min=min(lots) if lots else 0,lot_med=statistics.median(lots) if lots else 0,lot_max=max(lots) if lots else 0,
        n_lots=len(lots),dep=dep,worst=min(day.values()) if day else 0))
R=pd.DataFrame(out); R.to_csv('report/UBS_NOTTE/RISULTATI_R77_%s.csv'%DATA,sep=';',index=False)
import pickle; pickle.dump((R,series),open('/tmp/r77_res.pkl','wb'))
pd.set_option('display.width',250); print(R.round(2).to_string(index=False))
