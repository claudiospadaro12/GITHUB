//+------------------------------------------------------------------+
//| ABTG_SlippageExport v1.01  (28/12/2026)                          |
//| SOLA LETTURA. Esporta in MQL5\Files\ABTG_SLIPPAGE_<conto>.csv    |
//| ogni deal degli ultimi N giorni con l'ordine che lo ha generato  |
//| (prezzo richiesto, tipo, SL/TP, orari in millisecondi) e, per gli|
//| ingressi su ordini stop dei simboli scelti, i tick intorno al    |
//| fill: primo tick che ha attraversato il prezzo dell'ordine       |
//| (trigger), bid/ask a quel tick, ritardo trigger->fill in ms e    |
//| bid/ask dell'ultimo tick prima del fill. Serve a misurare lo     |
//| slippage reale e a scomporlo in gap di prezzo e latenza.         |
//| Non apre, modifica o chiude ordini.                              |
//+------------------------------------------------------------------+
#property copyright "ABTG"
#property version   "1.01"
#property strict
#property script_show_inputs

input int    InpGiorni      = 120;        // storico da leggere (giorni)
input string InpTickSimboli = "XAUUSD,USDJPY,US30.cash,US100.cash,TSLA,U30USD,NASUSD";   // simboli per cui leggere i tick intorno al fill ("" = nessuno); i nomi assenti sul conto sono ignorati
input int    InpMaxTick     = 600;        // massimo di ingressi con lettura tick
input int    InpPrimaMs     = 5000;       // finestra tick prima del fill (ms)
input int    InpDopoMs      = 500;        // finestra tick dopo il fill (ms)

string Pulisci(string s)
  {
   StringReplace(s, ";", ",");
   StringReplace(s, "\r", " ");
   StringReplace(s, "\n", " ");
   return s;
  }

string TS(const ulong msc)
  {
   if(msc == 0) return "";
   datetime t = (datetime)(msc / 1000);
   return TimeToString(t, TIME_DATE | TIME_SECONDS) + StringFormat(".%03d", (int)(msc % 1000));
  }

bool NellaLista(const string s, const string lista)
  {
   if(lista == "") return false;
   string parti[];
   int n = StringSplit(lista, ',', parti);
   for(int i = 0; i < n; i++)
     {
      string p = parti[i];
      StringTrimLeft(p); StringTrimRight(p);
      if(p == s) return true;
     }
   return false;
  }

void OnStart()
  {
   datetime ora = TimeTradeServer();
   if(!HistorySelect(ora - (datetime)InpGiorni * 86400, ora + 86400))
     { Alert("ABTG_SlippageExport: HistorySelect fallita ", GetLastError()); return; }
   string fn = "ABTG_SLIPPAGE_" + IntegerToString((long)AccountInfoInteger(ACCOUNT_LOGIN)) + ".csv";
   int h = FileOpen(fn, FILE_WRITE | FILE_TXT | FILE_ANSI);
   if(h == INVALID_HANDLE) { Alert("ABTG_SlippageExport: FileOpen fallito ", GetLastError()); return; }
   FileWriteString(h, "deal;ordine;pos;tempo_server;msc;simbolo;magic;commento_deal;tipo_deal;entry;reason;volume;prezzo_deal;commissione;swap;profitto;"
                      "ord_tipo;ord_prezzo;ord_stoplimit;ord_prezzo_corrente;ord_sl;ord_tp;ord_setup_msc;ord_done_msc;ord_reason;digits;"
                      "tick_n;trig_msc;trig_bid;trig_ask;ritardo_ms;pre_bid;pre_ask;pre_msc\r\n");
   int nt = HistoryDealsTotal(), righe = 0, conTick = 0, tentati = 0;
   long totTickLetti = 0;
   for(int i = 0; i < nt; i++)
     {
      ulong tk = HistoryDealGetTicket(i);
      if(tk == 0) continue;
      long tipoD = HistoryDealGetInteger(tk, DEAL_TYPE);
      if(tipoD != DEAL_TYPE_BUY && tipoD != DEAL_TYPE_SELL) continue;
      string sym = HistoryDealGetString(tk, DEAL_SYMBOL);
      ulong  ordT = (ulong)HistoryDealGetInteger(tk, DEAL_ORDER);
      long   en = HistoryDealGetInteger(tk, DEAL_ENTRY);
      ulong  dmsc = (ulong)HistoryDealGetInteger(tk, DEAL_TIME_MSC);
      double px = HistoryDealGetDouble(tk, DEAL_PRICE);
      int dg = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
      if(dg <= 0) dg = 5;
      long otipo = -1, oreason = -1; double opx = 0, ostl = 0, ocur = 0, osl = 0, otp = 0; ulong osetup = 0, odone = 0;
      if(ordT != 0 && (HistoryOrderGetString(ordT, ORDER_SYMBOL) != "" || HistoryOrderSelect(ordT)))
        {
         otipo = HistoryOrderGetInteger(ordT, ORDER_TYPE);
         oreason = HistoryOrderGetInteger(ordT, ORDER_REASON);
         opx = HistoryOrderGetDouble(ordT, ORDER_PRICE_OPEN);
         ostl = HistoryOrderGetDouble(ordT, ORDER_PRICE_STOPLIMIT);
         ocur = HistoryOrderGetDouble(ordT, ORDER_PRICE_CURRENT);
         osl = HistoryOrderGetDouble(ordT, ORDER_SL);
         otp = HistoryOrderGetDouble(ordT, ORDER_TP);
         osetup = (ulong)HistoryOrderGetInteger(ordT, ORDER_TIME_SETUP_MSC);
         odone = (ulong)HistoryOrderGetInteger(ordT, ORDER_TIME_DONE_MSC);
        }
      // ---- tick intorno al fill (solo ingressi su ordine stop dei simboli scelti)
      int tn = 0; ulong trigMsc = 0; double trigBid = 0, trigAsk = 0, preBid = 0, preAsk = 0; ulong preMsc = 0; long ritardo = -1;
      bool stopIn = (en == DEAL_ENTRY_IN && (otipo == ORDER_TYPE_BUY_STOP || otipo == ORDER_TYPE_SELL_STOP || otipo == ORDER_TYPE_BUY_STOP_LIMIT || otipo == ORDER_TYPE_SELL_STOP_LIMIT));
      if(stopIn && tentati < InpMaxTick && NellaLista(sym, InpTickSimboli) && opx > 0)
        {
         tentati++;
         MqlTick tick[];
         int got = CopyTicksRange(sym, tick, COPY_TICKS_ALL, dmsc - (ulong)InpPrimaMs, dmsc + (ulong)InpDopoMs);
         if(got > 0)
           {
            tn = got; conTick++; totTickLetti += got;
            bool compra = (tipoD == DEAL_TYPE_BUY);
            for(int k = 0; k < got; k++)
              {
               if(tick[k].time_msc <= dmsc) { preBid = tick[k].bid; preAsk = tick[k].ask; preMsc = (ulong)tick[k].time_msc; }
               if(trigMsc == 0)
                 {
                  if(compra  && tick[k].ask > 0 && tick[k].ask >= opx) { trigMsc = (ulong)tick[k].time_msc; trigBid = tick[k].bid; trigAsk = tick[k].ask; }
                  if(!compra && tick[k].bid > 0 && tick[k].bid <= opx) { trigMsc = (ulong)tick[k].time_msc; trigBid = tick[k].bid; trigAsk = tick[k].ask; }
                 }
              }
            if(trigMsc > 0) ritardo = (long)dmsc - (long)trigMsc;
           }
        }
      string riga = StringFormat("%I64u;%I64u;%I64d;%s;%I64u;%s;%I64d;%s;%d;%d;%d;%.2f;%s;%.4f;%.4f;%.4f;%d;%s;%s;%s;%s;%s;%I64u;%I64u;%d;%d;%d;%I64u;%s;%s;%I64d;%s;%s;%I64u\r\n",
                  tk, ordT, HistoryDealGetInteger(tk, DEAL_POSITION_ID), TimeToString((datetime)(dmsc / 1000), TIME_DATE | TIME_SECONDS), dmsc,
                  sym, HistoryDealGetInteger(tk, DEAL_MAGIC), Pulisci(HistoryDealGetString(tk, DEAL_COMMENT)),
                  (int)tipoD, (int)en, (int)HistoryDealGetInteger(tk, DEAL_REASON), HistoryDealGetDouble(tk, DEAL_VOLUME),
                  DoubleToString(px, dg), HistoryDealGetDouble(tk, DEAL_COMMISSION), HistoryDealGetDouble(tk, DEAL_SWAP), HistoryDealGetDouble(tk, DEAL_PROFIT),
                  (int)otipo, DoubleToString(opx, dg), DoubleToString(ostl, dg), DoubleToString(ocur, dg), DoubleToString(osl, dg), DoubleToString(otp, dg),
                  osetup, odone, (int)oreason, dg,
                  tn, trigMsc, DoubleToString(trigBid, dg), DoubleToString(trigAsk, dg), ritardo, DoubleToString(preBid, dg), DoubleToString(preAsk, dg), preMsc);
      FileWriteString(h, riga);
      righe++;
     }
   FileClose(h);
   Print("ABTG_SlippageExport: ", righe, " deal scritti in MQL5\\Files\\", fn, "; ingressi stop con tick ", conTick, " su ", tentati, " tentati, tick letti ", totTickLetti);
   Alert("ABTG_SlippageExport fatto: ", righe, " deal, ", conTick, " ingressi stop con tick. Rilancia la riga PowerShell.");
  }
