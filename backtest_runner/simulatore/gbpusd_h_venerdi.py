"""GBPUSD_H con chiusura del venerdi (FTMO Standard): fastsim con shield.friday_close_hr. Uso: gbpusd_h_venerdi.py"""
import sys,json,copy; sys.path.insert(0,'/home/user/GITHUB/ea_factory')
import fastsim as F, pandas as pd, numpy as np
s=json.load(open('/home/user/GITHUB/ea_factory/specs/EAF_RSIPB_GBPUSD_H.json')); d,m=F.carica_mercato(s['market'])
for frh in (-1,20,16):
    sp=copy.deepcopy(s); sp.setdefault('shield',{})['friday_close_hr']=frh; G=F.simula(sp,d,m)
    mon=lambda t:(t.dt.normalize()-pd.to_timedelta(t.dt.day_of_week,unit='D')); wk=(mon(G.t_out)>mon(G.t_in)).mean()
    mm=[F.metriche(G,a,b) for a,b in((2005,2014),(2015,2022),(2023,2026))]
    print('frh',frh,'n',len(G),'weekend %.1f%%'%(100*wk),' '.join('%d/%.2f'%(x['n'],x['pf']) for x in mm),'Rtot %.1f'%G.R.sum(),'maxdur h',(G.t_out-G.t_in).max()/pd.Timedelta(hours=1),flush=True)
