//+------------------------------------------------------------------+
//|  ABTG_SpecMulti.mq5  v1.00 (17/12/2026)                           |
//|  SOLA LETTURA: nessuna funzione di trading, NON chiude il         |
//|  terminale. Per ogni simbolo della lista scrive una riga          |
//|  chiave=valore in MQL5\Files\ABTG_SPECMULTI.txt (contratto, lotto |
//|  minimo/passo/massimo, tick, stop level, swap, margine, valore di |
//|  1.00 di prezzo per 1 lotto nella valuta del conto, sessioni).    |
//+------------------------------------------------------------------+
#property version "1.00"
#property script_show_inputs
input string InpSymbols = "XAUUSD,USDJPY,U30USD,EURUSD,GBPUSD,NASUSD,D30EUR,USOIL";

string Dt(datetime t){ return TimeToString(t,TIME_MINUTES); }

string Riga(const string s)
  {
   string o="SYM="+s;
   if(!SymbolSelect(s,true)) return o+";TROVATO=0";
   double pt=SymbolInfoDouble(s,SYMBOL_POINT), ask=SymbolInfoDouble(s,SYMBOL_ASK), bid=SymbolInfoDouble(s,SYMBOL_BID);
   int dg=(int)SymbolInfoInteger(s,SYMBOL_DIGITS);
   o+=";TROVATO=1;DESC="+SymbolInfoString(s,SYMBOL_DESCRIPTION);
   o+=";PATH="+SymbolInfoString(s,SYMBOL_PATH);
   o+=";DIGITS="+IntegerToString(dg)+";POINT="+DoubleToString(pt,8);
   o+=";TICKSIZE="+DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_TICK_SIZE),8);
   o+=";TICKVALUE="+DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_TICK_VALUE),6);
   o+=";CONTRATTO="+DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_CONTRACT_SIZE),2);
   o+=";VMIN="+DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_MIN),4)+";VSTEP="+DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_STEP),4)+";VMAX="+DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_MAX),2);
   o+=";STOPS="+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_TRADE_STOPS_LEVEL))+";FREEZE="+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_TRADE_FREEZE_LEVEL));
   o+=";TRADEMODE="+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_TRADE_MODE))+";EXEC="+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_TRADE_EXEMODE));
   o+=";BID="+DoubleToString(bid,dg)+";ASK="+DoubleToString(ask,dg)+";SPREAD="+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_SPREAD));
   o+=";SWAPMODE="+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_SWAP_MODE))+";SWAPLONG="+DoubleToString(SymbolInfoDouble(s,SYMBOL_SWAP_LONG),4)+";SWAPSHORT="+DoubleToString(SymbolInfoDouble(s,SYMBOL_SWAP_SHORT),4)+";SWAP3="+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_SWAP_ROLLOVER3DAYS));
   double pr=0, mg=0, mgmin=0;
   if(ask>0 && OrderCalcProfit(ORDER_TYPE_BUY,s,1.0,ask,ask+1.0,pr)) o+=";VAL1PREZZO="+DoubleToString(pr,4); else o+=";VAL1PREZZO=NA";
   if(ask>0 && OrderCalcMargin(ORDER_TYPE_BUY,s,1.0,ask,mg)) o+=";MARGINE1LOTTO="+DoubleToString(mg,2); else o+=";MARGINE1LOTTO=NA";
   double vmin=SymbolInfoDouble(s,SYMBOL_VOLUME_MIN);
   if(ask>0 && OrderCalcMargin(ORDER_TYPE_BUY,s,vmin,ask,mgmin)) o+=";MARGINEVMIN="+DoubleToString(mgmin,2); else o+=";MARGINEVMIN=NA";
   string gg[]={"dom","lun","mar","mer","gio","ven","sab"};
   string ses="";
   for(int d=0;d<7;d++)
     {
      string r=""; datetime f,t;
      for(int k=0;k<10;k++){ if(!SymbolInfoSessionTrade(s,(ENUM_DAY_OF_WEEK)d,k,f,t)) break; r+=Dt(f)+"-"+Dt(t)+"/"; }
      ses+=gg[d]+"="+(r==""?"chiuso":r)+" ";
     }
   o+=";SESSIONI="+ses;
   return o;
  }

void OnStart()
  {
   string out="ABTG_SpecMulti v1.00 "+TimeToString(TimeLocal(),TIME_DATE|TIME_MINUTES)+"\r\n";
   out+="CONTO="+IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN))+";SERVER="+AccountInfoString(ACCOUNT_SERVER)+";VALUTA="+AccountInfoString(ACCOUNT_CURRENCY)+";LEVA="+IntegerToString(AccountInfoInteger(ACCOUNT_LEVERAGE))+";SALDO="+DoubleToString(AccountInfoDouble(ACCOUNT_BALANCE),2)+";ORASERVER="+TimeToString(TimeTradeServer(),TIME_DATE|TIME_MINUTES)+"\r\n";
   string lista[]; int n=StringSplit(InpSymbols,',',lista);
   for(int i=0;i<n;i++)
     {
      string s=lista[i]; StringTrimLeft(s); StringTrimRight(s);
      if(s=="") continue;
      string riga=Riga(s);
      if(StringFind(riga,"TROVATO=0")>=0)
        {
         string key=s; StringToUpper(key); string sim="";
         for(int j=0;j<SymbolsTotal(false);j++){ string nm=SymbolName(j,false), u=nm; StringToUpper(u); if(StringFind(u,StringSubstr(key,0,MathMin(4,StringLen(key))))>=0) sim+=nm+" "; }
         riga+=";SIMILI="+sim;
        }
      out+=riga+"\r\n";
     }
   int h=FileOpen("ABTG_SPECMULTI.txt",FILE_WRITE|FILE_TXT|FILE_ANSI);
   if(h!=INVALID_HANDLE){ FileWriteString(h,out); FileClose(h); }
   Print(out);
   Alert("ABTG_SpecMulti fatto: ABTG_SPECMULTI.txt in MQL5\\Files. Rilancia la riga PowerShell.");
  }
