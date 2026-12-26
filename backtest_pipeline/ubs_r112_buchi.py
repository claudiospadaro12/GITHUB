# R112, controllo buchi: per ogni posizione F a cavallo del sabato (non festiva) cerca il venerdi attraversato e conta le barre M1 Dukascopy dopo le 20:30 BCM.
# python3 -I backtest_pipeline/ubs_r112_buchi.py <R112_estratta> <R111_estratta> <cartella_OIL_M1_csv>
import sys,runpy
A=sys.argv[1:4]; sys.argv=['x',A[0],A[1],'/dev/null']
src=open('backtest_pipeline/ubs_r112_parse.py').read().split("out=[]")[0]
g={}; exec(src,g)
import pandas as pd, datetime as D
F=g['F']; stat=g['stat']; sabati=g['sabati']; festivo=g['festivo']
cache={}
def bars(y):
    if y not in cache:
        d=pd.read_csv(f'{A[2]}/OIL_M1_{y}.csv',sep=';'); d['t']=pd.to_datetime(d.ts,unit='ms')+pd.Timedelta(hours=1); cache[y]=d
    return cache[y]
tot=0;holes=0
for j in sorted(F):
    if j[0]!='F': continue
    for x in F[j]['pos']:
        for sb in sabati(x['ent'],x['ext']):
            if festivo(sb): continue
            fr=sb-D.timedelta(days=1); d=bars(fr.year); day=d[d.t.dt.date==fr]
            late=day[(day.t.dt.hour*60+day.t.dt.minute)>=20*60+30]
            last=day.t.max().strftime('%H:%M') if len(day) else 'nessuna barra'
            tot+=1; holes+= (len(late)==0)
            print(j,x['ent'],'->',x['ext'],'| venerdi',fr,'barre',len(day),'ultima',last,'dopo 20:30:',len(late))
print('totale',tot,'con buco dopo le 20:30 (0 barre):',holes)
