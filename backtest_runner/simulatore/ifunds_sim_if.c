/* iFunds: per ogni partenza: breach (1/0), prelievi totali (EUR, politica W) e prelievi con split. mode 0: W mensile, 1: K senza prelievi.
 monthend[d]=1 se d e' l'ultimo giorno di dati del mese. horizon in giorni di calendario. */
void run(int D,const double*pnl,const double*mr,const int*dayn,const char*monthend,int ns,const int*st,
         double B0,double dd,double k,int horizon,int mode,int*out_breach,double*out_withdrawn,double*out_final){
  for(int s=0;s<ns;s++){
    double E=B0,W=0.0; int br=0; int d0=st[s]; int last=d0;
    for(int d=d0;d<D;d++){
      if(dayn[d]-dayn[d0]>horizon) break;
      last=d;
      double eqmin=E+k*mr[d];
      if(eqmin<=B0*(1.0-dd)){br=1;break;}
      E+=k*pnl[d];
      if(E<=B0*(1.0-dd)){br=1;break;}
      if(mode==0 && monthend[d] && E>B0){W+=E-B0;E=B0;}
    }
    if(!br && mode==0 && E>B0){W+=E-B0;E=B0;}  /* ultimo prelievo a fine orizzonte */
    out_breach[s]=br; out_withdrawn[s]=W; out_final[s]=E;
  }
}
