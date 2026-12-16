//+------------------------------------------------------------------+
//| ABTG_TradeCheck v1.00  (17/12/2026)                              |
//| SOLA LETTURA: per un simbolo (default TSLA) elenca posizioni     |
//| aperte, ordini pendenti e operazioni chiuse degli ultimi N       |
//| giorni (volume, prezzo, commissione, swap, profitto, magic,      |
//| commento) e calcola la commissione in % del nozionale e il       |
//| confronto del volume con le azioni attese dei set Tesla          |
//| (KiraTsla 995011-13, ArtuTsla 995021-23, JackTsla 995031-33).    |
//| Non apre, modifica o chiude ordini. Scrive MQL5\Files.           |
//+------------------------------------------------------------------+
#property copyright "ABTG"
#property version   "1.00"
#property strict
#property script_show_inputs

input string InpSymbol = "TSLA";
input int    InpGiorni = 30;      // storico da leggere (giorni)

// azioni attese (MaxLots) per magic: PROP / MEDIO / ALTO
double Attese(const long magic)
  {
   switch((int)magic)
     {
      case 995011: return 68;   case 995012: return 136;  case 995013: return 227;
      case 995021: return 54;   case 995022: return 107;  case 995023: return 179;
      case 995031: return 77;   case 995032: return 154;  case 995033: return 257;
     }
   return 0;
  }

string Nome(const long magic)
  {
   int m = (int)magic;
   if(m >= 995011 && m <= 995013) return "KiraTsla";
   if(m >= 995021 && m <= 995023) return "ArtuTsla";
   if(m >= 995031 && m <= 995033) return "JackTsla";
   return (magic == 0 ? "manuale" : "altro");
  }

string Tipo(const long t)
  {
   switch((int)t)
     {
      case DEAL_TYPE_BUY: return "buy";
      case DEAL_TYPE_SELL: return "sell";
      case DEAL_TYPE_BALANCE: return "balance";
      case DEAL_TYPE_COMMISSION: return "commission";
     }
   return "tipo" + IntegerToString((int)t);
  }

void OnStart()
  {
   string s = InpSymbol;
   string out = "";
   datetime ora = TimeTradeServer();
   out += StringFormat("ABTG_TradeCheck v1.00  simbolo %s  conto %I64d  server %s  ora server %s\r\n", s, AccountInfoInteger(ACCOUNT_LOGIN), AccountInfoString(ACCOUNT_SERVER), TimeToString(ora, TIME_DATE | TIME_MINUTES | TIME_SECONDS));
   double bid = SymbolInfoDouble(s, SYMBOL_BID), ask = SymbolInfoDouble(s, SYMBOL_ASK), pt = SymbolInfoDouble(s, SYMBOL_POINT);
   out += StringFormat("bid/ask ora: %.2f / %.2f  spread %d punti (%.4f%%)\r\n", bid, ask, (int)SymbolInfoInteger(s, SYMBOL_SPREAD), (bid > 0 ? (ask - bid) / bid * 100.0 : 0.0));
   out += StringFormat("volume min/step/max: %.2f / %.2f / %.2f   contratto %.2f\r\n", SymbolInfoDouble(s, SYMBOL_VOLUME_MIN), SymbolInfoDouble(s, SYMBOL_VOLUME_STEP), SymbolInfoDouble(s, SYMBOL_VOLUME_MAX), SymbolInfoDouble(s, SYMBOL_TRADE_CONTRACT_SIZE));

   // ---- posizioni aperte
   out += "\r\n=== POSIZIONI APERTE ===\r\n";
   int np = 0;
   for(int i = 0; i < PositionsTotal(); i++)
     {
      ulong tk = PositionGetTicket(i);
      if(tk == 0 || PositionGetString(POSITION_SYMBOL) != s) continue;
      long mg = PositionGetInteger(POSITION_MAGIC);
      double v = PositionGetDouble(POSITION_VOLUME);
      double att = Attese(mg);
      out += StringFormat("POS %I64u  %s  magic %I64d (%s)  %s  volume %.2f%s  prezzo %.2f  SL %.2f  TP %.2f  swap %.2f  profitto %.2f  aperta %s  commento '%s'\r\n",
                          tk, (PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? "buy" : "sell"), mg, Nome(mg), s, v,
                          (att > 0 ? StringFormat(" (atteso %.0f: %s)", att, MathAbs(v - att) < 0.0001 ? "OK" : "DIVERSO") : ""),
                          PositionGetDouble(POSITION_PRICE_OPEN), PositionGetDouble(POSITION_SL), PositionGetDouble(POSITION_TP),
                          PositionGetDouble(POSITION_SWAP), PositionGetDouble(POSITION_PROFIT),
                          TimeToString((datetime)PositionGetInteger(POSITION_TIME), TIME_DATE | TIME_MINUTES), PositionGetString(POSITION_COMMENT));
      np++;
     }
   if(np == 0) out += "nessuna\r\n";

   // ---- ordini pendenti
   out += "\r\n=== ORDINI PENDENTI ===\r\n";
   int no = 0;
   for(int i = 0; i < OrdersTotal(); i++)
     {
      ulong tk = OrderGetTicket(i);
      if(tk == 0 || OrderGetString(ORDER_SYMBOL) != s) continue;
      long mg = OrderGetInteger(ORDER_MAGIC);
      double v = OrderGetDouble(ORDER_VOLUME_CURRENT);
      double att = Attese(mg);
      out += StringFormat("ORD %I64u  tipo %d  magic %I64d (%s)  volume %.2f%s  prezzo %.2f  SL %.2f  TP %.2f  commento '%s'\r\n",
                          tk, (int)OrderGetInteger(ORDER_TYPE), mg, Nome(mg), v,
                          (att > 0 ? StringFormat(" (atteso %.0f: %s)", att, MathAbs(v - att) < 0.0001 ? "OK" : "DIVERSO") : ""),
                          OrderGetDouble(ORDER_PRICE_OPEN), OrderGetDouble(ORDER_SL), OrderGetDouble(ORDER_TP), OrderGetString(ORDER_COMMENT));
      no++;
     }
   if(no == 0) out += "nessuno\r\n";

   // ---- storico
   out += "\r\n=== OPERAZIONI (deal) ULTIMI " + IntegerToString(InpGiorni) + " GIORNI ===\r\n";
   double sumcom = 0, sumnoz = 0; int ndeal = 0, nvolok = 0, nvolko = 0;
   if(HistorySelect(ora - (datetime)InpGiorni * 86400, ora + 86400))
     {
      int nt = HistoryDealsTotal();
      for(int i = 0; i < nt; i++)
        {
         ulong tk = HistoryDealGetTicket(i);
         if(tk == 0 || HistoryDealGetString(tk, DEAL_SYMBOL) != s) continue;
         long mg = HistoryDealGetInteger(tk, DEAL_MAGIC);
         long en = HistoryDealGetInteger(tk, DEAL_ENTRY);
         double v = HistoryDealGetDouble(tk, DEAL_VOLUME), px = HistoryDealGetDouble(tk, DEAL_PRICE);
         double cm = HistoryDealGetDouble(tk, DEAL_COMMISSION), fee = HistoryDealGetDouble(tk, DEAL_FEE);
         double sw = HistoryDealGetDouble(tk, DEAL_SWAP), pr = HistoryDealGetDouble(tk, DEAL_PROFIT);
         string note = "";
         if(en == DEAL_ENTRY_IN && Attese(mg) > 0)
           { if(MathAbs(v - Attese(mg)) < 0.0001) { note = " volume atteso OK"; nvolok++; } else { note = StringFormat(" VOLUME DIVERSO (atteso %.0f)", Attese(mg)); nvolko++; } }
         double noz = v * px;   // contratto 1: 1 lotto = 1 azione, prezzo in USD
         out += StringFormat("DEAL %I64u pos %I64d  %s  %s %s  magic %I64d (%s)  vol %.2f  prezzo %.2f  commissione %.4f  fee %.4f  swap %.2f  profitto %.2f  commento '%s'%s\r\n",
                             tk, HistoryDealGetInteger(tk, DEAL_POSITION_ID), TimeToString((datetime)HistoryDealGetInteger(tk, DEAL_TIME), TIME_DATE | TIME_MINUTES | TIME_SECONDS),
                             Tipo(HistoryDealGetInteger(tk, DEAL_TYPE)), (en == DEAL_ENTRY_IN ? "IN" : (en == DEAL_ENTRY_OUT ? "OUT" : "?")), mg, Nome(mg), v, px, cm, fee, sw, pr,
                             HistoryDealGetString(tk, DEAL_COMMENT), note);
         if(en == DEAL_ENTRY_IN || en == DEAL_ENTRY_OUT)
           { sumcom += cm + fee; sumnoz += noz; ndeal++; }
        }
     }
   else out += "HistorySelect fallita\r\n";
   if(ndeal == 0) out += "nessun deal TSLA nel periodo\r\n";

   out += "\r\n=== RIEPILOGO ===\r\n";
   out += StringFormat("deal TSLA letti %d (ingressi e uscite)\r\n", ndeal);
   if(ndeal > 0 && sumnoz > 0)
     {
      out += StringFormat("commissione totale (commissione+fee, valuta conto) %.4f su nozionale USD %.2f = %.5f%% per deal (atteso 0,002%% per lato; il nozionale e in USD, la commissione in EUR: a EURUSD ~1,07 il confronto e approssimato)\r\n", sumcom, sumnoz, sumcom / sumnoz * 100.0);
      out += StringFormat("volumi d'ingresso dei set Tesla: %d uguali alle azioni attese, %d diversi\r\n", nvolok, nvolko);
     }
   out += "NB: se non ci sono ancora deal dei set Tesla, la commissione si legge anche da qualunque deal TSLA (manuale incluso): e per simbolo, non per EA.\r\n";

   string fn = "ABTG_TRADECHECK_" + s + ".txt";
   int h = FileOpen(fn, FILE_WRITE | FILE_TXT | FILE_ANSI);
   if(h == INVALID_HANDLE) { Alert("ABTG_TradeCheck: FileOpen fallito ", GetLastError()); return; }
   FileWriteString(h, out);
   FileClose(h);
   Print("ABTG_TradeCheck: scritto MQL5\\Files\\", fn, " (", ndeal, " deal, ", np, " posizioni, ", no, " pendenti)");
   Alert("ABTG_TradeCheck fatto: ", ndeal, " deal, ", np, " posizioni, ", no, " pendenti. Rilancia la riga PowerShell.");
  }
