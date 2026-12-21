//+------------------------------------------------------------------+
//| ABTG_IndProbeMidas v1.10 - SOLA LETTURA, non apre ordini.        |
//| Solo tester. Legge i buffer degli indicatori usati dall'EA Midas |
//| (supertrend 10/3.5 e Ciclo_HTF_V08_8, piu PL_CICLO_HTF_V08_8) e  |
//| li scrive su CSV (Common\Files) sulle barre CHIUSE, per capire   |
//| quali buffer contengono trend/linea e se le due versioni del     |
//| ciclo coincidono.                                                |
//+------------------------------------------------------------------+
#property strict
#property version   "1.10"
#property tester_indicator "ABTG\\Senza Licenza\\supertrend.ex5"
#property tester_indicator "Ciclo_HTF_V08_8.ex5"
#property tester_indicator "PL_CICLO_HTF_V08_8.ex5"

input double InpMoltiplicatore = 3.5;
input int    InpPeriodo        = 10;
input int    InpBufferST       = 10;

int g_st=INVALID_HANDLE,g_c1=INVALID_HANDLE,g_c2=INVALID_HANDLE,g_f=INVALID_HANDLE;
datetime g_last=0;

string Val(const double x)
{
   if(x==EMPTY_VALUE || x==DBL_MAX || !MathIsValidNumber(x)) return "";
   return DoubleToString(x,8);
}

int OnInit()
{
   if(!MQLInfoInteger(MQL_TESTER)){ Print("IndProbe: solo tester"); return INIT_FAILED; }
   g_st=iCustom(_Symbol,PERIOD_CURRENT,"ABTG\\Senza Licenza\\supertrend",InpPeriodo,InpMoltiplicatore);
   g_c1=iCustom(_Symbol,PERIOD_CURRENT,"Ciclo_HTF_V08_8");
   g_c2=iCustom(_Symbol,PERIOD_CURRENT,"PL_CICLO_HTF_V08_8");
   Print("IndProbe: handle st=",g_st," ciclo=",g_c1," pl=",g_c2," err=",GetLastError());
   // v1.10: non si ferma se un ciclo non si carica: scrive comunque i buffer che ci sono
   if(g_st==INVALID_HANDLE){ Print("IndProbe: supertrend NON caricato"); return INIT_FAILED; }
   if(g_c1==INVALID_HANDLE) Print("IndProbe: Ciclo_HTF_V08_8 NON caricato (si prosegue)");
   g_f=FileOpen("ABTG_IND_PROBE_MIDAS.csv",FILE_WRITE|FILE_CSV|FILE_ANSI|FILE_COMMON,';');
   if(g_f==INVALID_HANDLE) return INIT_FAILED;
   string h="time;open;high;low;close";
   for(int b=0;b<InpBufferST;b++) h+=";st"+IntegerToString(b);
   h+=";cy0;cy1;pl0;pl1";
   FileWriteString(g_f,h+"\r\n");
   return INIT_SUCCEEDED;
}

void OnTick()
{
   datetime t0=iTime(_Symbol,PERIOD_CURRENT,0);
   if(t0==g_last||t0==0) return;
   g_last=t0;
   if(BarsCalculated(g_st)<=2) return;
   if(g_c1!=INVALID_HANDLE && BarsCalculated(g_c1)<=2) return;
   datetime t1=iTime(_Symbol,PERIOD_CURRENT,1);
   string s=TimeToString(t1,TIME_DATE|TIME_MINUTES)+";"+DoubleToString(iOpen(_Symbol,PERIOD_CURRENT,1),_Digits)
      +";"+DoubleToString(iHigh(_Symbol,PERIOD_CURRENT,1),_Digits)
      +";"+DoubleToString(iLow(_Symbol,PERIOD_CURRENT,1),_Digits)
      +";"+DoubleToString(iClose(_Symbol,PERIOD_CURRENT,1),_Digits);
   double v[1];
   for(int b=0;b<InpBufferST;b++) s+=";"+((CopyBuffer(g_st,b,1,1,v)==1)?Val(v[0]):"");
   for(int b=0;b<2;b++) s+=";"+((g_c1!=INVALID_HANDLE && CopyBuffer(g_c1,b,1,1,v)==1)?Val(v[0]):"");
   for(int b=0;b<2;b++) s+=";"+((g_c2!=INVALID_HANDLE && CopyBuffer(g_c2,b,1,1,v)==1)?Val(v[0]):"");
   FileWriteString(g_f,s+"\r\n");
}

void OnDeinit(const int reason)
{
   if(g_f!=INVALID_HANDLE){ FileClose(g_f); g_f=INVALID_HANDLE; }
   Print("IndProbe: fine");
}
