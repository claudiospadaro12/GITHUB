//+------------------------------------------------------------------+
//| ABTG_ProvaStop v1.00  (28/12/2026)                               |
//| SCRIPT DI PROVA, NON e un EA della flotta. Piazza un ordine     |
//| STOP minuscolo (default 0,01 lotti) poco sopra l'ask (o sotto il |
//| bid), aspetta che scatti, lo CHIUDE subito a mercato e ripete.   |
//| Serve a misurare ritardo e slippage degli ordini stop su due     |
//| conti con la STESSA taglia, lanciandolo nello stesso secondo     |
//| (InpStartGMT) in due terminali dello stesso PC.                  |
//| Il dettaglio dei fill lo legge poi ABTG_SlippageExport (magic).  |
//| Per sicurezza: InpConfirm=false = solo anteprima, non invia nulla|
//+------------------------------------------------------------------+
#property copyright "ABTG"
#property version   "1.00"
#property strict
#property script_show_inputs

input bool   InpConfirm   = false;      // true = invia davvero gli ordini (false = anteprima)
input string InpSymbol    = "XAUUSD";   // simbolo
input double InpLots      = 0.01;       // lotti (massimo 0,05)
input int    InpRounds    = 10;         // numero di prove (massimo 30)
input double InpDistance  = 0.60;       // distanza dello stop dal prezzo, in unita di prezzo (oro: USD)
input double InpStopLoss  = 3.00;       // stop loss di sicurezza dall'ingresso (unita di prezzo)
input string InpStartGMT  = "";         // ora di partenza HH:MM:SS GMT (vuoto = subito); stessa in entrambi i terminali
input int    InpWaitSec   = 90;         // attesa massima dello scatto per prova (s)
input int    InpPauseSec  = 20;         // pausa fra due prove (s)
input double InpMaxSpread = 1.50;       // non piazza se lo spread supera questo valore (unita di prezzo)
input double InpMinEquity = 0;          // 0 = nessun controllo; se > 0 non parte con equity inferiore
input long   InpMagic     = 999001;     // magic delle prove

string g_log;

void Log(string s)
  {
   Print("PROVASTOP: ", s);
   int h = FileOpen(g_log, FILE_READ | FILE_WRITE | FILE_TXT | FILE_ANSI | FILE_SHARE_READ | FILE_SHARE_WRITE);
   if(h == INVALID_HANDLE) return;
   FileSeek(h, 0, SEEK_END);
   FileWriteString(h, TimeToString(TimeGMT(), TIME_DATE | TIME_SECONDS) + " GMT; " + s + "\r\n");
   FileClose(h);
  }

bool Invia(MqlTradeRequest &rq, MqlTradeResult &rs)
  {
   ZeroMemory(rs);
   if(!OrderSend(rq, rs)) return(false);
   return(rs.retcode == TRADE_RETCODE_DONE || rs.retcode == TRADE_RETCODE_PLACED);
  }

ulong TrovaPosizione()
  {
   for(int i = PositionsTotal() - 1; i >= 0; i--)
     {
      string s = PositionGetSymbol(i);
      if(s == InpSymbol && PositionGetInteger(POSITION_MAGIC) == InpMagic) return((ulong)PositionGetInteger(POSITION_TICKET));
     }
   return(0);
  }

bool Chiudi(ulong ticket)
  {
   for(int k = 0; k < 8; k++)
     {
      if(!PositionSelectByTicket(ticket)) return(true);
      long tipo = PositionGetInteger(POSITION_TYPE);
      double vol = PositionGetDouble(POSITION_VOLUME);
      MqlTick t; if(!SymbolInfoTick(InpSymbol, t)) { Sleep(200); continue; }
      long fm = SymbolInfoInteger(InpSymbol, SYMBOL_FILLING_MODE);
      MqlTradeRequest rq; MqlTradeResult rs; ZeroMemory(rq);
      rq.action = TRADE_ACTION_DEAL; rq.symbol = InpSymbol; rq.position = ticket; rq.volume = vol; rq.magic = InpMagic;
      rq.type = (tipo == POSITION_TYPE_BUY) ? ORDER_TYPE_SELL : ORDER_TYPE_BUY;
      rq.price = (tipo == POSITION_TYPE_BUY) ? t.bid : t.ask;
      rq.deviation = 100; rq.comment = "ABTG PROVASTOP chiusura";
      rq.type_filling = ((fm & SYMBOL_FILLING_IOC) != 0) ? ORDER_FILLING_IOC : (((fm & SYMBOL_FILLING_FOK) != 0) ? ORDER_FILLING_FOK : ORDER_FILLING_RETURN);
      if(Invia(rq, rs)) return(true);
      Log("chiusura tentativo " + IntegerToString(k + 1) + " retcode " + IntegerToString((int)rs.retcode));
      Sleep(250);
     }
   return(!PositionSelectByTicket(ticket));
  }

bool PiazzaStop(bool buy, double ask, double bid, ulong &ticket, double &livello)
  {
   int dg = (int)SymbolInfoInteger(InpSymbol, SYMBOL_DIGITS);
   livello = NormalizeDouble(buy ? ask + InpDistance : bid - InpDistance, dg);
   double sl = NormalizeDouble(buy ? livello - InpStopLoss : livello + InpStopLoss, dg);
   ENUM_ORDER_TYPE_FILLING cand[3] = { ORDER_FILLING_RETURN, ORDER_FILLING_IOC, ORDER_FILLING_FOK };
   for(int c = 0; c < 3; c++)
     {
      MqlTradeRequest rq; MqlTradeResult rs; ZeroMemory(rq);
      rq.action = TRADE_ACTION_PENDING; rq.symbol = InpSymbol; rq.volume = InpLots; rq.magic = InpMagic;
      rq.type = buy ? ORDER_TYPE_BUY_STOP : ORDER_TYPE_SELL_STOP; rq.price = livello; rq.sl = sl;
      rq.type_filling = cand[c]; rq.type_time = ORDER_TIME_GTC; rq.comment = "ABTG PROVASTOP";
      if(Invia(rq, rs)) { ticket = rs.order; return(true); }
      Log("ordine rifiutato retcode " + IntegerToString((int)rs.retcode) + " (filling " + IntegerToString((int)cand[c]) + ")");
      if(rs.retcode != TRADE_RETCODE_INVALID_FILL) break;
     }
   return(false);
  }

void OnStart()
  {
   long login = AccountInfoInteger(ACCOUNT_LOGIN);
   g_log = "ABTG_PROVASTOP_" + IntegerToString(login) + ".txt";
   int rounds = MathMin(MathMax(InpRounds, 1), 30);
   double lots = MathMin(InpLots, 0.05);
   Log("conto " + IntegerToString(login) + " server " + AccountInfoString(ACCOUNT_SERVER) + " equity " + DoubleToString(AccountInfoDouble(ACCOUNT_EQUITY), 2));
   Log("piano: " + IntegerToString(rounds) + " prove, " + DoubleToString(lots, 2) + " lotti su " + InpSymbol + ", distanza " + DoubleToString(InpDistance, 2) + ", SL " + DoubleToString(InpStopLoss, 2) + ", magic " + IntegerToString(InpMagic) + ", partenza " + (InpStartGMT == "" ? "subito" : InpStartGMT + " GMT"));
   if(!InpConfirm) { Alert("ABTG_ProvaStop: ANTEPRIMA, non ho inviato nulla. Metti InpConfirm = true per partire."); return; }
   if(!TerminalInfoInteger(TERMINAL_TRADE_ALLOWED) || !MQLInfoInteger(MQL_TRADE_ALLOWED) || !AccountInfoInteger(ACCOUNT_TRADE_ALLOWED))
     { Alert("ABTG_ProvaStop: trading non consentito (Algo Trading spento o conto in sola lettura)."); return; }
   if(InpMinEquity > 0 && AccountInfoDouble(ACCOUNT_EQUITY) < InpMinEquity)
     { Alert("ABTG_ProvaStop: equity sotto il minimo impostato (" + DoubleToString(InpMinEquity, 2) + "): non parto."); Log("RIFIUTATO: equity sotto il minimo"); return; }
   if(!SymbolSelect(InpSymbol, true)) { Alert("ABTG_ProvaStop: simbolo non trovato."); return; }
   if(InpStartGMT != "")
     {
      string p[]; if(StringSplit(InpStartGMT, ':', p) != 3) { Alert("ABTG_ProvaStop: InpStartGMT deve essere HH:MM:SS."); return; }
      MqlDateTime d; TimeToStruct(TimeGMT(), d); d.hour = (int)StringToInteger(p[0]); d.min = (int)StringToInteger(p[1]); d.sec = (int)StringToInteger(p[2]);
      datetime target = StructToTime(d);
      if(target < TimeGMT() - 1) { Alert("ABTG_ProvaStop: l'ora di partenza e gia passata."); return; }
      Log("attendo le " + InpStartGMT + " GMT");
      while(TimeGMT() < target && !IsStopped()) { Comment("ABTG_ProvaStop: partenza fra " + IntegerToString((int)(target - TimeGMT())) + " s"); Sleep(50); }
     }
   int fill = 0, nofill = 0, skip = 0;
   for(int r = 0; r < rounds && !IsStopped(); r++)
     {
      bool buy = (r % 2 == 0);
      MqlTick t;
      if(!SymbolInfoTick(InpSymbol, t) || t.ask <= 0 || t.bid <= 0) { Log("prova " + IntegerToString(r + 1) + ": nessun prezzo (mercato chiuso?), salto"); skip++; Sleep(InpPauseSec * 1000); continue; }
      if(t.ask - t.bid > InpMaxSpread) { Log("prova " + IntegerToString(r + 1) + ": spread " + DoubleToString(t.ask - t.bid, 2) + " troppo largo, salto"); skip++; Sleep(InpPauseSec * 1000); continue; }
      ulong tk = 0; double lv = 0;
      if(!PiazzaStop(buy, t.ask, t.bid, tk, lv)) { skip++; Sleep(InpPauseSec * 1000); continue; }
      Log("prova " + IntegerToString(r + 1) + (buy ? " BUY STOP " : " SELL STOP ") + DoubleToString(lv, 2) + " ordine " + IntegerToString((long)tk) + " bid " + DoubleToString(t.bid, 2) + " ask " + DoubleToString(t.ask, 2));
      ulong start = GetTickCount64(); ulong pos = 0; bool pendente = true;
      while(GetTickCount64() - start < (ulong)InpWaitSec * 1000 && !IsStopped())
        {
         Sleep(25);
         pendente = OrderSelect(tk);
         if(!pendente) { pos = TrovaPosizione(); break; }
        }
      if(pendente)
        {
         MqlTradeRequest rq; MqlTradeResult rs; ZeroMemory(rq); rq.action = TRADE_ACTION_REMOVE; rq.order = tk;
         Invia(rq, rs); Log("prova " + IntegerToString(r + 1) + ": non e scattato entro " + IntegerToString(InpWaitSec) + " s, ordine cancellato"); nofill++;
        }
      else if(pos > 0)
        {
         Log("prova " + IntegerToString(r + 1) + ": SCATTATO, posizione " + IntegerToString((long)pos) + ", chiudo a mercato");
         bool ok = Chiudi(pos); Log("prova " + IntegerToString(r + 1) + (ok ? ": chiusa" : ": CHIUSURA NON RIUSCITA, controlla a mano la posizione ") + IntegerToString((long)pos)); fill++;
        }
      else { Log("prova " + IntegerToString(r + 1) + ": ordine sparito senza posizione (chiuso da altri? Guardian?)"); nofill++; }
      Comment("ABTG_ProvaStop: scattate " + IntegerToString(fill) + ", non scattate " + IntegerToString(nofill) + ", saltate " + IntegerToString(skip));
      Sleep(InpPauseSec * 1000);
     }
   Comment("");
   Log("FINE: scattate " + IntegerToString(fill) + ", non scattate " + IntegerToString(nofill) + ", saltate " + IntegerToString(skip));
   Alert("ABTG_ProvaStop finito: scattate " + IntegerToString(fill) + ", non scattate " + IntegerToString(nofill) + ", saltate " + IntegerToString(skip) + ". Vedi MQL5\\Files\\" + g_log);
  }
