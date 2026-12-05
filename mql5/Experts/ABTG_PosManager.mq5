//+------------------------------------------------------------------+
//| ABTG_PosManager.mq5  v1.00  (05/12/2026)                         |
//| Gestore di posizioni APERTE A MANO. NON apre MAI ordini.         |
//| Funzioni (come un position manager comune): parziale a distanza, |
//| stop in pari (break-even), trailing opzionale, SL di default,    |
//| pannello con 3 pulsanti, limite di operazioni al giorno (avviso),|
//| finestra oraria (avviso), diario CSV di ogni chiusura.           |
//| Le distanze sono in UNITA DI PREZZO (DAX: 20 = 20 punti indice;  |
//| oro: 20 = 20 USD; EURUSD: 0.0020 = 20 pip).                      |
//| Programma ORIGINALE ABTG: non copia codice di terzi.             |
//+------------------------------------------------------------------+
#property copyright "ABTG"
#property version   "1.00"
#property strict
#include <Trade/Trade.mqh>

input long   InpMagicGestito   = 0;       // Magic gestito: 0 = ordini manuali, -1 = tutti, altro = quel magic
input bool   InpSoloSimbolo    = true;    // Gestisci solo il simbolo di questo grafico
input double InpParzialeDist   = 20.0;    // Parziale quando il profitto arriva a questa distanza (0 = niente parziale)
input double InpParzialePct    = 50.0;    // Percentuale di volume chiusa col parziale
input double InpBEDist         = 20.0;    // Distanza per lo stop in pari quando il parziale e spento (0 = spento)
input double InpBEExtra        = 0.0;     // Stop in pari + questa distanza a favore (0 = esattamente all ingresso)
input double InpTrailDist      = 0.0;     // Trailing dopo il pareggio: distanza dallo prezzo (0 = spento)
input double InpTrailStep      = 5.0;     // Il trailing sposta lo stop solo se migliora di almeno questo
input double InpSLDefault      = 0.0;     // Se la posizione non ha SL: lo mette a questa distanza dall ingresso (0 = spento)
input int    InpMaxOpGiorno    = 1;       // Operazioni al giorno (avviso alla successiva; 0 = nessun limite)
input bool   InpChiudiExtra    = false;   // Chiude da solo l operazione oltre il limite (di norma NO: solo avviso)
input bool   InpFinestraAttiva = true;    // Avvisa se apri fuori finestra
input string InpFinestraInizio = "08:49"; // Inizio finestra (ORA SERVER del broker)
input string InpFinestraFine   = "12:00"; // Fine finestra (ORA SERVER del broker)
input bool   InpPush           = false;   // Manda anche notifica push al telefono
input bool   InpDiario         = true;    // Scrive Common\Files\ABTG_PosManager_diario.csv a ogni chiusura
input bool   InpPannello       = true;    // Mostra il pannello a grafico
input int    InpPannelloX      = 10;      // Pannello: distanza dal bordo sinistro
input int    InpPannelloY      = 120;     // Pannello: distanza dal bordo basso (alza se copre i pulsanti del Deck)

CTrade   g_trade;
ulong    g_noti[];
datetime g_prossimo = 0;
datetime g_ultimaPulizia = 0;
int      g_wIn = -1, g_wOut = -1;
string   g_pref = "ABTGPM_";
string   g_diario = "ABTG_PosManager_diario.csv";

//--- utilita
int Hm(string s) { string p[]; if(StringSplit(s, ':', p) != 2) return -1; return (int)StringToInteger(p[0]) * 60 + (int)StringToInteger(p[1]); }
double Tick() { double t = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_SIZE); return (t > 0 ? t : _Point); }
double Norm(double p) { double t = Tick(); return NormalizeDouble(MathRound(p / t) * t, _Digits); }
bool Noto(ulong t) { for(int i = 0; i < ArraySize(g_noti); i++) if(g_noti[i] == t) return true; return false; }
void AggiungiNoto(ulong t) { int n = ArraySize(g_noti); ArrayResize(g_noti, n + 1); g_noti[n] = t; }
void Avviso(string m) { Alert("ABTG PosManager: ", m); Print("ABTG PosManager AVVISO: ", m); if(InpPush) SendNotification("ABTG PosManager: " + m); }

bool Gestita(ulong ticket)
{
   if(!PositionSelectByTicket(ticket)) return false;
   if(InpSoloSimbolo && PositionGetString(POSITION_SYMBOL) != _Symbol) return false;
   if(InpMagicGestito >= 0 && PositionGetInteger(POSITION_MAGIC) != InpMagicGestito) return false;
   return true;
}
bool DealGestito(ulong deal)
{
   if(InpSoloSimbolo && HistoryDealGetString(deal, DEAL_SYMBOL) != _Symbol) return false;
   if(InpMagicGestito >= 0 && HistoryDealGetInteger(deal, DEAL_MAGIC) != InpMagicGestito) return false;
   return true;
}
bool InFinestra()
{
   if(g_wIn < 0 || g_wOut < 0) return true;
   MqlDateTime d; TimeToStruct(TimeCurrent(), d);
   int m = d.hour * 60 + d.min;
   return (m >= g_wIn && m <= g_wOut);
}
string NomeFlag(ulong t) { return g_pref + "P_" + IntegerToString((long)t); }

//--- conta le operazioni aperte oggi (ora server) dal gestore
int OperazioniOggi()
{
   datetime ora = TimeCurrent();
   datetime inizio = ora - (ora % 86400);
   if(!HistorySelect(inizio, ora + 60)) return 0;
   int n = 0;
   for(int i = 0; i < HistoryDealsTotal(); i++)
   {
      ulong d = HistoryDealGetTicket(i);
      if(d == 0) continue;
      long tp = HistoryDealGetInteger(d, DEAL_TYPE);
      if(tp != DEAL_TYPE_BUY && tp != DEAL_TYPE_SELL) continue;
      if(HistoryDealGetInteger(d, DEAL_ENTRY) != DEAL_ENTRY_IN) continue;
      if(!DealGestito(d)) continue;
      n++;
   }
   return n;
}

//--- operazioni di modifica
bool ImpostaSL(ulong ticket, double nuovoSL, string perche)
{
   if(!PositionSelectByTicket(ticket)) return false;
   double tp = PositionGetDouble(POSITION_TP);
   if(!g_trade.PositionModify(ticket, Norm(nuovoSL), tp))
   { Print("ABTG PosManager: modifica SL fallita ticket ", ticket, " (", perche, ") rc=", g_trade.ResultRetcode(), " ", g_trade.ResultRetcodeDescription()); g_prossimo = TimeCurrent() + 5; return false; }
   Print("ABTG PosManager: SL ticket ", ticket, " -> ", DoubleToString(Norm(nuovoSL), _Digits), " (", perche, ")");
   return true;
}
bool PortaInPari(ulong ticket)
{
   if(!PositionSelectByTicket(ticket)) return false;
   long tipo = PositionGetInteger(POSITION_TYPE);
   double op = PositionGetDouble(POSITION_PRICE_OPEN), sl = PositionGetDouble(POSITION_SL);
   double nuovo = (tipo == POSITION_TYPE_BUY) ? op + InpBEExtra : op - InpBEExtra;
   double px = (tipo == POSITION_TYPE_BUY) ? SymbolInfoDouble(_Symbol, SYMBOL_BID) : SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   if(tipo == POSITION_TYPE_BUY && nuovo >= px) { Print("ABTG PosManager: stop in pari non applicabile (prezzo sotto l ingresso) ticket ", ticket); return false; }
   if(tipo == POSITION_TYPE_SELL && nuovo <= px) { Print("ABTG PosManager: stop in pari non applicabile (prezzo sopra l ingresso) ticket ", ticket); return false; }
   bool migliora = (sl == 0) || (tipo == POSITION_TYPE_BUY ? nuovo > sl + Tick() / 2 : nuovo < sl - Tick() / 2);
   if(!migliora) return true; // gia in pari o meglio
   return ImpostaSL(ticket, nuovo, "stop in pari");
}
// chiude la quota indicata; ritorna 1 = fatto, 0 = errore, 2 = volume troppo piccolo per dividere
int ChiudiParziale(ulong ticket, double pct)
{
   if(!PositionSelectByTicket(ticket)) return 0;
   double vol = PositionGetDouble(POSITION_VOLUME);
   double stp = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP), mn = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN);
   if(stp <= 0) stp = 0.01;
   double q = MathFloor(vol * pct / 100.0 / stp + 1e-9) * stp;
   q = NormalizeDouble(q, 2);
   if(q < mn - 1e-9 || vol - q < mn - 1e-9) return 2;
   if(!g_trade.PositionClosePartial(ticket, q))
   { Print("ABTG PosManager: parziale fallito ticket ", ticket, " rc=", g_trade.ResultRetcode(), " ", g_trade.ResultRetcodeDescription()); g_prossimo = TimeCurrent() + 5; return 0; }
   Print("ABTG PosManager: parziale ", DoubleToString(q, 2), " lotti chiusi su ticket ", ticket);
   return 1;
}

//--- gestione automatica
void Gestisci()
{
   if(TimeCurrent() < g_prossimo) return;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong t = PositionGetTicket(i);
      if(t == 0 || !Gestita(t)) continue;
      long tipo = PositionGetInteger(POSITION_TYPE);
      double op = PositionGetDouble(POSITION_PRICE_OPEN), sl = PositionGetDouble(POSITION_SL);
      double px = (tipo == POSITION_TYPE_BUY) ? SymbolInfoDouble(_Symbol, SYMBOL_BID) : SymbolInfoDouble(_Symbol, SYMBOL_ASK);
      double d = (tipo == POSITION_TYPE_BUY) ? px - op : op - px;   // profitto in unita di prezzo
      // SL di default
      if(InpSLDefault > 0 && sl == 0)
      { double nsl = (tipo == POSITION_TYPE_BUY) ? op - InpSLDefault : op + InpSLDefault; ImpostaSL(t, nsl, "SL di default"); return; }
      string fl = NomeFlag(t);
      bool fatto = GlobalVariableCheck(fl);
      if(!fatto)
      {
         if(InpParzialeDist > 0 && d >= InpParzialeDist)
         {
            int r = ChiudiParziale(t, InpParzialePct);
            if(r == 0) return;
            if(r == 2) Print("ABTG PosManager: volume troppo piccolo per dividere, solo stop in pari, ticket ", t);
            if(PositionSelectByTicket(t)) { if(PortaInPari(t)) GlobalVariableSet(fl, 1); }
            else GlobalVariableSet(fl, 1);
            return;
         }
         if(InpParzialeDist <= 0 && InpBEDist > 0 && d >= InpBEDist)
         { if(PortaInPari(t)) GlobalVariableSet(fl, 1); return; }
      }
      else if(InpTrailDist > 0 && d > InpTrailDist)
      {
         double nuovo = (tipo == POSITION_TYPE_BUY) ? px - InpTrailDist : px + InpTrailDist;
         bool mig = (sl == 0) || (tipo == POSITION_TYPE_BUY ? nuovo >= sl + InpTrailStep : nuovo <= sl - InpTrailStep);
         if(mig) { ImpostaSL(t, nuovo, "trailing"); return; }
      }
   }
}

//--- nuove operazioni: limite giornaliero e finestra
void ControllaNuove()
{
   for(int i = 0; i < PositionsTotal(); i++)
   {
      ulong t = PositionGetTicket(i);
      if(t == 0 || !Gestita(t) || Noto(t)) continue;
      AggiungiNoto(t);
      int n = OperazioniOggi();
      string s = PositionGetString(POSITION_SYMBOL);
      if(InpMaxOpGiorno > 0 && n > InpMaxOpGiorno)
      {
         Avviso(StringFormat("operazione n. %d di oggi su %s (limite %d). Una operazione al giorno.", n, s, InpMaxOpGiorno));
         if(InpChiudiExtra) { if(g_trade.PositionClose(t)) Print("ABTG PosManager: chiusa l operazione oltre il limite, ticket ", t); }
      }
      if(InpFinestraAttiva && !InFinestra())
         Avviso(StringFormat("operazione aperta fuori finestra %s-%s (ora server %s) su %s.", InpFinestraInizio, InpFinestraFine, TimeToString(TimeCurrent(), TIME_MINUTES), s));
   }
}

//--- diario CSV
void ScriviDiario(ulong deal)
{
   if(!InpDiario) return;
   if(!HistoryDealSelect(deal)) return;
   long entry = HistoryDealGetInteger(deal, DEAL_ENTRY);
   if(entry != DEAL_ENTRY_OUT && entry != DEAL_ENTRY_OUT_BY && entry != DEAL_ENTRY_INOUT) return;
   if(!DealGestito(deal)) return;
   long tipoDeal = HistoryDealGetInteger(deal, DEAL_TYPE);
   if(tipoDeal != DEAL_TYPE_BUY && tipoDeal != DEAL_TYPE_SELL) return;
   string sym = HistoryDealGetString(deal, DEAL_SYMBOL);
   long pid = HistoryDealGetInteger(deal, DEAL_POSITION_ID);
   datetime tc = (datetime)HistoryDealGetInteger(deal, DEAL_TIME);
   double vol = HistoryDealGetDouble(deal, DEAL_VOLUME), px = HistoryDealGetDouble(deal, DEAL_PRICE);
   double pr = HistoryDealGetDouble(deal, DEAL_PROFIT) + HistoryDealGetDouble(deal, DEAL_SWAP) + HistoryDealGetDouble(deal, DEAL_COMMISSION) + HistoryDealGetDouble(deal, DEAL_FEE);
   string com = HistoryDealGetString(deal, DEAL_COMMENT);
   // ingresso della stessa posizione
   double pin = 0; datetime tin = 0;
   if(HistorySelectByPosition(pid))
   {
      for(int i = 0; i < HistoryDealsTotal(); i++)
      {
         ulong d2 = HistoryDealGetTicket(i);
         if(d2 != 0 && HistoryDealGetInteger(d2, DEAL_ENTRY) == DEAL_ENTRY_IN) { pin = HistoryDealGetDouble(d2, DEAL_PRICE); tin = (datetime)HistoryDealGetInteger(d2, DEAL_TIME); break; }
      }
   }
   string lato = (tipoDeal == DEAL_TYPE_SELL) ? "buy" : "sell";            // il deal di uscita e opposto al lato aperto
   double dist = (lato == "buy") ? px - pin : pin - px;
   int fh = FileOpen(g_diario, FILE_READ | FILE_WRITE | FILE_CSV | FILE_COMMON | FILE_ANSI, ';');
   if(fh == INVALID_HANDLE) { Print("ABTG PosManager: diario non apribile err ", GetLastError()); return; }
   if(FileSize(fh) == 0) FileWrite(fh, "chiusura", "apertura", "simbolo", "lato", "volume", "prezzo_ingresso", "prezzo_uscita", "distanza_prezzo", "profitto_netto", "commento", "position_id", "magic");
   FileSeek(fh, 0, SEEK_END);
   FileWrite(fh, TimeToString(tc, TIME_DATE | TIME_SECONDS), TimeToString(tin, TIME_DATE | TIME_SECONDS), sym, lato, DoubleToString(vol, 2),
             DoubleToString(pin, _Digits), DoubleToString(px, _Digits), DoubleToString(dist, _Digits), DoubleToString(pr, 2), com, (string)pid, (string)HistoryDealGetInteger(deal, DEAL_MAGIC));
   FileClose(fh);
}
void OnTradeTransaction(const MqlTradeTransaction &trans, const MqlTradeRequest &request, const MqlTradeResult &result)
{
   if(trans.type == TRADE_TRANSACTION_DEAL_ADD && trans.deal > 0) ScriviDiario(trans.deal);
}

//--- pannello
string Ob(string n) { return g_pref + n; }
void CreaPulsante(string n, string testo, int x, int y, int w)
{
   string o = Ob(n);
   ObjectCreate(0, o, OBJ_BUTTON, 0, 0, 0);
   ObjectSetInteger(0, o, OBJPROP_CORNER, CORNER_LEFT_LOWER);
   ObjectSetInteger(0, o, OBJPROP_XDISTANCE, x); ObjectSetInteger(0, o, OBJPROP_YDISTANCE, y);
   ObjectSetInteger(0, o, OBJPROP_XSIZE, w); ObjectSetInteger(0, o, OBJPROP_YSIZE, 22);
   ObjectSetString(0, o, OBJPROP_TEXT, testo); ObjectSetInteger(0, o, OBJPROP_FONTSIZE, 8);
   ObjectSetInteger(0, o, OBJPROP_COLOR, clrWhite); ObjectSetInteger(0, o, OBJPROP_BGCOLOR, C'45,45,60'); ObjectSetInteger(0, o, OBJPROP_BORDER_COLOR, clrGray);
   ObjectSetInteger(0, o, OBJPROP_SELECTABLE, false);
}
void CreaPannello()
{
   if(!InpPannello) return;
   string o = Ob("stato");
   ObjectCreate(0, o, OBJ_LABEL, 0, 0, 0);
   ObjectSetInteger(0, o, OBJPROP_CORNER, CORNER_LEFT_LOWER);
   ObjectSetInteger(0, o, OBJPROP_XDISTANCE, InpPannelloX); ObjectSetInteger(0, o, OBJPROP_YDISTANCE, InpPannelloY + 28);
   ObjectSetInteger(0, o, OBJPROP_FONTSIZE, 8); ObjectSetInteger(0, o, OBJPROP_COLOR, clrWhite); ObjectSetInteger(0, o, OBJPROP_SELECTABLE, false);
   CreaPulsante("be", "STOP IN PARI", InpPannelloX, InpPannelloY, 92);
   CreaPulsante("parz", "PARZIALE ORA", InpPannelloX + 96, InpPannelloY, 92);
   CreaPulsante("chiudi", "CHIUDI TUTTO", InpPannelloX + 192, InpPannelloY, 92);
}
void AggiornaPannello()
{
   if(!InpPannello) return;
   int gest = 0;
   for(int i = 0; i < PositionsTotal(); i++) { ulong t = PositionGetTicket(i); if(t != 0 && Gestita(t)) gest++; }
   string fin = (InpFinestraAttiva ? (InFinestra() ? "DENTRO" : "FUORI") : "-");
   string tx = StringFormat("PosManager  gestite:%d  oggi:%d/%d  parziale:%s%%@%s  finestra:%s", gest, OperazioniOggi(), InpMaxOpGiorno,
                            DoubleToString(InpParzialePct, 0), DoubleToString(InpParzialeDist, (InpParzialeDist == MathFloor(InpParzialeDist) ? 0 : 4)), fin);
   ObjectSetString(0, Ob("stato"), OBJPROP_TEXT, tx);
   ChartRedraw();
}
void Pulizia()
{
   // toglie i flag dei ticket non piu aperti
   for(int i = GlobalVariablesTotal() - 1; i >= 0; i--)
   {
      string nm = GlobalVariableName(i);
      if(StringFind(nm, g_pref + "P_") != 0) continue;
      ulong t = (ulong)StringToInteger(StringSubstr(nm, StringLen(g_pref + "P_")));
      if(!PositionSelectByTicket(t)) GlobalVariableDel(nm);
   }
}
void OnChartEvent(const int id, const long &lparam, const double &dparam, const string &sparam)
{
   if(id != CHARTEVENT_OBJECT_CLICK) return;
   if(sparam != Ob("be") && sparam != Ob("parz") && sparam != Ob("chiudi")) return;
   ObjectSetInteger(0, sparam, OBJPROP_STATE, false);
   if(sparam == Ob("chiudi"))
   {
      if(MessageBox("Chiudere TUTTE le posizioni gestite su questo simbolo?", "ABTG PosManager", MB_YESNO | MB_ICONQUESTION) != IDYES) return;
      for(int i = PositionsTotal() - 1; i >= 0; i--) { ulong t = PositionGetTicket(i); if(t != 0 && Gestita(t)) g_trade.PositionClose(t); }
      return;
   }
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong t = PositionGetTicket(i); if(t == 0 || !Gestita(t)) continue;
      if(sparam == Ob("be")) { if(PortaInPari(t)) GlobalVariableSet(NomeFlag(t), 1); }
      else
      {
         int r = ChiudiParziale(t, InpParzialePct);
         if(r == 2) Print("ABTG PosManager: volume troppo piccolo per dividere, ticket ", t);
         if(r != 0) GlobalVariableSet(NomeFlag(t), 1);
      }
   }
}

//--- ciclo di vita
int OnInit()
{
   g_wIn = Hm(InpFinestraInizio); g_wOut = Hm(InpFinestraFine);
   if(InpFinestraAttiva && (g_wIn < 0 || g_wOut < 0)) { Alert("ABTG PosManager: finestra oraria non valida (usa HH:MM)"); return INIT_PARAMETERS_INCORRECT; }
   if(InpParzialePct <= 0 || InpParzialePct >= 100) { Alert("ABTG PosManager: percentuale del parziale fuori da 0-100"); return INIT_PARAMETERS_INCORRECT; }
   g_trade.SetTypeFillingBySymbol(_Symbol);
   g_trade.SetDeviationInPoints(50);
   ArrayResize(g_noti, 0);
   for(int i = 0; i < PositionsTotal(); i++) { ulong t = PositionGetTicket(i); if(t != 0 && Gestita(t)) AggiungiNoto(t); }   // quelle gia aperte non sono "nuove"
   if(!MQLInfoInteger(MQL_TRADE_ALLOWED) || !TerminalInfoInteger(TERMINAL_TRADE_ALLOWED))
      Alert("ABTG PosManager: il trading algoritmico NON e consentito (tasto Algo Trading / spunta nelle proprieta dell EA): senza, non posso modificare le posizioni.");
   CreaPannello(); EventSetTimer(1);
   PrintFormat("ABTG PosManager v1.00 INPUT: magic=%d soloSimbolo=%s parziale=%.4f@%.0f%% BEdist=%.4f BEextra=%.4f trail=%.4f/%.4f SLdefault=%.4f maxOp=%d chiudiExtra=%s finestra=%s-%s",
               (int)InpMagicGestito, (string)InpSoloSimbolo, InpParzialeDist, InpParzialePct, InpBEDist, InpBEExtra, InpTrailDist, InpTrailStep, InpSLDefault, InpMaxOpGiorno,
               (string)InpChiudiExtra, InpFinestraInizio, InpFinestraFine);
   return INIT_SUCCEEDED;
}
void OnDeinit(const int reason)
{
   EventKillTimer();
   ObjectsDeleteAll(0, g_pref);
}
void OnTick() { Gestisci(); }
void OnTimer()
{
   Gestisci(); ControllaNuove(); AggiornaPannello();
   if(TimeCurrent() - g_ultimaPulizia > 60) { Pulizia(); g_ultimaPulizia = TimeCurrent(); }
}
