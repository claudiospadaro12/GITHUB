//+------------------------------------------------------------------+
//|  ABTG_SymVolMax.mq5  v1.00  (15/12/2026)                         |
//|  Alza il VOLUME MASSIMO di un simbolo PERSONALIZZATO (solo tester)|
//|  Serve a TSLAD_T (clone di NASUSD_T, max 100) per provare i      |
//|  profili MEDIO/ALTO dei set Tesla (107-257 azioni).              |
//|  NON apre ordini: nessuna funzione di trading. Modifica SOLO il  |
//|  simbolo indicato e SOLO se e personalizzato (CustomSymbol...).  |
//|  Esito: Common\Files\ABTG_VOLMAX_FINE.txt                        |
//+------------------------------------------------------------------+
#property script_show_inputs
#property version "1.00"

input string InpSymbol = "TSLAD_T";
input double InpVolMax = 10000.0;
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
   return "min/step/max/limite = "+DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_MIN),2)+" / "
         +DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_STEP),2)+" / "
         +DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_MAX),2)+" / "
         +DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_LIMIT),2)
         +"  contratto "+DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_CONTRACT_SIZE),2)
         +"  digits "+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_DIGITS))
         +"  tick size "+DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_TICK_SIZE),4);
  }

void Fine(const int problemi)
  {
   int h=FileOpen("ABTG_VOLMAX_FINE.txt",FILE_WRITE|FILE_TXT|FILE_ANSI|FILE_COMMON);
   if(h!=INVALID_HANDLE)
     {
      for(int i=0;i<ArraySize(g_r);i++) FileWriteString(h,g_r[i]+"\r\n");
      FileWriteString(h,"problemi="+IntegerToString(problemi)+"\r\n");
      FileClose(h);
     }
   if(InpChiudiTerminale) { Sleep(2000); TerminalClose(0); }
  }

void OnStart()
  {
   Riga("ABTG_SymVolMax v1.00  simbolo="+InpSymbol+"  nuovo massimo="+DoubleToString(InpVolMax,2)
        +"  conto="+IntegerToString((int)AccountInfoInteger(ACCOUNT_LOGIN)));
   int problemi=0;
   bool esiste=false;
   if(!SymbolExist(InpSymbol,esiste) && !esiste) { Riga("PROBLEMI;simbolo non trovato: "+InpSymbol); Fine(1); return; }
   if(!esiste) { Riga("PROBLEMI;simbolo inesistente: "+InpSymbol); Fine(1); return; }
   // solo simboli personalizzati: un simbolo del broker non si tocca
   if(!(bool)SymbolInfoInteger(InpSymbol,SYMBOL_CUSTOM)) { Riga("PROBLEMI;"+InpSymbol+" NON e un simbolo personalizzato: non lo tocco"); Fine(1); return; }
   SymbolSelect(InpSymbol,true);
   Riga("PRIMA : "+Spec(InpSymbol));
   if(InpVolMax<=0.0 || InpVolMax>1000000.0) { Riga("PROBLEMI;valore fuori range"); Fine(1); return; }
   if(!CustomSymbolSetDouble(InpSymbol,SYMBOL_VOLUME_MAX,InpVolMax))
     { Riga("PROBLEMI;CustomSymbolSetDouble(VOLUME_MAX) err="+IntegerToString(GetLastError())); problemi++; }
   // limite totale (volume cumulato): 0 = nessun limite
   if(SymbolInfoDouble(InpSymbol,SYMBOL_VOLUME_LIMIT)!=0.0)
      if(!CustomSymbolSetDouble(InpSymbol,SYMBOL_VOLUME_LIMIT,0.0))
        { Riga("PROBLEMI;CustomSymbolSetDouble(VOLUME_LIMIT) err="+IntegerToString(GetLastError())); problemi++; }
   Sleep(500);
   Riga("DOPO  : "+Spec(InpSymbol));
   if(MathAbs(SymbolInfoDouble(InpSymbol,SYMBOL_VOLUME_MAX)-InpVolMax)>0.0001)
     { Riga("PROBLEMI;il massimo letto dopo non coincide con quello richiesto"); problemi++; }
   else Riga("OK: volume massimo = "+DoubleToString(InpVolMax,2));
   Fine(problemi);
  }
