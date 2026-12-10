//+------------------------------------------------------------------+
//| ABTG_ControlloVenerdi.mq5  v1.00  (10/12/2026)                   |
//| SOLA LETTURA. Non apre, non modifica e non chiude ordini.        |
//| Fa due cose:                                                     |
//|  1) salva un modello (.tpl) di ogni grafico aperto, cosi la riga |
//|     PowerShell legge gli input VERI degli EA attaccati;          |
//|  2) legge lo storico del conto e dice, per ogni EA (magic):      |
//|     - a che ora ha chiuso l'ultima posizione ogni venerdi;       |
//|     - se qualche posizione ha attraversato un weekend;           |
//|     - cosa e aperto adesso (posizioni e ordini pendenti).        |
//| Scrive MQL5\Files\ABTG_VEN_INDEX.csv e ABTG_VEN_REPORT.txt       |
//+------------------------------------------------------------------+
#property copyright "Claudio - ABTG"
#property version   "1.00"
#property script_show_inputs
input int InpGiorni = 120;   // quanti giorni di storico leggere

string Dt(const datetime t){ return TimeToString(t,TIME_DATE|TIME_MINUTES|TIME_SECONDS); }

void OnStart()
  {
   string rep="";
   // ---------- 1) modelli dei grafici
   int fh=FileOpen("ABTG_VEN_INDEX.csv",FILE_WRITE|FILE_TXT|FILE_ANSI);
   if(fh!=INVALID_HANDLE) FileWriteString(fh,"n;id;simbolo;tf;modello;esito\r\n");
   long id=ChartFirst(); int n=0;
   while(id>=0)
     {
      n++;
      string tpl="ABTG_VEN_"+IntegerToString(n)+".tpl";
      bool ok=ChartSaveTemplate(id,tpl);
      if(fh!=INVALID_HANDLE)
         FileWriteString(fh,IntegerToString(n)+";"+IntegerToString(id)+";"+ChartSymbol(id)+";"+EnumToString(ChartPeriod(id))+";"+tpl+";"+(ok?"OK":"ERR "+IntegerToString(GetLastError()))+"\r\n");
      id=ChartNext(id);
     }
   if(fh!=INVALID_HANDLE) FileClose(fh);

   // ---------- 2) storico
   datetime now=TimeCurrent();
   rep+="CONTROLLO VENERDI  "+Dt(now)+"  conto "+IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN))+"  (ora SERVER)\r\n";
   if(!HistorySelect(now-(datetime)InpGiorni*86400,now+60)){ rep+="HistorySelect fallita\r\n"; }
   int nd=HistoryDealsTotal();
   // ingressi
   ulong    inPos[]; datetime inT[]; long inMg[]; string inCm[]; string inSy[]; double inVol[];
   int ni=0;
   for(int i=0;i<nd;i++)
     {
      ulong tk=HistoryDealGetTicket(i); if(tk==0) continue;
      long typ=HistoryDealGetInteger(tk,DEAL_TYPE);
      if(typ!=DEAL_TYPE_BUY && typ!=DEAL_TYPE_SELL) continue;
      if(HistoryDealGetInteger(tk,DEAL_ENTRY)!=DEAL_ENTRY_IN) continue;
      ArrayResize(inPos,ni+1); ArrayResize(inT,ni+1); ArrayResize(inMg,ni+1); ArrayResize(inCm,ni+1); ArrayResize(inSy,ni+1); ArrayResize(inVol,ni+1);
      inPos[ni]=(ulong)HistoryDealGetInteger(tk,DEAL_POSITION_ID);
      inT[ni]=(datetime)HistoryDealGetInteger(tk,DEAL_TIME);
      inMg[ni]=HistoryDealGetInteger(tk,DEAL_MAGIC);
      inCm[ni]=HistoryDealGetString(tk,DEAL_COMMENT);
      inSy[ni]=HistoryDealGetString(tk,DEAL_SYMBOL);
      inVol[ni]=HistoryDealGetDouble(tk,DEAL_VOLUME);
      ni++;
     }
   // uscite: per ogni uscita trovo l'ingresso
   long   magics[]; int nm=0;
   int    crossN[]; string crossTxt[];
   datetime lastFri[]; string lastFriKey[]; int nf=0;   // per (venerdi,magic) ultima chiusura
   int totOut=0, totCross=0;
   for(int i=0;i<nd;i++)
     {
      ulong tk=HistoryDealGetTicket(i); if(tk==0) continue;
      long typ=HistoryDealGetInteger(tk,DEAL_TYPE);
      if(typ!=DEAL_TYPE_BUY && typ!=DEAL_TYPE_SELL) continue;
      long en=HistoryDealGetInteger(tk,DEAL_ENTRY);
      if(en!=DEAL_ENTRY_OUT && en!=DEAL_ENTRY_OUT_BY) continue;
      ulong pid=(ulong)HistoryDealGetInteger(tk,DEAL_POSITION_ID);
      datetime tout=(datetime)HistoryDealGetInteger(tk,DEAL_TIME);
      int k=-1; for(int j=0;j<ni;j++) if(inPos[j]==pid){ k=j; break; }
      if(k<0) continue;
      totOut++;
      long mg=inMg[k];
      int im=-1; for(int j=0;j<nm;j++) if(magics[j]==mg){ im=j; break; }
      if(im<0){ ArrayResize(magics,nm+1); ArrayResize(crossN,nm+1); ArrayResize(crossTxt,nm+1); magics[nm]=mg; crossN[nm]=0; crossTxt[nm]=""; im=nm; nm++; }
      // attraversa un sabato?  (esiste un sabato 00:00 fra ingresso e uscita)
      MqlDateTime d; TimeToStruct(inT[k],d);
      int giorniAlSab=(6-d.day_of_week+7)%7;      // 0 se l'ingresso e di sabato
      MqlDateTime z=d; z.hour=0; z.min=0; z.sec=0;
      datetime sab0=StructToTime(z)+(datetime)giorniAlSab*86400;
      if(tout>sab0)
        {
         crossN[im]++; totCross++;
         crossTxt[im]+="    "+inSy[k]+" "+DoubleToString(inVol[k],2)+" aperta "+Dt(inT[k])+"  chiusa "+Dt(tout)+"  ["+inCm[k]+"]\r\n";
        }
      // ultima chiusura del venerdi
      MqlDateTime o; TimeToStruct(tout,o);
      if(o.day_of_week==5)
        {
         MqlDateTime y=o; y.hour=0; y.min=0; y.sec=0;
         datetime day0=StructToTime(y);
         string key=TimeToString(day0,TIME_DATE)+"|"+IntegerToString(mg);
         int f=-1; for(int j=0;j<nf;j++) if(lastFriKey[j]==key){ f=j; break; }
         if(f<0){ ArrayResize(lastFri,nf+1); ArrayResize(lastFriKey,nf+1); lastFriKey[nf]=key; lastFri[nf]=tout; nf++; }
         else if(tout>lastFri[f]) lastFri[f]=tout;
        }
     }
   rep+="\r\nOPERAZIONI CHIUSE LETTE: "+IntegerToString(totOut)+"  |  che hanno attraversato un weekend: "+IntegerToString(totCross)+"\r\n";
   for(int j=0;j<nm;j++)
     {
      rep+="\r\n=== magic "+IntegerToString(magics[j])+"   weekend attraversati: "+IntegerToString(crossN[j])+" ===\r\n";
      if(crossN[j]>0) rep+=crossTxt[j];
      rep+="  ultima chiusura di ogni venerdi: ";
      string s="";
      for(int f=0;f<nf;f++)
        {
         int p=StringFind(lastFriKey[f],"|"); if(StringToInteger(StringSubstr(lastFriKey[f],p+1))!=magics[j]) continue;
         s+=StringSubstr(lastFriKey[f],5,5)+" "+TimeToString(lastFri[f],TIME_MINUTES)+"   ";
        }
      rep+=(s==""?"nessuna chiusura di venerdi nel periodo":s)+"\r\n";
     }
   // ---------- adesso
   rep+="\r\n=== APERTO ADESSO ===\r\n";
   int np=PositionsTotal();
   if(np==0) rep+="  nessuna posizione aperta\r\n";
   for(int i=0;i<np;i++)
     {
      ulong tk=PositionGetTicket(i); if(tk==0) continue;
      rep+="  POSIZIONE #"+IntegerToString(tk)+" "+PositionGetString(POSITION_SYMBOL)+" "+DoubleToString(PositionGetDouble(POSITION_VOLUME),2)
          +" magic "+IntegerToString(PositionGetInteger(POSITION_MAGIC))+" aperta "+Dt((datetime)PositionGetInteger(POSITION_TIME))
          +" P/L "+DoubleToString(PositionGetDouble(POSITION_PROFIT),2)+" ["+PositionGetString(POSITION_COMMENT)+"]\r\n";
     }
   int no=OrdersTotal();
   if(no==0) rep+="  nessun ordine pendente\r\n";
   for(int i=0;i<no;i++)
     {
      ulong tk=OrderGetTicket(i); if(tk==0) continue;
      rep+="  PENDENTE #"+IntegerToString(tk)+" "+OrderGetString(ORDER_SYMBOL)+" "+EnumToString((ENUM_ORDER_TYPE)OrderGetInteger(ORDER_TYPE))
          +" "+DoubleToString(OrderGetDouble(ORDER_VOLUME_CURRENT),2)+" magic "+IntegerToString(OrderGetInteger(ORDER_MAGIC))
          +" scade "+(OrderGetInteger(ORDER_TIME_EXPIRATION)>0?Dt((datetime)OrderGetInteger(ORDER_TIME_EXPIRATION)):"mai")+" ["+OrderGetString(ORDER_COMMENT)+"]\r\n";
     }
   int fr=FileOpen("ABTG_VEN_REPORT.txt",FILE_WRITE|FILE_TXT|FILE_ANSI);
   if(fr!=INVALID_HANDLE){ FileWriteString(fr,rep); FileClose(fr); }
   Print(rep);
   Alert("ABTG_ControlloVenerdi: fatto. Rilancia la riga PowerShell CONTROLLA_VENERDI per il referto.");
  }
