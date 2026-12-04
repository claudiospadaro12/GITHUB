import glob,re,sys,collections
import pandas as pd
B=sys.argv[1]; J='report/UBS_NOTTE/JOBS_R20.csv'
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
def rd(h):
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    return dict(gp=num(g('Profitto Lordo')),gl=num(g('Perdita Lorda')),op=int(g('Numero di Operazioni di Trading Totali')),
      netto=num(g('Profitto Totale Netto')),dd=num(g('Equità Drawdown Massima').split('(')[1].rstrip(')')) if '(' in g('Equità Drawdown Massima') else 0,
      qual=num(g('Qualità dello Storico')))
J=pd.read_csv(J,sep=';'); rows=[]
for _,r in J.iterrows():
    d=glob.glob(B+'UBSR20_%s_*'%r.job); h=glob.glob(d[0]+'/*/report/*.htm') if d else []
    x=rd(h[0]) if h else {}; x.update(job=r.job,set=r.file,tf=r.tf,anno=int(r.anno)); rows.append(x)
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R20_2026-12-04.csv',sep=';',index=False)
print('valide',R.op.notna().sum(),'su',len(R),'| qualita min',R.qual.min(),'| passate con 0 op',(R.op==0).sum())
def pf(df): 
    gp=df.gp.sum(); gl=-df.gl.sum(); return gp/gl if gl>0 else float('inf')
out=[]
for s,df in R.groupby('set'):
    a=df.set_index('anno')
    ost=df[df.anno.isin([2013,2015,2018,2022])]; bull=df[df.anno.isin([2020,2025])]
    out.append(dict(set=s,tf=df.tf.iloc[0],op=int(df.op.sum()),pf7=pf(df),pf_ost=pf(ost),pf_bull=pf(bull),
      anni_pos=int((df.netto>0).sum()),pf2013=a.loc[2013,'gp']/-a.loc[2013,'gl'] if a.loc[2013,'gl'] else float('nan'),
      pf2025=a.loc[2025,'gp']/-a.loc[2025,'gl'] if a.loc[2025,'gl'] else float('nan'),net=df.netto.sum(),ddmax=df.dd.max(),
      op13=int(a.loc[2013,'op']),n13=a.loc[2013,'netto'],n21=a.loc[2021,'netto'],pf21=a.loc[2021,'gp']/-a.loc[2021,'gl'] if a.loc[2021,'gl'] else float('nan')))
S=pd.DataFrame(out); S['c1']=S.op>=100; S['c2']=S.pf7>=1.30; S['c3']=S.pf_ost>=1.10; S['c4']=S.anni_pos>=5
S['pass']=S.c1&S.c2&S.c3&S.c4; S['score']=S[['pf_ost','pf_bull']].min(axis=1)
S=S.sort_values('score',ascending=False); S.to_csv('report/UBS_NOTTE/R20_PER_SET_2026-12-04.csv',sep=';',index=False)
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',40)
print(S[['set','tf','op','pf7','pf_ost','pf_bull','anni_pos','pf2013','pf2025','net','ddmax','pass']].round(2).to_string(index=False))
print('passano:',S['pass'].sum(),'/',len(S),'| c3 passano:',S.c3.sum(),'| c2:',S.c2.sum(),'| c4:',S.c4.sum())
print('P2 (PF2025>PF2013):',(S.pf2025>S.pf2013).mean().round(2),'| P5 netto 2013<0:',(S.n13<0).mean().round(2))
