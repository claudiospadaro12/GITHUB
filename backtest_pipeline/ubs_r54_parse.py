# Uso: python3 ubs_r54_parse.py <cartella_estratta_con_slash> [data]
import glob,re,sys,datetime as D
import pandas as pd
B=sys.argv[1]; DATA=sys.argv[2] if len(sys.argv)>2 else '2026-12-12'
J=pd.read_csv('report/UBS_NOTTE/JOBS_R54.csv',sep=';')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
rows=[];deals={}
for _,r in J.iterrows():
    h=glob.glob(B+'UBSR54_%s_*/*/report/*.htm'%r.job)[0]
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    ent=[];clo=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); dt=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S')
        if io=='in': ent.append((dt,ty))
        else: clo.append(num(c)+num(sw)+num(p))
    gw=sum(x for x in clo if x>0); gl=-sum(x for x in clo if x<0)
    deals[r.job]=ent
    rows.append(dict(job=r.job,gruppo=r.gruppo,sim=r.simbolo,pf=num(g('Fattore di Profitto')),op=int(g('Numero di Operazioni di Trading Totali')),net=num(g('Profitto Totale Netto')),
      dd=num(g('Equità Drawdown Massima').split('(')[1].rstrip(')')),qual=float(re.search(r'(\d+)',g('Qualità dello Storico')).group(1)),gw=gw,gl=gl))
R=pd.DataFrame(rows); R.to_csv('report/UBS_NOTTE/RISULTATI_R54_%s.csv'%DATA,sep=';',index=False)
pd.set_option('display.width',250); print(R.drop(columns=['gw','gl']).round(2).to_string(index=False))
def comuni(x,y,m=5):
    return sum(any(d0==d1 and abs((t0-t1).total_seconds())<=m*60 for t1,d1 in y) for t0,d0 in x)
print('\nGATE0')
for v in ('26','21'):
    a=R[R.job=='G%sT'%v].iloc[0]; b=R[R.job=='G%sF'%v].iloc[0]
    eT,eF=deals['G%sT'%v],deals['G%sF'%v]; c1=comuni(eT,eF); c2=comuni(eF,eT)
    print(v,'T n=%d PF=%.2f | F n=%d PF=%.2f | n ratio %.2f dPF %.2f | comuni T->F %.0f%% F->T %.0f%%'%(a.op,a.pf,b.op,b.pf,b.op/a.op,b.pf-a.pf,100*c1/len(eT),100*c2/len(eF)))
print('\nFINESTRE')
W=['2013','2018','2020','2022']; agg={}
for v in ('26','21','23'):
    gw=sum(R[R.job=='R%s_%s'%(v,w)].gw.iloc[0] for w in W); gl=sum(R[R.job=='R%s_%s'%(v,w)].gl.iloc[0] for w in W)
    agg[v]=gw/gl; print('agg',v,round(gw/gl,3))
for w in W:
    a=R[R.job=='R26_'+w].iloc[0]; b=R[R.job=='R21_'+w].iloc[0]; c=R[R.job=='R23_'+w].iloc[0]
    print(w,'26: %.2f/%d  21: %.2f/%d  23: %.2f/%d  d21=%+.2f %s'%(a.pf,a.op,b.pf,b.op,c.pf,c.op,b.pf-a.pf,'MIGL' if (b.pf>=a.pf+0.10 and min(a.op,b.op)>=30) else ''))
# GATE0 sulla sovrapposizione vera (dal 01/10/2024: il clone nativo T parte il 26/09/2024), come R44
print('\nGATE0 dal 01/10/2024')
def cl(job):
    h=glob.glob(B+'UBSR54_%s_*/*/report/*.htm'%job)[0]; t=open(h,'rb').read().decode('utf-16'); out=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups()
        if io=='out': out.append((D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'),num(c)+num(sw)+num(p)))
    return out
a0=D.datetime(2024,10,1)
for v in ('26','21'):
    eT=[x for x in deals['G%sT'%v] if x[0]>=a0]; eF=[x for x in deals['G%sF'%v] if x[0]>=a0]
    cT=[p for d,p in cl('G%sT'%v) if d>=a0]; cF=[p for d,p in cl('G%sF'%v) if d>=a0]
    pf=lambda c:sum(x for x in c if x>0)/-sum(x for x in c if x<0)
    print(v,'T n=%d PF %.2f | F n=%d PF %.2f | ratio %.2f dPF %.2f | T->F %.0f%% F->T %.0f%%'%(len(cT),pf(cT),len(cF),pf(cF),len(cF)/len(cT),pf(cF)-pf(cT),100*comuni(eT,eF)/len(eT),100*comuni(eF,eT)/len(eF)))
