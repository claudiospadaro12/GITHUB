//+------------------------------------------------------------------+
//|  ABTG_SymStops.mq5  v1.10  (24/12/2026: InpSymbol puo essere un ELENCO separato da virgole)                          |
//|  Azzera il LIVELLO MINIMO DEGLI STOP e il livello di blocco di   |
//|  un simbolo PERSONALIZZATO (solo tester). Serve a TSLAS83_T      |
//|  (clone di NASUSD_T) nel 2018: a ~20 USD di prezzo SL/TP dei set |
//|  Tesla stanno a 0,4-0,8 USD, sotto il livello minimo ereditato   |
//|  dal Nasdaq, e il tester rifiuta gli ordini (Invalid stops).     |
//|  TSLA su FTMO ha stops level 0: lo zero e anzi piu fedele.       |
//|  NON apre ordini: nessuna funzione di trading. Modifica SOLO il  |
//|  simbolo indicato e SOLO se e personalizzato.                    |
//|  Esito: Common\Files\ABTG_STOPS_FINE.txt                         |
//+------------------------------------------------------------------+
#property script_show_inputs
#property version "1.10"

input string InpSymbol = "TSLAS83_T";
input int    InpStopsLevel = 0;
input int    InpFreezeLevel = 0;
input bool   InpChiudiTerminale = false;

string g_r[];
void Riga(const string s)
  {
   int n=ArraySize(g_r);
   ArrayResize(g_r,n+1);
   g_r[n]=s;
   Print(s);
  }

string Spec(const string s)
  {
   return "stops_level = "+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_TRADE_STOPS_LEVEL))
         +"  freeze_level = "+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_TRADE_FREEZE_LEVEL))
         +"  digits "+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_DIGITS))
         +"  point "+DoubleToString(SymbolInfoDouble(s,SYMBOL_POINT),6)
         +"  tick size "+DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_TICK_SIZE),6)
         +"  volume min/max "+DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_MIN),2)+"/"+DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_MAX),2);
  }

void Fine(const int problemi)
  {
   int h=FileOpen("ABTG_STOPS_FINE.txt",FILE_WRITE|FILE_TXT|FILE_ANSI|FILE_COMMON);
   if(h!=INVALID_HANDLE)
     {
      for(int i=0;i<ArraySize(g_r);i++) FileWriteString(h,g_r[i]+"\r\n");
      FileWriteString(h,"problemi="+IntegerToString(problemi)+"\r\n");
      FileClose(h);
     }
   if(InpChiudiTerminale) { Sleep(2000); TerminalClose(0); }
  }

void Uno(const string sym, int &problemi)
  {
   bool esiste=false;
   if(!SymbolExist(sym,esiste) || !esiste) { Riga("PROBLEMI;simbolo non trovato: "+sym); problemi++; return; }
   if(!(bool)SymbolInfoInteger(sym,SYMBOL_CUSTOM)) { Riga("PROBLEMI;"+sym+" NON e un simbolo personalizzato: non lo tocco"); problemi++; return; }
   SymbolSelect(sym,true);
   Riga("PRIMA ["+sym+"]: "+Spec(sym));
   if(!CustomSymbolSetInteger(sym,SYMBOL_TRADE_STOPS_LEVEL,InpStopsLevel))
     { Riga("PROBLEMI;CustomSymbolSetInteger(STOPS_LEVEL) "+sym+" err="+IntegerToString(GetLastError())); problemi++; }
   if(!CustomSymbolSetInteger(sym,SYMBOL_TRADE_FREEZE_LEVEL,InpFreezeLevel))
     { Riga("PROBLEMI;CustomSymbolSetInteger(FREEZE_LEVEL) "+sym+" err="+IntegerToString(GetLastError())); problemi++; }
   Sleep(500);
   Riga("DOPO  ["+sym+"]: "+Spec(sym));
   if((int)SymbolInfoInteger(sym,SYMBOL_TRADE_STOPS_LEVEL)!=InpStopsLevel || (int)SymbolInfoInteger(sym,SYMBOL_TRADE_FREEZE_LEVEL)!=InpFreezeLevel)
     { Riga("PROBLEMI;i livelli letti dopo non coincidono con quelli richiesti ("+sym+")"); problemi++; }
   else Riga("OK: "+sym+" stops_level = "+IntegerToString(InpStopsLevel)+" freeze_level = "+IntegerToString(InpFreezeLevel));
  }

void OnStart()
  {
   Riga("ABTG_SymStops v1.10  simboli="+InpSymbol+"  nuovo stops_level="+IntegerToString(InpStopsLevel)
        +"  freeze="+IntegerToString(InpFreezeLevel)+"  conto="+IntegerToString((int)AccountInfoInteger(ACCOUNT_LOGIN)));
   int problemi=0;
   if(InpStopsLevel<0 || InpStopsLevel>100000 || InpFreezeLevel<0 || InpFreezeLevel>100000) { Riga("PROBLEMI;valore fuori range"); Fine(1); return; }
   string v[];
   int n=StringSplit(InpSymbol,',',v);
   if(n<1) { Riga("PROBLEMI;nessun simbolo"); Fine(1); return; }
   for(int i=0;i<n;i++)
     {
      string sym=v[i];
      StringTrimLeft(sym); StringTrimRight(sym);
      if(sym=="") continue;
      Uno(sym,problemi);
     }
   Fine(problemi);
  }
