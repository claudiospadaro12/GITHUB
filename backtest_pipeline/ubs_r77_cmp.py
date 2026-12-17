import pickle,json,collections,re,glob,sys
import pandas as pd
R,S=pickle.load(open('/tmp/r77_res.pkl','rb'))
D=json.load(open('sim/deals.json'))
MAP={'RCGC9':'Cla','RCGM9':'Max','RCGT11':'Tommy','RCGL10':'Lory','RCGN10':'Niky','RCGE11':'Emily','RCAG10':'ArtuG','RCZG9':'ZoeG','RCSG9':'Stefy','RCGH10':'Harbor','RCMG7':'MaxGold','RCCO7':'ClauOro','RCYZ6':'YenZoe','RCDC6':'DowCla','RCGLP10':'Gino','RCRKG12':'Reaper','RCMBO9':'MaxBot'}
def key(j):
    for p in sorted(MAP,key=len,reverse=True):
        if j.startswith(p) and j[len(p):] in('2020','2025'): return MAP[p],j[len(p):]
R['set']=R.job.map(lambda j:key(j)[0]); R['y']=R.job.map(lambda j:key(j)[1])
LOT=dict(Cla=.01,Max=.02,Tommy=.01,Lory=.01,Niky=.01,Emily=.02,ArtuG=.01,ZoeG=.01,Stefy=.01,Harbor=.01,MaxGold=.01,ClauOro=.01,YenZoe=.14,DowCla=.2,Gino=.02,Reaper=.02,MaxBot=.01)
ref={}
for n,L in D.items():
    c=collections.Counter(d[0][:4] for d in L if d[3]=='in'); ref[n]={y:c.get(y,0) for y in('2020','2025')}
R['op_ref']=R.apply(lambda r: ref.get(r.set,{}).get(r.y),axis=1)
R['ratio']=R.op/R.op_ref
R['lot_ok']=R.apply(lambda r: abs(r.lot_med-LOT[r.set])<1e-9,axis=1)
pd.set_option('display.width',250)
print(R[['set','y','pf','op','op_ref','ratio','net','dd','lot_min','lot_med','lot_max','lot_ok','worst']].round(2).to_string(index=False))
for y in('2020','2025'):
    d=collections.defaultdict(float)
    for _,r in R[R.y==y].iterrows():
        for k,v in S[r.job].items(): d[k]+=v
    bal=peak=1409.28;mdd=0;w=0;wd=None;mn=bal
    for x in sorted(d):
        bal+=d[x];peak=max(peak,bal);mdd=max(mdd,peak-bal);mn=min(mn,bal)
        if d[x]<w: w=d[x];wd=x
    print(y,'combinato net',round(bal-1409.28),'DD chiuso',round(mdd),'giorno peggiore',round(w),wd,'saldo minimo',round(mn),'somma DD singoli',round(R[R.y==y].dd.sum()))
