/* FTMO 1 Step, solo Challenge (+10%). mode: 0 G esatto, 1 GAP, 2 NOG (come c1s_sim1.c).
   trail=1: limite perdita massima = max(B0, saldo piu alto di fine giorno) - 10% B0 (solo in salita); 0: statico.
   cons=1: passa solo se E>=tgt e giorno migliore <= 50% del profitto totale; altrimenti continua.
   status: 1 passata, 0 aperta, -1 fallita giornaliera, -2 fallita totale (Guardian totale = limite + 0,5% B0).
   out_tgt: giorni al primo E>=tgt (-1). */
void run(int D,const double*pnl,const double*mr,const int*dayn,int ns,const int*st,int mode,int trail,int cons,
         double B0,double dl,double gl,double ml,double gm,int*out_status,int*out_day,int*out_gs,int*out_tgt){
  double tgt=B0*1.10;
  for(int s=0;s<ns;s++){
    double E=B0,maxE=B0,best=0.0; int status=0,days=0,gs=0,tg=-1; int d0=st[s];
    for(int d=d0;d<D;d++){
      double top=(trail&&maxE>B0)?maxE:B0; double fl=top-ml; double fg=fl+gm;
      double loss=-mr[d],dp; double eqmin=E+mr[d];
      int dd=dayn[d]-dayn[d0]+1;
      if(mode==2){
        if(loss>=dl){status=-1;days=dd;break;}
        if(eqmin<=fl){status=-2;days=dd;break;}
        dp=pnl[d]; E+=dp;
      } else {
        if(loss>=gl){
          gs++; double real=(mode==0)?gl:loss;
          if(real>=dl){status=-1;days=dd;break;}
          dp=-real; E+=dp;
        } else {
          if(eqmin<=fg){status=-2;days=dd;break;}
          dp=pnl[d]; E+=dp;
        }
        if(E<=fg){status=-2;days=dd;break;}
      }
      if(E<=fl){status=-2;days=dd;break;}
      if(dp>best) best=dp;
      if(E>maxE) maxE=E;
      if(E>=tgt){
        if(tg<0) tg=dd;
        if(!cons || best<=0.5*(E-B0)){status=1;days=dd;break;}
      }
    }
    out_status[s]=status;out_day[s]=days;out_gs[s]=gs;out_tgt[s]=tg;
  }
}
