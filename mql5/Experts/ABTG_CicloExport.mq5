//+------------------------------------------------------------------+
//| ABTG_CicloExport v1.10 - SOLA LETTURA, non apre ordini.          |
//| Carica l'indicatore PL_CICLO_HTF_V08_8 (scatola nera, input di   |
//| default) e scrive su CSV (Common\Files) i valori di tutti i      |
//| buffer sulle barre CHIUSE, insieme a OHLC. Alla fine scrive anche|
//| i valori FINALI delle ultime barre per verificare il ridisegno.  |
//+------------------------------------------------------------------+
#property strict
#property version   "1.10"
#property tester_indicator "PL_CICLO_HTF_V08_8.ex5"

input string InpIndicatore = "PL_CICLO_HTF_V08_8";
input string InpTag        = "X";
input int    InpBuffers    = 12;
input int    InpFinali     = 1500;
input int    InpMinDa      = 0;      // finestra di scrittura: minuto del giorno (ora SERVER) di apertura barra, da (incluso)
input int    InpMinA       = 1440;   // ... a (escluso)

int      g_h = INVALID_HANDLE;
int      g_f = INVALID_HANDLE;
datetime g_last = 0;
string   g_name;

string Val(const double x)
{
   if(x==EMPTY_VALUE || x==DBL_MAX || !MathIsValidNumber(x)) return "";
   return DoubleToString(x,8);
}

int OnInit()
{
   g_h = iCustom(_Symbol,PERIOD_CURRENT,InpIndicatore);
   if(g_h==INVALID_HANDLE){ Print("CICLOEXP: iCustom fallito, errore ",GetLastError()); return INIT_FAILED; }
   g_name = "CICLO_"+_Symbol+"_"+EnumToString((ENUM_TIMEFRAMES)Period())+"_"+InpTag;
   g_f = FileOpen(g_name+".csv",FILE_WRITE|FILE_CSV|FILE_ANSI|FILE_COMMON,';');
   if(g_f==INVALID_HANDLE){ Print("CICLOEXP: FileOpen fallito ",GetLastError()); return INIT_FAILED; }
   string h="time;open;high;low;close";
   for(int b=0;b<InpBuffers;b++) h+=";b"+IntegerToString(b);
   FileWriteString(g_f,h+"\r\n");
   Print("CICLOEXP: avviato ",g_name," buffer 0..",InpBuffers-1);
   return INIT_SUCCEEDED;
}

void OnTick()
{
   datetime t0 = iTime(_Symbol,PERIOD_CURRENT,0);
   if(t0==g_last || t0==0) return;
   g_last = t0;
   if(BarsCalculated(g_h)<=2) return;
   datetime t1 = iTime(_Symbol,PERIOD_CURRENT,1);
   MqlDateTime dt; TimeToStruct(t1,dt); int mm = dt.hour*60+dt.min;
   if(mm<InpMinDa || mm>=InpMinA) return;
   string s = TimeToString(t1,TIME_DATE|TIME_MINUTES)+";"+DoubleToString(iOpen(_Symbol,PERIOD_CURRENT,1),_Digits)
              +";"+DoubleToString(iHigh(_Symbol,PERIOD_CURRENT,1),_Digits)
              +";"+DoubleToString(iLow(_Symbol,PERIOD_CURRENT,1),_Digits)
              +";"+DoubleToString(iClose(_Symbol,PERIOD_CURRENT,1),_Digits);
   double v[1];
   for(int b=0;b<InpBuffers;b++)
   {
      if(CopyBuffer(g_h,b,1,1,v)==1) s += ";"+Val(v[0]); else s += ";";
   }
   FileWriteString(g_f,s+"\r\n");
}

void OnDeinit(const int reason)
{
   if(g_f!=INVALID_HANDLE){ FileClose(g_f); g_f=INVALID_HANDLE; }
   if(g_h!=INVALID_HANDLE)
   {
      int n = (InpFinali>0)? MathMin(InpFinali, Bars(_Symbol,PERIOD_CURRENT)-2) : 0;
      if(n>10 && BarsCalculated(g_h)>0)
      {
         int ff = FileOpen(g_name+"_FINALE.csv",FILE_WRITE|FILE_CSV|FILE_ANSI|FILE_COMMON,';');
         if(ff!=INVALID_HANDLE)
         {
            string h="time";
            for(int b=0;b<InpBuffers;b++) h+=";b"+IntegerToString(b);
            FileWriteString(ff,h+"\r\n");
            datetime tt[];
            ArraySetAsSeries(tt,false);
            int nt=CopyTime(_Symbol,PERIOD_CURRENT,1,n,tt);
            string lines[];
            ArrayResize(lines,MathMax(nt,0));
            for(int i=0;i<nt;i++) lines[i]=TimeToString(tt[i],TIME_DATE|TIME_MINUTES);
            for(int b=0;b<InpBuffers;b++)
            {
               double a[];
               ArraySetAsSeries(a,false);
               int g=CopyBuffer(g_h,b,1,n,a);
               for(int i=0;i<nt;i++) lines[i] += ";"+((g==nt)? Val(a[i]) : "");
            }
            for(int i=0;i<nt;i++) FileWriteString(ff,lines[i]+"\r\n");
            FileClose(ff);
         }
      }
      IndicatorRelease(g_h);
   }
   Print("CICLOEXP: fine ",g_name);
}
