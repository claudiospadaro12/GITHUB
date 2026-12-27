/* FTMO 2-Step: Challenge +10% poi Verification +5%, perdita massima 10% STATICA su B0 (per fase), giornaliera 5%,
   minimo 4 giorni di trading per fase (giorno con pnl o minimo flottante diverso da 0 = proxy di 'posizione aperta').
   mode: 0 G esatto (Guardian giornaliero gl chiude e prosegue al livello), 1 GAP, 2 NOG (come c1t_sim.c).
   La fase 2 parte il giorno dopo il passaggio della fase 1 con saldo B0 (nuova fase).
   status: 2 completate entrambe, 1 fase 1 passata e fase 2 aperta, 0 fase 1 aperta, -1 fallita giornaliera, -2 fallita totale.
   out_p1: giorni (dalla partenza) al passaggio della fase 1 (-1); out_day: giorni al passaggio della fase 2 o alla fine. */
void run(int D,const double*pnl,const double*mr,const int*dayn,int ns,const int*st,int mode,int mind,
         double B0,double dl,double gl,double ml,double gm,int*out_status,int*out_day,int*out_gs,int*out_p1){
  for(int s=0;s<ns;s++){
    double E=B0; int status=0,days=0,gs=0,p1=-1,ph=1,td=0; int d0=st[s]; double fl=B0-ml, fg=fl+gm;
    for(int d=d0;d<D;d++){
      double tgt=B0*(ph==1?1.10:1.05);
      double loss=-mr[d],dp; double eqmin=E+mr[d];
      int dd=dayn[d]-dayn[d0]+1;
      if(pnl[d]!=0.0||mr[d]!=0.0) td++;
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
      if(E>=tgt && td>=mind){
        if(ph==1){p1=dd; ph=2; E=B0; td=0; status=1; days=dd; continue;}
        status=2; days=dd; break;
      }
      status=(ph==1)?0:1; days=dd;
    }
    out_status[s]=status;out_day[s]=days;out_gs[s]=gs;out_p1[s]=p1;
  }
}
