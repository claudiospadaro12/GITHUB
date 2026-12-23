import pickle,sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, datetime as dt
O=sys.argv[1]; R=pickle.load(open(O+"/_ris.pkl","rb"))
tit={"A_2020_26":"Curva A: somma di 14 set MEDIO, test a 1 minuto 2020-26","B_2025_26":"Curva B: somma di 6 set MEDIO, test a tick reali 2025-26"}
for k,fn in (("A_2020_26","curva_A.png"),("B_2025_26","curva_B.png")):
    r=R[k]; x=[dt.datetime.strptime(g,"%Y.%m.%d") for g,_ in r["curva"]]
    fig,a=plt.subplots(figsize=(9,3.6))
    for n,s in r["serie"].items(): a.plot(x,s,lw=0.8,color="#b8bcc4")
    a.plot(x,[c for _,c in r["curva"]],lw=2.2,color="#1f3a5f",label="portafoglio (somma dei profitti chiusi)")
    a.plot([],[],lw=0.8,color="#b8bcc4",label="singoli EA")
    a.set_title(tit[k],fontsize=10,loc="left"); a.grid(alpha=.25); a.legend(frameon=False,loc="upper left",fontsize=8)
    a.set_ylabel("profitto chiuso cumulato"); a.tick_params(labelsize=8)
    plt.tight_layout(); plt.savefig(O+"/"+fn,dpi=170); plt.close()
    print(fn,round(r["netto"]),round(r["dd"]),r["mneg"],r["nm"],r["peggior"],{x:round(v,2) for x,v in r["med"].items()})
