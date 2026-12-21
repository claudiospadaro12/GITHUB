//+------------------------------------------------------------------+
//| ABTG_RendimentiAnnui v1.00 - SOLA LETTURA, non apre ordini.      |
//| Per ogni simbolo dell'elenco scrive, per ogni anno solare, la    |
//| prima apertura D1 e l'ultima chiusura D1 e il rendimento %.      |
//| Serve a classificare i regimi (rialzo/ribasso/laterale) per      |
//| l'allineamento dei test. File: MQL5\Files\ABTG_RENDIMENTI.csv    |
//+------------------------------------------------------------------+
#property copyright "Progetto EA Aperture Mercati"
#property version   "1.00"
#property script_show_inputs
input string InpSimboli = "XAUUSD,USDJPY,EURUSD,GBPUSD,NASUSD_F_T,NASUSD_T,SPXUSD_F_T,US30F_T,U30USD_T,TSLAD_T,225JPY,225JPY_EXT,NASUSD_EXT_T,D30EUR_T"; // separati da virgola
input int    InpAnnoDa  = 2004;  // primo anno

void OnStart()
  {
   string lista[]; int n=StringSplit(InpSimboli,',',lista);
   int h=FileOpen("ABTG_RENDIMENTI.csv",FILE_WRITE|FILE_CSV|FILE_ANSI,';');
   if(h==INVALID_HANDLE){ Print("ABTG_RendimentiAnnui: impossibile creare il file."); return; }
   FileWrite(h,"simbolo","anno","barre_D1","prima_data","ultima_data","open_primo","close_ultimo","rend_pct","completo");
   int ok=0;
   for(int i=0;i<n;i++)
     {
      string s=lista[i]; StringTrimLeft(s); StringTrimRight(s);
      if(s=="") continue;
      if(!SymbolSelect(s,true)){ FileWrite(h,s,"","0","","","","","","simbolo assente"); Print("assente: ",s); continue; }
      MqlRates r[]; ArraySetAsSeries(r,false);
      int got=-1;
      for(int t=0;t<8;t++)
        {
         got=CopyRates(s,PERIOD_D1,(datetime)StringToTime(IntegerToString(InpAnnoDa)+".01.01"),TimeCurrent(),r);
         if(got>0) break;
         Sleep(500);
        }
      if(got<=0){ FileWrite(h,s,"","0","","","","","","nessun dato D1"); Print("nessun dato: ",s); continue; }
      ok++;
      int idx=0;
      while(idx<got)
        {
         MqlDateTime d0; TimeToStruct(r[idx].time,d0); int y=d0.year;
         int j=idx; while(j+1<got){ MqlDateTime dn; TimeToStruct(r[j+1].time,dn); if(dn.year!=y) break; j++; }
         double op=r[idx].open, cl=r[j].close;
         MqlDateTime da,db; TimeToStruct(r[idx].time,da); TimeToStruct(r[j].time,db);
         // completo = prima barra entro il 10 gennaio e ultima dal 20 dicembre
         bool compl=(da.mon==1 && da.day<=10) && (db.mon==12 && db.day>=20);
         FileWrite(h,s,y,(j-idx+1),TimeToString(r[idx].time,TIME_DATE),TimeToString(r[j].time,TIME_DATE),
                   DoubleToString(op,5),DoubleToString(cl,5),DoubleToString((cl/op-1.0)*100.0,2),(compl?"si":"parziale"));
         idx=j+1;
        }
     }
   FileClose(h);
   Print("ABTG_RendimentiAnnui: ",ok," simboli con dati su ",n," richiesti. File MQL5\\Files\\ABTG_RENDIMENTI.csv");
   Alert("ABTG_RendimentiAnnui: fatto (",ok," simboli con dati). Rilancia la riga PowerShell.");
  }
