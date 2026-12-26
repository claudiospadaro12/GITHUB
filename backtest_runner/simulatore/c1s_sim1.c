#include <math.h>
/* per ogni partenza s: scenario mode 0=G esatto, 1=GAP, 2=NOG.
 out_status[s]: 1 passata, 0 aperta (dati finiti), -1 fallita giorn., -2 fallita totale/guardian tot.
 out_day[s]: giorni di calendario; out_gs[s]: giorni con guardian scattato */
void run(int D,const double*pnl,const double*mr,const int*dayn,int ns,const int*st,int mode,
         double B0,double tgt,double dl,double gl,double tl,double gtl,int*out_status,int*out_day,int*out_gs){
  for(int s=0;s<ns;s++){
    double E=B0; int status=0,days=0,gs=0; int d0=st[s];
    for(int d=d0;d<D;d++){
      double loss=-mr[d]; double eqmin=E+mr[d];
      if(eqmin<=B0-tl+1e-9 && 0){}
      if(mode==2){
        if(loss>=dl){status=-1;days=dayn[d]-dayn[d0]+1;break;}
        if(eqmin<=B0-tl){status=-2;days=dayn[d]-dayn[d0]+1;break;}
        E+=pnl[d];
      } else {
        if(loss>=gl){
          gs++;
          double real=(mode==0)?gl:loss;
          if(real>=dl){status=-1;days=dayn[d]-dayn[d0]+1;break;}
          E-=real;
        } else {
          if(eqmin<=B0-gtl){status=-2;days=dayn[d]-dayn[d0]+1;break;}
          E+=pnl[d];
        }
        if(E<=B0-gtl){status=-2;days=dayn[d]-dayn[d0]+1;break;}
      }
      if(E<=B0-tl){status=-2;days=dayn[d]-dayn[d0]+1;break;}
      if(E>=tgt){status=1;days=dayn[d]-dayn[d0]+1;break;}
    }
    out_status[s]=status;out_day[s]=days;out_gs[s]=gs;
  }
}
