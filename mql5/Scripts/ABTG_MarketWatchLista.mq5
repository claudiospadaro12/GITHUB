//+------------------------------------------------------------------+
//| ABTG_MarketWatchLista v1.00 - SOLA LETTURA, non apre ordini.     |
//| Elenca i simboli del Market Watch (o tutti) con le specifiche e  |
//| la prima barra H1 disponibile. Scrive MQL5\Files\ABTG_MARKETWATCH.csv |
//+------------------------------------------------------------------+
#property copyright "Progetto EA Aperture Mercati"
#property version   "1.00"
#property script_show_inputs
input bool InpSoloMarketWatch = true; // true = solo i simboli selezionati nel Market Watch

void OnStart()
  {
   int tot=SymbolsTotal(InpSoloMarketWatch);
   int h=FileOpen("ABTG_MARKETWATCH.csv",FILE_WRITE|FILE_CSV|FILE_ANSI,';');
   if(h==INVALID_HANDLE){ Print("ABTG_MarketWatchLista: impossibile creare il file."); return; }
   FileWrite(h,"simbolo","path","descrizione","cifre","contratto","tick_size","spread_pt","vol_min","stops_level","trade_mode","swap_long","swap_short","swap_mode","h1_prima_barra","h1_barre");
   for(int i=0;i<tot;i++)
     {
      string s=SymbolName(i,InpSoloMarketWatch);
      long first=0; datetime tf=0;
      if(SeriesInfoInteger(s,PERIOD_H1,SERIES_SERVER_FIRSTDATE,first)) tf=(datetime)first;
      int bars=Bars(s,PERIOD_H1);
      FileWrite(h,s,SymbolInfoString(s,SYMBOL_PATH),SymbolInfoString(s,SYMBOL_DESCRIPTION),
                (int)SymbolInfoInteger(s,SYMBOL_DIGITS),
                DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_CONTRACT_SIZE),2),
                DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_TICK_SIZE),8),
                (int)SymbolInfoInteger(s,SYMBOL_SPREAD),
                DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_MIN),2),
                (int)SymbolInfoInteger(s,SYMBOL_TRADE_STOPS_LEVEL),
                (int)SymbolInfoInteger(s,SYMBOL_TRADE_MODE),
                DoubleToString(SymbolInfoDouble(s,SYMBOL_SWAP_LONG),2),
                DoubleToString(SymbolInfoDouble(s,SYMBOL_SWAP_SHORT),2),
                (int)SymbolInfoInteger(s,SYMBOL_SWAP_MODE),
                (tf>0 ? TimeToString(tf,TIME_DATE) : "n/d"),bars);
     }
   FileClose(h);
   Print("ABTG_MarketWatchLista: ",tot," simboli scritti in MQL5\\Files\\ABTG_MARKETWATCH.csv");
   Alert("ABTG_MarketWatchLista: fatto (",tot," simboli). Rilancia la riga PowerShell.");
  }
