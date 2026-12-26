//+------------------------------------------------------------------+
//| ABTG_StopCheck v1.00  (26/12/2026)                               |
//| SOLA LETTURA: elenca TUTTE le posizioni aperte e gli ordini      |
//| pendenti del conto (qualsiasi simbolo, qualsiasi magic) con      |
//| prezzo, SL e TP presenti sul SERVER, la distanza dello SL dal    |
//| prezzo (punti e %) e il commento. Serve a capire se gli stop dei |
//| set UBS sono veri sul broker (SL > 0) o virtuali (SL = 0, oppure |
//| solo l'hard SL lontano). Non apre, modifica o chiude nulla.      |
//| Scrive MQL5\Files\ABTG_STOPCHECK.txt (righe separate da ';').    |
//+------------------------------------------------------------------+
#property copyright "ABTG"
#property version   "1.00"
#property strict

string Pulisci(string s)
  {
   StringReplace(s, ";", ",");
   StringReplace(s, "\r", " ");
   StringReplace(s, "\n", " ");
   return s;
  }

void OnStart()
  {
   int h = FileOpen("ABTG_STOPCHECK.txt", FILE_WRITE | FILE_TXT | FILE_ANSI);
   if(h == INVALID_HANDLE)
     {
      Print("ABTG_StopCheck: non riesco a scrivere il file, errore ", GetLastError());
      return;
     }
   FileWriteString(h, StringFormat("ABTG_StopCheck v1.00;conto;%I64d;server;%s;ora_server;%s\r\n",
                                   AccountInfoInteger(ACCOUNT_LOGIN), Pulisci(AccountInfoString(ACCOUNT_SERVER)),
                                   TimeToString(TimeTradeServer(), TIME_DATE | TIME_MINUTES | TIME_SECONDS)));
   FileWriteString(h, "tipo;ticket;simbolo;magic;lato;volume;prezzo;sl;tp;sl_dist_punti;sl_dist_pct;commento\r\n");
   int np = 0, no = 0;
   for(int i = 0; i < PositionsTotal(); i++)
     {
      ulong tk = PositionGetTicket(i);
      if(tk == 0) continue;
      string s = PositionGetString(POSITION_SYMBOL);
      int dg = (int)SymbolInfoInteger(s, SYMBOL_DIGITS);
      double pt = SymbolInfoDouble(s, SYMBOL_POINT);
      double px = PositionGetDouble(POSITION_PRICE_OPEN), sl = PositionGetDouble(POSITION_SL), tp = PositionGetDouble(POSITION_TP);
      double dist = (sl > 0 && pt > 0 ? MathAbs(px - sl) / pt : 0.0);
      double pct = (sl > 0 && px > 0 ? MathAbs(px - sl) / px * 100.0 : 0.0);
      FileWriteString(h, StringFormat("POS;%I64u;%s;%I64d;%s;%.2f;%s;%s;%s;%.0f;%.3f;%s\r\n", tk, s, PositionGetInteger(POSITION_MAGIC),
                                      (PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? "buy" : "sell"), PositionGetDouble(POSITION_VOLUME),
                                      DoubleToString(px, dg), DoubleToString(sl, dg), DoubleToString(tp, dg), dist, pct, Pulisci(PositionGetString(POSITION_COMMENT))));
      np++;
     }
   for(int i = 0; i < OrdersTotal(); i++)
     {
      ulong tk = OrderGetTicket(i);
      if(tk == 0) continue;
      string s = OrderGetString(ORDER_SYMBOL);
      int dg = (int)SymbolInfoInteger(s, SYMBOL_DIGITS);
      double pt = SymbolInfoDouble(s, SYMBOL_POINT);
      double px = OrderGetDouble(ORDER_PRICE_OPEN), sl = OrderGetDouble(ORDER_SL), tp = OrderGetDouble(ORDER_TP);
      double dist = (sl > 0 && pt > 0 ? MathAbs(px - sl) / pt : 0.0);
      double pct = (sl > 0 && px > 0 ? MathAbs(px - sl) / px * 100.0 : 0.0);
      FileWriteString(h, StringFormat("ORD;%I64u;%s;%I64d;%s;%.2f;%s;%s;%s;%.0f;%.3f;%s\r\n", tk, s, OrderGetInteger(ORDER_MAGIC),
                                      EnumToString((ENUM_ORDER_TYPE)OrderGetInteger(ORDER_TYPE)), OrderGetDouble(ORDER_VOLUME_CURRENT),
                                      DoubleToString(px, dg), DoubleToString(sl, dg), DoubleToString(tp, dg), dist, pct, Pulisci(OrderGetString(ORDER_COMMENT))));
      no++;
     }
   FileWriteString(h, StringFormat("RIEPILOGO;posizioni;%d;ordini_pendenti;%d\r\n", np, no));
   FileClose(h);
   PrintFormat("ABTG_StopCheck: %d posizioni e %d pendenti scritti in MQL5\\Files\\ABTG_STOPCHECK.txt", np, no);
   Alert("ABTG_StopCheck: fatto. Rilancia la riga PowerShell.");
  }
