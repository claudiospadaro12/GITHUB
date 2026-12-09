//+------------------------------------------------------------------+
//| ABTG_DumpCharts.mq5 v1.00                                        |
//| SOLA LETTURA: per ogni grafico aperto salva un modello (.tpl)    |
//| in MQL5\Profiles\Templates (contiene l'EA attaccato con i suoi    |
//| input) e scrive l'indice MQL5\Files\ABTG_DUMP_INDEX.csv           |
//| (n;chart_id;simbolo;timeframe;file;esito). Non apre, non chiude   |
//| e non modifica ordini, EA o grafici. Si lancia trascinandolo su   |
//| un grafico qualsiasi (esce da solo).                              |
//+------------------------------------------------------------------+
#property copyright "ABTG"
#property version   "1.00"
#property strict

void OnStart()
{
   int h=FileOpen("ABTG_DUMP_INDEX.csv",FILE_WRITE|FILE_TXT|FILE_ANSI);
   if(h==INVALID_HANDLE){ Print("ABTG_DumpCharts: non riesco a scrivere l'indice, errore ",GetLastError()); return; }
   FileWriteString(h,"n;chart_id;simbolo;timeframe;file;esito;ora_server\r\n");
   long id=ChartFirst(); int n=0;
   while(id>=0 && n<60)
   {
      string nm=StringFormat("ABTG_DUMP_%02d.tpl",n);
      ResetLastError();
      bool ok=ChartSaveTemplate(id,nm);
      int err=ok?0:GetLastError();
      FileWriteString(h,StringFormat("%d;%I64d;%s;%s;%s;%s;%s\r\n",n,id,ChartSymbol(id),EnumToString(ChartPeriod(id)),nm,ok?"OK":("ERR"+IntegerToString(err)),TimeToString(TimeCurrent(),TIME_DATE|TIME_SECONDS)));
      Sleep(300);
      n++; id=ChartNext(id);
   }
   FileClose(h);
   PrintFormat("ABTG_DumpCharts: salvati %d grafici in Profiles\\Templates (ABTG_DUMP_nn.tpl) e indice in MQL5\\Files\\ABTG_DUMP_INDEX.csv",n);
}
