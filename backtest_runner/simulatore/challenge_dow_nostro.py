"""Challenge 80k con il Dow NOSTRO (R13: varianti V2, V3, V5 del set g) al posto del Dow g. Criteri: report/CHALLENGE_DOW_NOSTRO_CRITERI_2026-12-02.md"""
import re,glob,itertools,sys,json
SRC5=open("/home/user/GITHUB/backtest_runner/simulatore/challenge_5ea.py").read()
exec(SRC5.split("T_END=pd.Timestamp('2026-11-13')")[0])
mid=SRC5.split("T_END=pd.Timestamp('2026-11-13')")[1].split("starts=list(")[0]
T_END=pd.Timestamp('2026-11-13'); exec("T_END=pd.Timestamp('2026-11-13')\n"+mid)
def serie(job):
    fs=glob.glob(f'/tmp/claude-0/r13/UBSR13_{job}A_*/*/report/*.htm')+glob.glob(f'/tmp/claude-0/r13/UBSR13_{job}H_*/*/report/*.htm')
    tr=sorted(sum([parse(f) for f in fs],[]),key=lambda x:x[1]); tr=[x for x in tr if x[1]>=pd.Timestamp('2024-09-26')]
    D={}
    for a,b_,p in tr:
        dd=np.datetime64(b_.normalize()); x=D.setdefault(dd,[0.0,0.0]); x[0]+=p; x[1]+=min(p,0.0)
    return D,tr
S={};TR={}
for j in ('DG0','DGJ2','DGJ3','DGJ5'): S[j],TR[j]=serie(j); print(j,len(TR[j]),round(sum(x[2] for x in TR[j]),1),flush=True)
def mixD(js):
    D={}
    for j in js:
        for k,(p,n) in S[j].items():
            x=D.setdefault(k,[0.0,0.0]); x[0]+=p/len(js); x[1]+=n/len(js)
    return D
OPT={'g di Wim (riferimento)':['DG0'],'V2':['DGJ2'],'V3':['DGJ3'],'V5':['DGJ5'],'V2+V3+V5 (un terzo ciascuno)':['DGJ2','DGJ3','DGJ5']}
all_starts=list(pd.date_range('2024-09-26',T_END-pd.Timedelta(days=150),freq='7D'))
fair=[d for d in all_starts if pd.Timestamp('2025-01-01')<=d<=pd.Timestamp('2025-06-30')]
def one(par):
    rz,ra,rg,kd,kj=par
    tot=[];fail=0;inc=0;mxd=0.0;mdd=0.0
    for st in starts:
        o1,d1,m1,dd1=phase(str(st.date()),0.10,rz,ra,rg,kd,kj); mxd=max(mxd,m1); mdd=max(mdd,dd1)
        if o1 in('daily','total'): fail+=1; continue
        if o1!='pass': inc+=1; continue
        d1n=pd.Timestamp(d1)+pd.Timedelta(days=1)
        o2,d2,m2,dd2=phase(str(d1n.date()),0.05,rz,ra,rg,kd,kj); mxd=max(mxd,m2); mdd=max(mdd,dd2)
        if o2 in('daily','total'): fail+=1; continue
        if o2!='pass': inc+=1; continue
        tot.append((pd.Timestamp(d2)-st).days)
    return dict(ok=len(tot),fail=fail,inc=inc,n=len(starts),med=float(np.median(tot)) if tot else np.nan,worst_day=round(mxd*100,2),dd=round(mdd*100,2))
rows=[]
if __name__=='__main__':
    base=dict(z=1.3,a=0.9,g=0.9,d=15.5,j=13.0)
    for sc in (1.0,1.5):
        for name,js in OPT.items():
            DOWD=mixD(js)
            b={k:v*sc for k,v in base.items()}; par=(b['z'],b['a'],b['g'],b['d'],b['j'])
            starts=all_starts; r1=one(par); starts=fair; r2=one(par)
            rows.append(dict(scala=sc,dow=name,dow_lotti=round(b['d']/10,2),fail_su90=r1['fail'],complete_su90=r1['ok'],worst_day=r1['worst_day'],dd=r1['dd'],fair_complete=r2['ok'],fair_n=r2['n'],fair_med=r2['med']))
            print(rows[-1],flush=True)
    pd.DataFrame(rows).to_csv('/home/user/GITHUB/report/CHALLENGE_DOW_NOSTRO_2026-12-02.csv',index=False)
    # correlazione settimanale/mensile dei profitti Dow fra varianti
    def ser(D):
        s=pd.Series({pd.Timestamp(k):v[0] for k,v in D.items()}).sort_index(); return s
    for fr in ('W','ME'):
        df=pd.DataFrame({j:ser(S[j]).resample(fr).sum() for j in S}).fillna(0)
        print(fr); print(df.corr().round(2))
    print('FINE')
