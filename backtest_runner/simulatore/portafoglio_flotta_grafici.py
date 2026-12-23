import pickle,sys,glob
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, datetime as dt
O=sys.argv[1]
R=pickle.load(open(O+"/_ris.pkl","rb"))
ren={"HangsanJPY":"YenZoe","DowNostro":"DowCla","GoldNewC":"ZoeGoldie","LiveportD":"GoldHarbor"}
tit={"A_2020_26":"A) 14 EA MEDIO, 1 minuto 2020-26 (ognuno su 80.000: somma, non un portafoglio dimensionato)",
     "B_2025_26":"B) 6 EA MEDIO, tick 2025-26 (somma sull'equity base 80.000)"}
fig,ax=plt.subplots(2,1,figsize=(11,9))
for a,k in zip(ax,("A_2020_26","B_2025_26")):
    r=R[k]; x=[dt.datetime.strptime(g,"%Y.%m.%d") for g,_ in r["curva"]]
    for n,s in r["serie"].items(): a.plot(x,s,lw=0.8,color="#b8bcc4")
    a.plot(x,[c for _,c in r["curva"]],lw=2.2,color="#1f5fbf",label="portafoglio (somma)")
    a.set_title(tit[k],fontsize=10,loc="left"); a.grid(alpha=.25); a.legend(frameon=False,loc="upper left",bbox_to_anchor=(0,0.7))
    a.set_ylabel("profitto chiuso cumulato (EUR)")
    a.text(0.01,0.86,"netto %s   DD chiuso %s\nmesi negativi %d/%d   giorno peggiore %s (%s)"%(format(r['netto'],',.0f'),format(r['dd'],',.0f'),r['mneg'],r['nm'],format(r['peggior'][1],',.0f'),r['peggior'][0]),transform=a.transAxes,fontsize=9)
plt.tight_layout(); plt.savefig(O+"/curva_flotta.png",dpi=130)
fig,ax=plt.subplots(1,2,figsize=(15,6.8),gridspec_kw={"width_ratios":[14,6]})
for a,k in zip(ax,("A_2020_26","B_2025_26")):
    r=R[k]; n=[ren.get(x,x) for x in r["nomi"]]; M=np.array(r["res"]["w"][1])
    a.imshow(M,cmap="RdBu_r",vmin=-1,vmax=1)
    a.set_xticks(range(len(n))); a.set_yticks(range(len(n))); a.set_xticklabels(n,rotation=60,ha="right",fontsize=8); a.set_yticklabels(n,fontsize=8)
    for i in range(len(n)):
        for j in range(len(n)): a.text(j,i,("%.1f"%M[i,j]).replace("0.","."),ha="center",va="center",fontsize=6.5)
    a.set_title("%s: correlazione settimanale (media %.2f)"%(k,r['med']['w']),fontsize=10)
plt.tight_layout(); plt.savefig(O+"/correlazioni_settimanali.png",dpi=130)
for f in glob.glob(O+"/*.csv"):
    s=open(f,encoding="utf-8-sig").read()
    for a,b in ren.items(): s=s.replace(a,b)
    open(f,"w",encoding="utf-8-sig").write(s)
