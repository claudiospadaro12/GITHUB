/* FTMO 1 Step. trail=1: limite perdita massima trailing a fine giornata (max(B0,saldo piu alto a fine giorno)-10%B0); 0: statico (B0-10%B0).
   cons=1: Consistency 50% (best day <= 50% del profitto totale) per passare e per i prelievi. split = quota del reward.
   Guardian giornaliero 2,8% (perdita realizzata esatta), Guardian totale 0,5% sopra il limite (fermata=violazione).
   out_phase: 0 challenge, 2 funded; out_breach; out_first: giorni al primo prelievo (-1); out_pay: prelievi (EUR);
   out_tgt: primo giorno con equity di fine giorno >= target (-1); out_pass: giorni per passare (-1). */
void run(int D,const double*pnl,const double*mr,const int*dayn,const char*monthend,int ns,const int*st,
         double B0,double k,int horizon,int trail,int cons,double split,
         int*out_phase,int*out_breach,int*out_first,double*out_pay,int*out_tgt,int*out_pass){
  const double gl=0.028*B0, ml=0.10*B0, gm=0.005*B0;
  for(int s=0;s<ns;s++){
    double E=B0,P=0.0,maxE=B0,best=0.0; int phase=0,br=0,first=-1,tgt=-1,pass=-1; int d0=st[s];
    for(int d=d0;d<D;d++){
      int days=dayn[d]-dayn[d0];
      if(days>horizon) break;
      double top=(trail&&maxE>B0)?maxE:B0; double fl=top-ml;
      double loss=-k*mr[d], dp;
      if(loss>=gl){ dp=-gl; E+=dp; }
      else{
        if(E+k*mr[d]<=fl+gm){br=1;break;}
        dp=k*pnl[d]; E+=dp;
      }
      if(E<=fl){br=1;break;}
      if(dp>best) best=dp;
      if(E>maxE) maxE=E;
      double prof=E-B0;
      if(phase==0){
        if(E>=B0*1.10){
          if(tgt<0) tgt=days;
          if(!cons || best<=0.5*prof){phase=2;pass=days;E=B0;maxE=B0;best=0.0;}
        }
      } else if(monthend[d] && E>B0){
        if(!cons || best<=0.5*prof){P+=split*prof;E=B0;maxE=B0;best=0.0; if(first<0) first=days;}
      }
    }
    if(!br && phase==2 && E>B0 && (!cons || best<=0.5*(E-B0))){P+=split*(E-B0); if(first<0) first=horizon;}
    out_phase[s]=phase; out_breach[s]=br; out_first[s]=first; out_pay[s]=P; out_tgt[s]=tgt; out_pass[s]=pass;
  }
}
