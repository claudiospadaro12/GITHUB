// Simulatore uscite UBS (modello approssimato) su M1: SL/TP in % ATR, trailing SL. Compilare: gcc -O2 -shared -fPIC -o oil_sim.so oil_sim.c
#include <stdint.h>
// ritorna pnl per barile (USD) per ogni operazione
void simula(int64_t nbar,const double*op,const double*hi,const double*lo,int64_t n,const int64_t*start,const int32_t*dir,const double*entry,const double*atr,
            double stop,double limit,double tstart,double tsize,double sp,int64_t maxbar,double*out,int64_t*dur){
  for(int64_t i=0;i<n;i++){
    int64_t s=start[i]; double e=entry[i], a=atr[i]; int d=dir[i];
    double sl,tp,ext; double res=0; int64_t k; int done=0;
    if(d>0){ sl=e-stop*a; tp=e+limit*a; ext=e; }
    else   { sl=e+stop*a; tp=e-limit*a; ext=e; }
    int64_t end=s+maxbar; if(end>nbar) end=nbar;
    for(k=s+1;k<end;k++){
      if(d>0){
        double h=hi[k], l=lo[k], o=op[k];
        if(l<=sl){ res=(o<sl?o:sl)-e; done=1; break; }
        if(h>=tp){ res=(o>tp?o:tp)-e; done=1; break; }
        if(h>ext) ext=h;
        if(ext-e>=tstart*a){ double ns=ext-tsize*a; if(ns>sl) sl=ns; }
      } else {
        double h=hi[k]+sp, l=lo[k]+sp, o=op[k]+sp;   // ask
        if(h>=sl){ res=e-(o>sl?o:sl); done=1; break; }
        if(l<=tp){ res=e-(o<tp?o:tp); done=1; break; }
        if(l<ext) ext=l;
        if(e-ext>=tstart*a){ double ns=ext+tsize*a; if(ns<sl) sl=ns; }
      }
    }
    if(!done){ int64_t kk=(k>=nbar?nbar-1:k); double c=(op[kk]); res = d>0 ? c-e : e-(c+sp); }
    out[i]=res; dur[i]=k-s;
  }
}
