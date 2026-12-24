"""R102: varianti nostre di B27 e V3h. Uso: python3 -I ubs_r102_parse.py <cartella_estratta_con_slash/> (da /home/user/GITHUB)"""
import sys,glob,collections,datetime as dt
B=sys.argv[1]
src=open('backtest_pipeline/ubs_r100_parse.py').read().split("J=pd.read_csv")[0]
exec(src)   # head, trades, pf, ... (usa B)
import pandas as pd, numpy as np
def pf(v):
    v=np.array(v,float); g=v[v>0].sum(); l=-v[v<0].sum(); return g/l if l>0 else float('nan')
def dd(v):
    c=np.cumsum(v); return float((np.maximum.accumulate(np.r_[0,c])[1:]-c).max()) if len(c) else 0.0
def top3(v):
    v=sorted(v)[:-3]; return pf(v) if len(v)>2 else float('nan')
J=pd.read_csv('report/UBS_NOTTE/JOBS_R102.csv',sep=';')
data={}
for _,r in J.iterrows():
    d=glob.glob(B+'UBSR102_%s_*'%r.job); h=glob.glob(d[0]+'/*/report/*.htm') if d else []
    data[r.job]=trades(h[0]) if h else (None,[])
print('report letti',sum(1 for v in data.values() if v[0] is not None),'su',len(J))
R100=pd.read_csv('report/UBS_NOTTE/TRADES_R100_2026-12-24.csv',sep=';',parse_dates=['entry','exit'])
cfg={'B27':dict(hist='X',histmin=100,histpf=1.15,ctrlT=1.58),'V3h':dict(hist='W1',histmin=60,histpf=1.15,ctrlT=1.43)}
def common(ctrl_entries,tr):
    if not tr or not ctrl_entries: return float('nan')
    c=np.array(ctrl_entries,dtype='datetime64[s]'); n=0
    for e,_,_ in tr:
        if np.min(np.abs(c-np.datetime64(e)))<=np.timedelta64(300,'s'): n+=1
    return n/len(tr)
rows=[]
for s,c in cfg.items():
    ce_M=list(R100[(R100.set==s)&(R100['mod']=='M')].entry); ce_T=list(R100[(R100.set==s)&(R100['mod']=='T')].entry)
    cM=R100[(R100.set==s)&(R100['mod']=='M')].net.values; cT=R100[(R100.set==s)&(R100['mod']=='T')].net.values
    print('\n== %s controllo R100: M %d op PF %.2f | T %d op PF %.2f'%(s,len(cM),pf(cM),len(cT),pf(cT)))
    H0,t0=data[s+'V0'+c['hist']]
    if H0: 
        n0=[n for _,_,n in t0]; print('   controllo %s storico: %d op PF %.2f netto %.0f qual %s'%(c['hist'],len(n0),pf(n0),sum(n0),H0['qual']))
    for v in range(1,7):
        res={}
        for w in ('M','T',c['hist']):
            H,tr=data.get('%sV%d%s'%(s,v,w),(None,[])); n=[x for _,_,x in tr]
            res[w]=dict(op=len(n),pf=pf(n),net=sum(n),dd=dd(n),top3=top3(n),qual=H['qual'] if H else 'MANCA',
                        pf25=pf([x for e,_,x in tr if e<dt.datetime(2026,1,1)]),pf26=pf([x for e,_,x in tr if e>=dt.datetime(2026,1,1)]),
                        com=common(ce_M if w=='M' else ce_T,tr) if w in('M','T') else float('nan'),tr=tr)
        M,T,X=res['M'],res['T'],res[c['hist']]
        gM=M['pf']>=1.20 and M['op']>=100
        gT=T['pf']>=1.15 and T['op']>=50 and T['pf']>=0.75*c['ctrlT']
        gX=X['pf']>=c['histpf'] and X['op']>=c['histmin']
        rows.append(dict(set=s,var='V%d'%v,opM=M['op'],pfM=M['pf'],opT=T['op'],pfT=T['pf'],netT=T['net'],ddT=T['dd'],pfT25=T['pf25'],pfT26=T['pf26'],top3T=T['top3'],comM=M['com'],comT=T['com'],
                         opX=X['op'],pfX=X['pf'],netX=X['net'],qualX=X['qual'],gM=gM,gT=gT,gX=gX,usabile=gM and gT and gX))
D=pd.DataFrame(rows); pd.set_option('display.width',260); pd.set_option('display.max_columns',40)
print(D.round(2).to_string()); D.to_csv('report/UBS_NOTTE/RISULTATI_R102_2026-12-24.csv',sep=';',index=False)
for s in cfg:
    d=D[D.set==s]; print('\n%s: utilizzabili %d/6 -> %s | mediana PF M %.2f T %.2f X %.2f | ingressi comuni M med %.0f%% T med %.0f%% | varianti con PF T > controllo: %d | PF T<1,15: %d | 2026>=2025: %d'%(s,d.usabile.sum(),'PROMOSSO' if d.usabile.sum()>=4 else 'NON promosso',d.pfM.median(),d.pfT.median(),d.pfX.median(),100*d.comM.median(),100*d.comT.median(),(d.pfT>cfg[s]['ctrlT']).sum(),(d.pfT<1.15).sum(),(d.pfT26>=d.pfT25).sum()))
