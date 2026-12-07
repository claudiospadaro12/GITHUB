import re,glob,statistics as st,sys,json
sys.path.insert(0,'/tmp/claude-0'); from parse_costi import deals
def num(s):
    s=s.replace('\xa0','').replace(' ',''); 
    try: return float(s)
    except: return 0.0
def analyze(p,S):
    D=deals(p); first={}; ins={}; rows=[]; ks=[]
    for c in D:
        if c[3] not in ('buy','sell') : continue
        sym,typ,dr,vol,pr=c[2],c[3],c[4],num(c[5]),num(c[6])
        if dr=='in': ins.setdefault((sym,vol),[]).append((typ,pr)); first[(sym,vol)]=c[12]
        elif dr=='out':
            q=ins.get((sym,vol)); prof=num(c[10])
            if q:
                t,e=q.pop(0); d=abs(pr-e)
                if d>0 and abs(prof)>0: ks.append(abs(prof)/(vol*d))
            rows.append((c[0],vol,prof,num(c[8]),num(c[9]),first.get((sym,vol),'?')))
    k=st.median(ks) if ks else None
    n=len(rows); vol=sum(r[1] for r in rows); com=sum(r[3] for r in rows); sw=sum(r[4] for r in rows); net=sum(r[2] for r in rows)
    from datetime import datetime
    d0=datetime.strptime(D[0][0][:10],'%Y.%m.%d'); d1=datetime.strptime(D[-1][0][:10],'%Y.%m.%d'); yrs=(d1-d0).days/365.25
    return dict(n=n,yrs=yrs,vol=vol,k=k,spread_cost=vol*S*k if k else None,com=com,swap=sw,net=net,sym=D[1][2] if len(D)>1 else '',comm=rows[0][5] if rows else '')
res={}
for f in sorted(glob.glob('/tmp/claude-0/r25/*B_M1_80000_2020*report*.htm')):
    r=analyze(f,0.35); res[r['comm']]=r
for f in glob.glob('/tmp/claude-0/r27x/UBSR27_MEDIOFW2_M1_80000_2020/*/report/*.htm'): r=analyze(f,0.015); res[r['comm']]=r
for f in glob.glob('/tmp/claude-0/r29x/UBSR29_MEDIOF60_M1_80000_2020/*/report/*.htm'): r=analyze(f,1.8); res[r['comm']]=r
for f in glob.glob('/tmp/claude-0/r33/UBSR33_MEDIOFW_M1_80000_2024/*/report/*.htm'): r=analyze(f,2.0); res[r['comm']]=r
for k,v in res.items(): print(k,{a:(round(b,2) if isinstance(b,float) else b) for a,b in v.items()})
json.dump(res,open('/tmp/claude-0/costi_legs.json','w'))
