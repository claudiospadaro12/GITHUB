// v2: distanze assolute per operazione (stop, limit, trailing SL start/size, TrailTP start/size). gcc -O2 -shared -fPIC -o oil_sim2.so oil_sim2.c
#include <stdint.h>
void simula2(int64_t nbar,const double*op,const double*hi,const double*lo,int64_t n,const int64_t*start,const int32_t*dir,const double*entry,
             const double*stp,const double*lim,const double*tsa,const double*tza,const double*tpa,const double*tpz,
             double sp,int64_t maxbar,double*out,int64_t*dur){
  for(int64_t i=0;i<n;i++){
    int64_t s=start[i]; double e=entry[i]; int d=dir[i];
    double sl,tp,ext,adv,tpl; double res=0; int64_t k; int done=0; int tpon=0;
    if(d>0){ sl=e-stp[i]; tp=e+lim[i]; ext=e; adv=e; tpl=0; }
    else   { sl=e+stp[i]; tp=e-lim[i]; ext=e; adv=e; tpl=0; }
    int64_t end=s+maxbar; if(end>nbar) end=nbar;
    for(k=s+1;k<end;k++){
      if(d>0){
        double h=hi[k], l=lo[k], o=op[k];
        if(l<=sl){ res=(o<sl?o:sl)-e; done=1; break; }
        if(tpon && h>=tpl){ res=(o>tpl?o:tpl)-e; done=1; break; }
        if(h>=tp){ res=(o>tp?o:tp)-e; done=1; break; }
        if(h>ext) ext=h;
        if(l<adv) adv=l;
        if(ext-e>=tsa[i]){ double ns=ext-tza[i]; if(ns>sl) sl=ns; }
        if(tpz[i]>0 && e-adv>=tpa[i]){ tpon=1; tpl=adv+tpz[i]; }
      } else {
        double h=hi[k]+sp, l=lo[k]+sp, o=op[k]+sp;
        if(h>=sl){ res=e-(o>sl?o:sl); done=1; break; }
        if(tpon && l<=tpl){ res=e-(o<tpl?o:tpl); done=1; break; }
        if(l<=tp){ res=e-(o<tp?o:tp); done=1; break; }
        if(l<ext) ext=l;
        if(h>adv) adv=h;
        if(e-ext>=tsa[i]){ double ns=ext+tza[i]; if(ns<sl) sl=ns; }
        if(tpz[i]>0 && adv-e>=tpa[i]){ tpon=1; tpl=adv-tpz[i]; }
      }
    }
    if(!done){ int64_t kk=(k>=nbar?nbar-1:k); double c=op[kk]; res = d>0 ? c-e : e-(c+sp); }
    out[i]=res; dur[i]=k-s;
  }
}
