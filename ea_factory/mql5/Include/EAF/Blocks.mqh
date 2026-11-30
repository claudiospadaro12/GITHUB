//+------------------------------------------------------------------+
//| Blocks.mqh v1.00 (01/12/2026) - EA FACTORY, Modulo 1: mattoncini. |
//| Funzioni pure, senza stato: leggono le barre CHIUSE (shift 1).    |
//| ENTRY  : ritornano +1 (acquisto), -1 (vendita), 0 (niente).       |
//| FILTRI : ritornano true se l'ingresso e permesso.                 |
//| NON compilato dall'autore finche non lo dice il log.              |
//+------------------------------------------------------------------+
#property copyright "Claudio - EA Factory (proprietario)"

double Eaf_Buf(const int h,const int shift)
  {
   if(h==INVALID_HANDLE) return -1.0;
   double a[]; ArraySetAsSeries(a,true);
   if(CopyBuffer(h,0,shift,1,a)<1) return -1.0;
   return a[0];
  }

//--- ENTRY: breakout del canale di N barre (massimo/minimo delle N barre PRECEDENTI alla barra chiusa)
int Eaf_SigDonchian(const string sym,const ENUM_TIMEFRAMES tf,const int n)
  {
   if(n<2) return 0;
   double c1=iClose(sym,tf,1);
   int ih=iHighest(sym,tf,MODE_HIGH,n,2), il=iLowest(sym,tf,MODE_LOW,n,2);
   if(ih<0 || il<0) return 0;
   if(c1>iHigh(sym,tf,ih)) return 1;
   if(c1<iLow(sym,tf,il)) return -1;
   return 0;
  }

//--- ENTRY: eccesso RSI (mean reversion): sotto lo=acquisto, sopra hi=vendita
int Eaf_SigRsi(const int hRsi,const double lo,const double hi)
  {
   double r=Eaf_Buf(hRsi,1); if(r<0) return 0;
   if(r<lo) return 1;
   if(r>hi) return -1;
   return 0;
  }

//--- ENTRY: IBS = (chiusura-minimo)/(massimo-minimo) della barra chiusa: sotto lo=acquisto, sopra hi=vendita
int Eaf_SigIbs(const string sym,const ENUM_TIMEFRAMES tf,const double lo,const double hi)
  {
   double h=iHigh(sym,tf,1), l=iLow(sym,tf,1), c=iClose(sym,tf,1), rg=h-l;
   if(rg<=0) return 0;
   double v=(c-l)/rg;
   if(v<lo) return 1;
   if(v>hi) return -1;
   return 0;
  }

//--- FILTRO: trend con EMA (acquisto solo se la chiusura e sopra, vendita solo se sotto)
void Eaf_FTrendEma(const string sym,const ENUM_TIMEFRAMES tf,const int hEma,bool &okL,bool &okS)
  {
   double e=Eaf_Buf(hEma,1), c=iClose(sym,tf,1);
   if(e<=0){ okL=false; okS=false; return; }
   okL=(c>e); okS=(c<e);
  }

//--- FILTRO: volatilita relativa = ATR(shift1) / media dell'ATR delle lb barre precedenti, fra lo e hi
bool Eaf_FVolRel(const int hAtr,const int lb,const double lo,const double hi)
  {
   double a1=Eaf_Buf(hAtr,1); if(a1<=0 || lb<2) return false;
   double a[]; ArraySetAsSeries(a,true);
   if(CopyBuffer(hAtr,0,2,lb,a)<lb) return false;
   double s=0; for(int i=0;i<lb;i++) s+=a[i];
   double m=s/lb; if(m<=0) return false;
   double r=a1/m; return (r>=lo && r<=hi);
  }

//--- FILTRO: giorno della settimana; mask bit0=domenica ... bit6=sabato (es. lun-ven = 62)
bool Eaf_FDow(const int mask,const datetime t)
  {
   MqlDateTime d; TimeToStruct(t,d);
   return (((mask>>d.day_of_week)&1)==1);
  }

//--- FILTRO: compressione giornaliera: range di ieri < k * ATR(D1) di ieri
bool Eaf_FCompression(const string sym,const int hAtrD1,const double k)
  {
   double rg=iHigh(sym,PERIOD_D1,1)-iLow(sym,PERIOD_D1,1), a=Eaf_Buf(hAtrD1,1);
   if(a<=0 || rg<=0) return false;
   return (rg<k*a);
  }
