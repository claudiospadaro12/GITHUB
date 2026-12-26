/* FTMO 2 Step: out_phase: 0 in challenge fase1, 1 fase2, 2 funded ; out_breach ; out_first (giorni al primo payout, -1) ; out_pay (EUR prelevati) */
void run(int D,const double*pnl,const double*mr,const int*dayn,const char*monthend,int ns,const int*st,
         double B0,double k,int horizon,int*out_phase,int*out_breach,int*out_first,double*out_pay){
  const double gl=0.047*B0, tl=0.10*B0, gtl=0.095*B0;
  for(int s=0;s<ns;s++){
    double E=B0,P=0.0; int phase=0,br=0,first=-1; int d0=st[s];
    for(int d=d0;d<D;d++){
      if(dayn[d]-dayn[d0]>horizon) break;
      double loss=-k*mr[d];
      if(loss>=gl){ E-=gl; }
      else{
        if(E+k*mr[d]<=B0-gtl){br=1;break;}
        E+=k*pnl[d];
      }
      if(E<=B0-tl){br=1;break;}
      if(phase==0 && E>=B0*1.10){phase=1;E=B0;continue;}
      if(phase==1 && E>=B0*1.05){phase=2;E=B0;continue;}
      if(phase==2 && monthend[d] && E>B0){P+=0.8*(E-B0); E=B0; if(first<0) first=dayn[d]-dayn[d0];}
    }
    if(!br && phase==2 && E>B0){P+=0.8*(E-B0); if(first<0) first=horizon;}
    out_phase[s]=phase; out_breach[s]=br; out_first[s]=first; out_pay[s]=P;
  }
}
