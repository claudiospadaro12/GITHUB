//+------------------------------------------------------------------+
//| ABTG_ExportDeals v1.00 - SOLA LETTURA. Non apre ne chiude nulla. |
//| Scrive in Common\Files\ABTG_DEALS_<conto>.csv tutte le operazioni|
//| (deal) del conto + le posizioni aperte, per il pannello           |
//| ABTG_Ledger.html. Non cambia impostazioni, non tocca gli EA.     |
//+------------------------------------------------------------------+
#property script_show_inputs
#property version "1.00"
input int InpGiorni = 0;   // giorni di storico (0 = tutto)

string Pulisci(string s)
{
   StringReplace(s,";",",");
   StringReplace(s,"\r"," ");
   StringReplace(s,"\n"," ");
   return s;
}

void OnStart()
{
   long login=AccountInfoInteger(ACCOUNT_LOGIN);
   string nome="ABTG_DEALS_"+IntegerToString(login)+".csv";
   int f=FileOpen(nome,FILE_WRITE|FILE_CSV|FILE_UNICODE|FILE_COMMON,';');
   if(f==INVALID_HANDLE){ Alert("ABTG_ExportDeals: non riesco a scrivere ",nome," err=",GetLastError()); return; }
   FileWrite(f,"A",(string)login,AccountInfoString(ACCOUNT_CURRENCY),DoubleToString(AccountInfoDouble(ACCOUNT_BALANCE),2),
             DoubleToString(AccountInfoDouble(ACCOUNT_EQUITY),2),Pulisci(AccountInfoString(ACCOUNT_SERVER)),(string)(long)TimeCurrent(),
             TimeToString(TimeCurrent(),TIME_DATE|TIME_SECONDS),"v1.00");
   datetime da=0; if(InpGiorni>0) da=TimeCurrent()-(datetime)InpGiorni*86400;
   if(!HistorySelect(da,TimeCurrent()+86400)){ Alert("ABTG_ExportDeals: HistorySelect fallito"); FileClose(f); return; }
   int n=HistoryDealsTotal(), scritti=0;
   for(int i=0;i<n;i++)
   {
      ulong tk=HistoryDealGetTicket(i); if(tk==0) continue;
      datetime t=(datetime)HistoryDealGetInteger(tk,DEAL_TIME);
      FileWrite(f,"D",(string)(long)t,TimeToString(t,TIME_DATE|TIME_SECONDS),(string)tk,
                (string)HistoryDealGetInteger(tk,DEAL_POSITION_ID),
                (string)HistoryDealGetInteger(tk,DEAL_TYPE),
                (string)HistoryDealGetInteger(tk,DEAL_ENTRY),
                (string)HistoryDealGetInteger(tk,DEAL_MAGIC),
                Pulisci(HistoryDealGetString(tk,DEAL_SYMBOL)),
                DoubleToString(HistoryDealGetDouble(tk,DEAL_VOLUME),2),
                DoubleToString(HistoryDealGetDouble(tk,DEAL_PRICE),5),
                DoubleToString(HistoryDealGetDouble(tk,DEAL_COMMISSION),2),
                DoubleToString(HistoryDealGetDouble(tk,DEAL_SWAP),2),
                DoubleToString(HistoryDealGetDouble(tk,DEAL_PROFIT),2),
                Pulisci(HistoryDealGetString(tk,DEAL_COMMENT)));
      scritti++;
   }
   int np=PositionsTotal(), sp=0;
   for(int i=0;i<np;i++)
   {
      ulong tk=PositionGetTicket(i); if(tk==0) continue;
      datetime t=(datetime)PositionGetInteger(POSITION_TIME);
      FileWrite(f,"P",(string)(long)t,Pulisci(PositionGetString(POSITION_SYMBOL)),(string)PositionGetInteger(POSITION_MAGIC),
                (string)PositionGetInteger(POSITION_TYPE),DoubleToString(PositionGetDouble(POSITION_VOLUME),2),
                DoubleToString(PositionGetDouble(POSITION_PROFIT),2),DoubleToString(PositionGetDouble(POSITION_SWAP),2),
                Pulisci(PositionGetString(POSITION_COMMENT)),DoubleToString(PositionGetDouble(POSITION_SL),5),
                DoubleToString(PositionGetDouble(POSITION_TP),5),(string)tk);
      sp++;
   }
   FileClose(f);
   string m="ABTG_ExportDeals: scritte "+IntegerToString(scritti)+" operazioni e "+IntegerToString(sp)+" posizioni aperte in Common\\Files\\"+nome;
   Print(m); Alert(m);
}
