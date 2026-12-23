# Correlazioni e curva della flotta dai report del tester gia tradotti (stessa fonte che avrebbe letto il Portfolio dell'app UBS).
# Uso: python3 -I portafoglio_flotta_report.py <cartella_report_en> <cartella_out>
import re,sys,glob,os,csv,math
from collections import defaultdict
import datetime as dt
SRC,OUT=sys.argv[1],sys.argv[2]
os.makedirs(OUT,exist_ok=True)
GA=["R25_T02B_2020","R25_T04B_2020","R25_T06B_2020","R25_T08B_2020","R25_T10B_2020","R25_T12B_2020","R37_S1MB_2020","R37_S2MB_2020","R37_S3MB_2020","R37_S4MB_2020","R37_S5MB_2020","R37_S6MB_2020","R27_MEDIOFW2_2020","R29_MEDIOF60_2020"]
GB=["R27_MEDIOFT1_2025","R29_MEDIOF60T_2025","R33_MEDIOFT_2025","R37_S3MT_2025","R70_C0T_2025","R63_MEDIOFT_2025"]
def leggi(n):
    t=open(os.path.join(SRC,n+".htm"),encoding="utf-16",errors="replace").read()
    i=t.find("Deals</b>") if "Deals</b>" in t else t.find("<b>Deals")
    day=defaultdict(float); nome=None; ntr=0
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>",t,re.S):
        c=[re.sub(r"<[^>]+>","",x).strip().replace("&nbsp;"," ") for x in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>",r,re.S)]
        if len(c)>=13 and re.match(r"\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d",c[0]) and c[4] in("in","out"):
            f=lambda s: float(s.replace(" ","").replace("\xa0","") or 0)
            net=f(c[8])+f(c[9])+f(c[10])
            day[c[0][:10]]+=net
            if c[4]=="in" and not nome: nome=re.sub(r"\s*(PROP|MEDIO|ALTO).*","",c[12]).strip() or n
            if c[4]=="out": ntr+=1
    return nome or n,dict(day),ntr
def corr(a,b):
    n=len(a); ma=sum(a)/n; mb=sum(b)/n
    sa=math.sqrt(sum((x-ma)**2 for x in a)); sb=math.sqrt(sum((x-mb)**2 for x in b))
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sa*sb) if sa>0 and sb>0 else float("nan")
def per(d,key):
    o=defaultdict(float)
    for k,v in d.items():
        y,m,dd=map(int,k.split("."))
        if key=="d": kk=k
        elif key=="w":
            iso=dt.date(y,m,dd).isocalendar(); kk=(iso[0],iso[1])
        else: kk=(y,m)
        o[kk]+=v
    return o
def run(sigla,lista,base):
    S={}
    for n in lista:
        nome,d,ntr=leggi(n)
        S[nome if nome not in S else nome+"_"+n]=(d,ntr,n)
    nomi=list(S)
    giorni=sorted({k for d,_,_ in S.values() for k in d})
    d0,d1=giorni[0],giorni[-1]
    # calendario giornaliero completo di giorni di mercato (tutti i giorni con almeno un deal)
    righe=[]
    res={}
    for key,lab in (("d","giornaliera"),("w","settimanale"),("m","mensile")):
        ser={n:per(S[n][0],key) for n in nomi}
        ks=sorted({k for s in ser.values() for k in s})
        M=[[corr([ser[a].get(k,0.0) for k in ks],[ser[b].get(k,0.0) for k in ks]) for b in nomi] for a in nomi]
        res[key]=(ks,M)
        with open(os.path.join(OUT,f"{sigla}_correlazione_{lab}.csv"),"w",newline="",encoding="utf-8-sig") as f:
            w=csv.writer(f,delimiter=";"); w.writerow([""]+nomi)
            for a,r in zip(nomi,M): w.writerow([a]+[f"{x:.2f}" for x in r])
    # curva
    cum=0.0; curva=[]; per_ea={n:0.0 for n in nomi}; serie={n:[] for n in nomi}
    for g in giorni:
        tot=sum(S[n][0].get(g,0.0) for n in nomi); cum+=tot
        for n in nomi:
            per_ea[n]+=S[n][0].get(g,0.0); serie[n].append(per_ea[n])
        curva.append((g,cum))
    picco=0; dd=0
    for g,c in curva:
        picco=max(picco,c); dd=min(dd,c-picco)
    gd=defaultdict(float)
    for g in giorni: gd[g]=sum(S[n][0].get(g,0.0) for n in nomi)
    peggior=min(gd.items(),key=lambda x:x[1])
    mens=per({g:v for g,v in gd.items()},"m"); mneg=sum(1 for v in mens.values() if v<0)
    with open(os.path.join(OUT,f"{sigla}_curva.csv"),"w",newline="",encoding="utf-8-sig") as f:
        w=csv.writer(f,delimiter=";"); w.writerow(["data","portafoglio_cumulato"]+nomi)
        for i,(g,c) in enumerate(curva): w.writerow([g,f"{c:.2f}"]+[f"{serie[n][i]:.2f}" for n in nomi])
    # tabella strategie
    info=[(n,S[n][2],S[n][1],per_ea[n]) for n in nomi]
    # coppie alte
    ks,M=res["m"]; alte=[(nomi[i],nomi[j],M[i][j]) for i in range(len(nomi)) for j in range(i+1,len(nomi)) if M[i][j]>=0.5]
    ksw,Mw=res["w"]; altew=[(nomi[i],nomi[j],Mw[i][j]) for i in range(len(nomi)) for j in range(i+1,len(nomi)) if Mw[i][j]>=0.5]
    media=lambda MM: sum(MM[i][j] for i in range(len(nomi)) for j in range(i+1,len(nomi)))/(len(nomi)*(len(nomi)-1)/2)
    return dict(nomi=nomi,info=info,d0=d0,d1=d1,netto=cum,dd=dd,peggior=peggior,mneg=mneg,nm=len(mens),res=res,alte=alte,altew=altew,
                med={k:media(res[k][1]) for k in res},curva=curva,serie=serie,base=base)
if __name__=="__main__":
    import json
    out={}
    for sigla,lista in (("A_2020_26",GA),("B_2025_26",GB)):
        r=run(sigla,lista,80000.0); out[sigla]=r
        print(sigla,r["d0"],r["d1"],"netto",round(r["netto"]),"DD",round(r["dd"]),"peggior",r["peggior"],"mesi neg",r["mneg"],"/",r["nm"])
        print(" medie corr",{k:round(v,2) for k,v in r["med"].items()})
        print(" coppie mensili >=0,5:",[(a,b,round(c,2)) for a,b,c in r["alte"]])
        print(" coppie settimanali >=0,5:",[(a,b,round(c,2)) for a,b,c in r["altew"]])
        for n,rep,ntr,tot in r["info"]: print("  ",n.ljust(22),rep.ljust(20),ntr,round(tot))
    import pickle; pickle.dump(out,open(os.path.join(OUT,"_ris.pkl"),"wb"))
