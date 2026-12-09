//+------------------------------------------------------------------+
//|                                       ABTG_NewsFilterTest.mq5    |
//|  v1.00 (09/12/2026) - SOLA LETTURA, nessuna funzione di trading. |
//|  Collauda ABTG_NewsFilter.mqh: autotest interno, stato del file, |
//|  prossime notizie (ora server, ora FTMO/BCM e ora italiana),     |
//|  se ADESSO si e dentro una finestra. Scrive anche               |
//|  Common\Files\ABTG_NewsFilterTest.txt da allegare.               |
//|  NOTA: lanciarlo con InpNfEnabled = true negli Input.            |
//+------------------------------------------------------------------+
#property script_show_inputs
#include <ABTG/ABTG_NewsFilter.mqh>

datetime LastSunday(const int y,const int mo)
  {
   datetime d5=NfNthSunday(y,mo,5); MqlDateTime t; TimeToStruct(d5,t);
   return (t.mon==mo)?d5:NfNthSunday(y,mo,4);
  }
string It(const datetime utc)   // ora italiana: UTC+1, +2 dall'ultima domenica di marzo all'ultima di ottobre (01:00 UTC)
  {
   MqlDateTime d; TimeToStruct(utc,d);
   datetime a=LastSunday(d.year,3)+3600, z=LastSunday(d.year,10)+3600;
   return utc+((utc>=a && utc<z)?7200:3600);
  }

void OnStart()
  {
   string out="ABTG_NewsFilterTest "+TimeToString(TimeLocal(),TIME_DATE|TIME_SECONDS)+"\r\n";
   out+="Server: "+AccountInfoString(ACCOUNT_SERVER)+" | conto "+IntegerToString((long)AccountInfoInteger(ACCOUNT_LOGIN))+"\r\n";
   out+="Ora server (TimeTradeServer) "+TimeToString(TimeTradeServer(),TIME_DATE|TIME_SECONDS)+" | GMT del PC "+TimeToString(TimeGMT(),TIME_DATE|TIME_SECONDS)+" | offset misurato "+DoubleToString((double)(TimeTradeServer()-TimeGMT())/3600.0,2)+" h | atteso dalla modalita "+IntegerToString(InpNfServerMode)+": "+DoubleToString((double)NfServerOffset(TimeGMT())/3600.0,2)+" h\r\n";
   int e=NfSelfTest();
   out+="AUTOTEST interno: "+(e==0?"OK (0 errori)":"ERRORI "+IntegerToString(e)+" (vedi giornale Esperti, righe [NF TEST])")+"\r\n";
   bool ok=NfInit(_Symbol);
   out+="Stato: "+NfStatus()+"\r\n";
   if(ok && InpNfEnabled)
     {
      string w; bool bl=NfBlockedEx(0,w);
      out+="ADESSO: "+(bl?"DENTRO una finestra -> "+w:"fuori da ogni finestra")+"\r\n";
      out+="Prossime notizie (maggiori contrassegnate *): ora server | UTC | ora italiana\r\n";
      int shown=0; datetime now=TimeCurrent();
      for(int k=NfLower2(now-3600); k<g_nfN && shown<12; k++)
        {
         datetime utc=g_nf[k].t-NfServerOffset(g_nf[k].t-3600);
         out+=(g_nf[k].major?"* ":"  ")+TimeToString(g_nf[k].t,TIME_DATE|TIME_MINUTES)+" | "+TimeToString(utc,TIME_DATE|TIME_MINUTES)+" | "+TimeToString(It(utc),TIME_DATE|TIME_MINUTES)+" | "+g_nf[k].ccy+" "+g_nf[k].title+"  (blocco "+IntegerToString(g_nf[k].before)+"' prima / "+IntegerToString(g_nf[k].after)+"' dopo)\r\n";
         shown++;
        }
      if(shown==0) out+="  nessuna notizia futura nel file\r\n";
     }
   else out+="Filtro spento o calendario non caricato: metti InpNfEnabled=true e controlla il nome del file negli Input.\r\n";
   Print(out);
   int h=FileOpen("ABTG_NewsFilterTest.txt",FILE_WRITE|FILE_TXT|FILE_ANSI|FILE_COMMON);
   if(h!=INVALID_HANDLE){ FileWriteString(h,out); FileClose(h); }
  }
