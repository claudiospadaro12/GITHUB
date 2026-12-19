"""PF con slippage reale applicato ai report del tester. Uso: python3 slippage_pf.py <scratchpad>"""
import re, sys, glob, statistics as st
SP=sys.argv[1]; MODE=sys.argv[2] if len(sys.argv)>2 else 'abs'  # abs = valori assoluti (criteri); bps = scalati sul livello di prezzo (variante post hoc)
REF={'GOLD':3700.0,'NAS':26500.0,'US30':49000.0}
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>[\d. -]+</td><td>([^<]*)</td>')
def num(x): return float(x.replace(' ','').replace('\xa0',''))
# slippage x1: (ingresso, uscita SL) per unita prezzo, contratto, fattore EUR
GOLD=(2.5,0.3,100,0.93); IDX=(1.3,1.2,1,0.93)
JOBS=[('GoldenEmily','2013-15 1m',SP+'/r70x/UBSR70_C0A_M1_80000_2013',GOLD),('GoldenEmily','2020-26 1m',SP+'/r70x/UBSR70_C0B_M1_80000_2020',GOLD),('GoldenEmily','tick 2025-26',SP+'/r70x/UBSR70_C0T_M4_80000_2025',GOLD),
('StefyGold','2013-15 1m',SP+'/r37/x/UBSR37_S3MA_M1_80000_2013',GOLD),('StefyGold','2020-26 1m',SP+'/r37/x/UBSR37_S3MB_M1_80000_2020',GOLD),('StefyGold','tick 2025-26',SP+'/r37/x/UBSR37_S3MT_M4_80000_2025',GOLD),
('NasLory','2024-26 1m',SP+'/c33/UBSR33_MEDIOFW_M1_80000_2024',IDX),('NasLory','tick 2025-26',SP+'/c33/UBSR33_MEDIOFT_M4_80000_2025',IDX),
('ScalpTommy','2020-23 1m',SP+'/r63x/UBSR63_MEDIOFW1_M1_80000_2020',IDX),('ScalpTommy','2024-26 1m',SP+'/r63x/UBSR63_MEDIOFW2_M1_80000_2024',IDX),('ScalpTommy','tick 2025-26',SP+'/r63x/UBSR63_MEDIOFT_M4_80000_2025',IDX)]
REFP={'GoldenEmily':3700.0,'StefyGold':3700.0,'NasLory':26500.0,'ScalpTommy':49000.0}
def pf(x):
    w=sum(v for v in x if v>0); l=-sum(v for v in x if v<0); return w/l if l else float('inf')
print(f"{'EA':12s} {'finestra':13s} {'n':>4s} {'PF x0':>6s} {'x0,5':>6s} {'x1':>6s} {'x2':>6s} {'netto0':>9s} {'netto x1':>9s}  costo x1 (%netto)")
res=[]
for ea,win,d,(se,sx,ct,fx) in JOBS:
    h=glob.glob(d+'/**/*.htm',recursive=True)[0]
    t=open(h,'rb').read().decode('utf-16')
    outs=[]; 
    for m in row.finditer(t):
        ts,ty,io,vol,price,com,sw,pr,cm=m.groups()
        if io!='out': continue
        net=num(com)+num(sw)+num(pr); v=float(vol)
        pr_px=float(price); f=(pr_px/REFP[ea]) if MODE=='bps' else 1.0
        ent=se*f*v*ct*fx; ex=(sx*f*v*ct*fx) if cm.strip().lower().startswith('sl') else 0.0
        outs.append((net,ent,ex))
    n=len(outs); pfs=[]
    for k in (0,0.5,1,2): pfs.append(pf([a-k*(b+c) for a,b,c in outs]))
    n0=sum(a for a,_,_ in outs); n1=sum(a-(b+c) for a,b,c in outs)
    print(f"{ea:12s} {win:13s} {n:4d} {pfs[0]:6.2f} {pfs[1]:6.2f} {pfs[2]:6.2f} {pfs[3]:6.2f} {n0:9.0f} {n1:9.0f}  {100*(n0-n1)/n0 if n0>0 else 0:5.0f}%")
    res.append((ea,win,n,*pfs,n0,n1))
import csv
w=csv.writer(open('slippage_pf_dati_'+MODE+'.csv','w',newline='')); w.writerow(['ea','finestra','n','pf0','pf_x05','pf_x1','pf_x2','netto0','netto_x1']); [w.writerow(r) for r in res]
