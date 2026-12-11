//+------------------------------------------------------------------+
//|  ABTG_SpecSimbolo.mq5  v1.00 (11/12/2026)                         |
//|  SOLA LETTURA: nessuna funzione di trading, NON chiude il         |
//|  terminale. Scrive MQL5\Files\ABTG_SPEC_<simbolo>.txt con le      |
//|  specifiche usate per controllare i set FTMO (contratto, tick,    |
//|  volumi, stop level, swap, sessioni del venerdi, valore di 1      |
//|  punto per 1 lotto nella valuta del conto, margine).              |
//+------------------------------------------------------------------+
#property version "1.00"
#property script_show_inputs
input string InpSymbol = "JP225.cash";

string Dt(datetime t){ return TimeToString(t,TIME_MINUTES); }
string Sw(const long m)
  {
   switch((int)m)
     {
      case SYMBOL_SWAP_MODE_DISABLED: return "nessuno";
      case SYMBOL_SWAP_MODE_POINTS: return "punti";
      case SYMBOL_SWAP_MODE_CURRENCY_SYMBOL: return "valuta_simbolo";
      case SYMBOL_SWAP_MODE_CURRENCY_MARGIN: return "valuta_margine";
      case SYMBOL_SWAP_MODE_CURRENCY_DEPOSIT: return "valuta_conto";
      case SYMBOL_SWAP_MODE_INTEREST_CURRENT: return "interesse_%_prezzo_corrente";
      case SYMBOL_SWAP_MODE_INTEREST_OPEN: return "interesse_%_prezzo_apertura";
     }
   return "altro("+IntegerToString((int)m)+")";
  }

void OnStart()
  {
   string s=InpSymbol, out="";
   if(!SymbolSelect(s,true))
     {
      // cerca un simbolo che contenga la radice (JP225 / NIKKEI / 225)
      string key=s; int p=StringFind(key,"."); if(p>0) key=StringSubstr(key,0,p);
      StringToUpper(key); string trovati="";
      for(int i=0;i<SymbolsTotal(false);i++)
        { string n=SymbolName(i,false), u=n; StringToUpper(u); if(StringFind(u,key)>=0) trovati+=n+" "; }
      out="SIMBOLO NON TROVATO: "+s+"\r\nSimboli simili sul server: "+trovati+"\r\n";
     }
   else
     {
      double pt=SymbolInfoDouble(s,SYMBOL_POINT), ask=SymbolInfoDouble(s,SYMBOL_ASK), bid=SymbolInfoDouble(s,SYMBOL_BID);
      out+="ABTG_SpecSimbolo "+TimeToString(TimeLocal(),TIME_DATE|TIME_MINUTES)+"  ora server "+TimeToString(TimeTradeServer(),TIME_DATE|TIME_MINUTES)+"\r\n";
      out+="conto: "+IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN))+"  "+AccountInfoString(ACCOUNT_SERVER)+"  valuta "+AccountInfoString(ACCOUNT_CURRENCY)+"\r\n";
      out+="simbolo: "+s+"  |  "+SymbolInfoString(s,SYMBOL_DESCRIPTION)+"  |  percorso "+SymbolInfoString(s,SYMBOL_PATH)+"\r\n";
      out+="valuta base/profitto/margine: "+SymbolInfoString(s,SYMBOL_CURRENCY_BASE)+" / "+SymbolInfoString(s,SYMBOL_CURRENCY_PROFIT)+" / "+SymbolInfoString(s,SYMBOL_CURRENCY_MARGIN)+"\r\n";
      out+="bid/ask: "+DoubleToString(bid,(int)SymbolInfoInteger(s,SYMBOL_DIGITS))+" / "+DoubleToString(ask,(int)SymbolInfoInteger(s,SYMBOL_DIGITS))+"  spread (punti) "+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_SPREAD))+"\r\n";
      out+="digits "+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_DIGITS))+"  point "+DoubleToString(pt,8)+"  tick_size "+DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_TICK_SIZE),8)+"  tick_value "+DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_TICK_VALUE),6)+"  contratto "+DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_CONTRACT_SIZE),2)+"\r\n";
      out+="volume min/step/max: "+DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_MIN),2)+" / "+DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_STEP),2)+" / "+DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_MAX),2)+"  limite totale "+DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_LIMIT),2)+"\r\n";
      out+="stops_level "+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_TRADE_STOPS_LEVEL))+"  freeze_level "+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_TRADE_FREEZE_LEVEL))+"  trade_mode "+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_TRADE_MODE))+"  execution "+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_TRADE_EXEMODE))+"  filling_mask "+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_FILLING_MODE))+"  expiry_mask "+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_EXPIRATION_MODE))+"\r\n";
      out+="swap: modo "+Sw(SymbolInfoInteger(s,SYMBOL_SWAP_MODE))+"  long "+DoubleToString(SymbolInfoDouble(s,SYMBOL_SWAP_LONG),4)+"  short "+DoubleToString(SymbolInfoDouble(s,SYMBOL_SWAP_SHORT),4)+"  giorno triplo (0=dom) "+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_SWAP_ROLLOVER3DAYS))+"\r\n";
      double pr=0, mg=0;
      if(ask>0 && OrderCalcProfit(ORDER_TYPE_BUY,s,1.0,ask,ask+100*pt,pr))
         out+="VALORE di 1 punto per 1 lotto ("+AccountInfoString(ACCOUNT_CURRENCY)+", da OrderCalcProfit su 100 punti): "+DoubleToString(pr/100.0,5)+"\r\n";
      else out+="OrderCalcProfit non disponibile (mercato chiuso o prezzo 0)\r\n";
      if(ask>0 && OrderCalcMargin(ORDER_TYPE_BUY,s,1.0,ask,mg))
         out+="margine per 1 lotto: "+DoubleToString(mg,2)+" "+AccountInfoString(ACCOUNT_CURRENCY)+"\r\n";
      string gg[]={"dom","lun","mar","mer","gio","ven","sab"};
      out+="SESSIONI DI TRADING (ora server):\r\n";
      for(int d=0;d<7;d++)
        {
         string r=""; datetime f,t;
         for(int k=0;k<10;k++){ if(!SymbolInfoSessionTrade(s,(ENUM_DAY_OF_WEEK)d,k,f,t)) break; r+=" "+Dt(f)+"-"+Dt(t); }
         out+="  "+gg[d]+":"+(r==""?" chiuso":r)+"\r\n";
        }
      out+="SESSIONI DI QUOTAZIONE (venerdi):"; { datetime f,t; for(int k=0;k<10;k++){ if(!SymbolInfoSessionQuote(s,FRIDAY,k,f,t)) break; out+=" "+Dt(f)+"-"+Dt(t); } } out+="\r\n";
     }
   int h=FileOpen("ABTG_SPEC_"+s+".txt",FILE_WRITE|FILE_TXT|FILE_ANSI);
   if(h!=INVALID_HANDLE){ FileWriteString(h,out); FileClose(h); }
   Print(out);
   Alert("ABTG_SpecSimbolo fatto: ABTG_SPEC_"+s+".txt in MQL5\\Files. Rilancia la riga PowerShell.");
  }
