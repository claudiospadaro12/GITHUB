//+------------------------------------------------------------------+
//| ABTG_ExportStorico.mq5 v1.00  -- SOLA LETTURA, nessun ordine      |
//| Esporta TUTTI i deal del conto collegato (storico completo) in    |
//| Common\Files\ABTG_STORICO_<login>.csv (separatore ';'):           |
//| ticket;position_id;time;symbol;type;entry;volume;price;           |
//| commission;swap;profit;fee;magic;reason;comment                   |
//| + ABTG_STORICO_FINE.txt (riepilogo) e ABTG_STORICO_PROGRESSO.txt. |
//+------------------------------------------------------------------+
#property version "1.00"
#property strict
#property script_show_inputs

input long InpLoginAtteso = 50503392;     // 0 = qualunque conto
input bool InpChiudiTerminale = false;

void Riga(string f,string t)
  {
   int h=FileOpen(f,FILE_READ|FILE_WRITE|FILE_TXT|FILE_ANSI|FILE_SHARE_READ|FILE_SHARE_WRITE|FILE_COMMON);
   if(h==INVALID_HANDLE) return;
   FileSeek(h,0,SEEK_END); FileWriteString(h,t+"\r\n"); FileClose(h);
  }
string Pulisci(string s){ StringReplace(s,";","_"); StringReplace(s,"\r"," "); StringReplace(s,"\n"," "); return s; }

void OnStart()
  {
   string fine="ABTG_STORICO_FINE.txt", prog="ABTG_STORICO_PROGRESSO.txt";
   FileDelete(fine,FILE_COMMON); FileDelete(prog,FILE_COMMON);
   Riga(prog,"avvio "+TimeToString(TimeLocal(),TIME_DATE|TIME_SECONDS));
   // attesa connessione e login (fino a 5 minuti)
   for(int i=0;i<300 && !IsStopped();i++)
     {
      if(TerminalInfoInteger(TERMINAL_CONNECTED) && AccountInfoInteger(ACCOUNT_LOGIN)>0) break;
      Sleep(1000);
     }
   long login=AccountInfoInteger(ACCOUNT_LOGIN);
   Riga(prog,"login="+IntegerToString(login)+" server="+AccountInfoString(ACCOUNT_SERVER)+" connesso="+IntegerToString((int)TerminalInfoInteger(TERMINAL_CONNECTED)));
   if(InpLoginAtteso!=0 && login!=InpLoginAtteso)
     {
      Riga(fine,"ABTG_ExportStorico v1.00 ERRORE: login="+IntegerToString(login)+" diverso dall'atteso "+IntegerToString(InpLoginAtteso));
      if(InpChiudiTerminale) TerminalClose(0);
      return;
     }
   Sleep(5000); // lascia scaricare lo storico dal server
   if(!HistorySelect(0,TimeCurrent()+86400))
     { Riga(fine,"ABTG_ExportStorico v1.00 ERRORE: HistorySelect fallita"); if(InpChiudiTerminale) TerminalClose(0); return; }
   int n=HistoryDealsTotal();
   Riga(prog,"deal trovati="+IntegerToString(n));
   string f="ABTG_STORICO_"+IntegerToString(login)+".csv";
   FileDelete(f,FILE_COMMON);
   int h=FileOpen(f,FILE_WRITE|FILE_TXT|FILE_ANSI|FILE_COMMON);
   if(h==INVALID_HANDLE){ Riga(fine,"ERRORE: non riesco a scrivere "+f); if(InpChiudiTerminale) TerminalClose(0); return; }
   FileWriteString(h,"ticket;position_id;time;symbol;type;entry;volume;price;commission;swap;profit;fee;magic;reason;comment\r\n");
   datetime primo=0, ultimo=0; int scritti=0;
   for(int i=0;i<n;i++)
     {
      ulong t=HistoryDealGetTicket(i); if(t==0) continue;
      datetime tm=(datetime)HistoryDealGetInteger(t,DEAL_TIME);
      if(primo==0||tm<primo) primo=tm; if(tm>ultimo) ultimo=tm;
      string r=IntegerToString((long)t)+";"+IntegerToString(HistoryDealGetInteger(t,DEAL_POSITION_ID))+";"
         +TimeToString(tm,TIME_DATE|TIME_SECONDS)+";"+HistoryDealGetString(t,DEAL_SYMBOL)+";"
         +IntegerToString(HistoryDealGetInteger(t,DEAL_TYPE))+";"+IntegerToString(HistoryDealGetInteger(t,DEAL_ENTRY))+";"
         +DoubleToString(HistoryDealGetDouble(t,DEAL_VOLUME),2)+";"+DoubleToString(HistoryDealGetDouble(t,DEAL_PRICE),5)+";"
         +DoubleToString(HistoryDealGetDouble(t,DEAL_COMMISSION),2)+";"+DoubleToString(HistoryDealGetDouble(t,DEAL_SWAP),2)+";"
         +DoubleToString(HistoryDealGetDouble(t,DEAL_PROFIT),2)+";"+DoubleToString(HistoryDealGetDouble(t,DEAL_FEE),2)+";"
         +IntegerToString(HistoryDealGetInteger(t,DEAL_MAGIC))+";"+IntegerToString(HistoryDealGetInteger(t,DEAL_REASON))+";"
         +Pulisci(HistoryDealGetString(t,DEAL_COMMENT))+"\r\n";
      FileWriteString(h,r); scritti++;
     }
   FileClose(h);
   Riga(fine,"ABTG_ExportStorico v1.00 login="+IntegerToString(login)+" deal="+IntegerToString(scritti)+" primo="+TimeToString(primo,TIME_DATE)+" ultimo="+TimeToString(ultimo,TIME_DATE)+" file="+f);
   if(scritti==0) Riga(fine,"ATTENZIONE: nessun deal esportato (storico vuoto o non scaricato)");
   if(InpChiudiTerminale) TerminalClose(0);
  }
