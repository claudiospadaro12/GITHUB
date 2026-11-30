//+------------------------------------------------------------------+
//| PropFirmShield.mqh  v1.02 (01/12/2026): TakeFridayClosed(), CloseOwn(), Modify per ticket, messaggio 'ingresso saltato' una volta al giorno. v1.01 (01/12/2026): nel tester cancella le variabili globali EAF_ all'avvio (niente HALT ereditato fra prove). v1.00 30/11/2026  - EA FACTORY, modulo comune |
//| Claudio - EA proprietari. Uso in ogni EA:                          |
//|   #include <EAF/PropFirmShield.mqh>                                |
//|   CPropShield shield;                                              |
//|   OnInit : shield.Init(InpMagic);                                  |
//|   OnTick : if(!shield.Tick()) return;   // false = fermo/halt     |
//|   ingresso: shield.Open(true/false, slPrezzo, tpPrezzo, "commento")|
//| Garantisce: SL fisico obbligatorio, lotto da rischio reale %,      |
//| Max Daily DD e Max Total DD (con flottante), spread, sessione,     |
//| chiusura del venerdi, tetto richieste/giorno. Niente martingala.   |
//| Limiti INTERNI piu stretti di quelli della prop (default 4% / 8%). |
//| NON compilato dall'autore: compilare con MetaEditor e leggere il log|
//+------------------------------------------------------------------+
#property copyright "Claudio - EA Factory (proprietario)"
#include <Trade/Trade.mqh>

input group "=== PropFirm Shield ==="
input double InpShRiskPct        = 0.50;  // rischio % del saldo per operazione (sullo SL)
input double InpShDailyDDPct     = 4.0;   // Max Daily DD interno % del capitale iniziale (limite prop 5%)
input double InpShTotalDDPct     = 8.0;   // Max Total DD interno % del capitale iniziale (limite prop 10%)
input double InpShInitBalance    = 0.0;   // capitale iniziale della prop (0 = saldo al primo avvio, salvato)
input int    InpShDayResetHour   = 0;     // ora SERVER del cambio giorno della prop (FTMO: mezzanotte CET = 1 se server = ora italiana+1)
input int    InpShMaxSpreadPts   = 0;     // spread massimo in punti (0 = spento)
input int    InpShSessStart      = 0;     // finestra oraria SERVER: inizio (start=end: sempre aperto)
input int    InpShSessEnd        = 0;     // finestra oraria SERVER: fine
input int    InpShFridayCloseHr  = -1;    // venerdi dall'ora SERVER: chiude tutto e niente ingressi (-1 = spento; per conti senza weekend, es. 20)
input int    InpShMaxReqDay      = 1500;  // tetto richieste di trading al giorno (FTMO: 2000)

class CPropShield
  {
private:
   CTrade   m_t;
   long     m_magic;
   double   m_init;
   datetime m_dayKey;
   double   m_dayRef;
   bool     m_haltDay, m_haltTotal;
   int      m_req;
   bool     m_friClosed;
   datetime m_skipDay;
   string   m_gv;
   string   Tag(){ return "[EAF "+(string)m_magic+"] "; }
   double   Key(const string n){ return GlobalVariableGet(m_gv+n); }
   void     Put(const string n,const double v){ GlobalVariableSet(m_gv+n,v); }
   datetime DayKey()
     {
      datetime t=TimeCurrent()-InpShDayResetHour*3600; MqlDateTime d; TimeToStruct(t,d);
      d.hour=0; d.min=0; d.sec=0; return StructToTime(d)+InpShDayResetHour*3600;
     }
   void     CloseAll()
     {
      for(int i=PositionsTotal()-1;i>=0;i--)
        { ulong tk=PositionGetTicket(i); if(tk==0) continue;
          if(PositionGetInteger(POSITION_MAGIC)!=m_magic || PositionGetString(POSITION_SYMBOL)!=_Symbol) continue;
          m_t.PositionClose(tk); m_req++; }
      for(int i=OrdersTotal()-1;i>=0;i--)
        { ulong tk=OrderGetTicket(i); if(tk==0) continue;
          if(OrderGetInteger(ORDER_MAGIC)!=m_magic || OrderGetString(ORDER_SYMBOL)!=_Symbol) continue;
          m_t.OrderDelete(tk); m_req++; }
     }
   bool     HasOwn()
     {
      for(int i=PositionsTotal()-1;i>=0;i--){ ulong tk=PositionGetTicket(i); if(tk==0) continue;
         if(PositionGetInteger(POSITION_MAGIC)==m_magic && PositionGetString(POSITION_SYMBOL)==_Symbol) return true; }
      return false;
     }
public:
   bool Init(const long magic)
     {
      m_magic=magic; m_req=0; m_haltDay=false; m_haltTotal=false; m_friClosed=false; m_skipDay=0;
      m_t.SetExpertMagicNumber(magic); m_t.SetTypeFillingBySymbol(_Symbol); m_t.SetDeviationInPoints(30);
      m_gv="EAF_"+(string)AccountInfoInteger(ACCOUNT_LOGIN)+"_";
      if(MQLInfoInteger(MQL_TESTER)) GlobalVariablesDeleteAll(m_gv);   // tester: ogni prova parte pulita (in reale lo stato HALT resta di proposito)
      m_init=InpShInitBalance;
      if(m_init<=0){ if(GlobalVariableCheck(m_gv+"INIT")) m_init=Key("INIT"); else { m_init=AccountInfoDouble(ACCOUNT_BALANCE); Put("INIT",m_init); } }
      m_haltTotal=(GlobalVariableCheck(m_gv+"HALTT") && Key("HALTT")>0);
      m_dayKey=0; m_dayRef=0;
      Print(Tag(),"Shield attivo: capitale iniziale ",DoubleToString(m_init,2)," DD giorno ",InpShDailyDDPct,"% totale ",InpShTotalDDPct,"% rischio ",InpShRiskPct,"%");
      return true;
     }
   double DailyLimitMoney(){ return m_init*InpShDailyDDPct/100.0; }
   double TotalFloor(){ return m_init*(1.0-InpShTotalDDPct/100.0); }
   // da chiamare a OGNI tick. false = non operare (fermo per oggi o per sempre)
   bool Tick()
     {
      double eq=AccountInfoDouble(ACCOUNT_EQUITY), bal=AccountInfoDouble(ACCOUNT_BALANCE);
      datetime dk=DayKey();
      if(dk!=m_dayKey)
        {
         m_dayKey=dk; m_req=0; m_haltDay=false;
         if(GlobalVariableCheck(m_gv+"DAYKEY") && (datetime)(long)Key("DAYKEY")==dk) m_dayRef=Key("DAYREF");
         else { m_dayRef=MathMax(bal,eq); Put("DAYKEY",(double)(long)dk); Put("DAYREF",m_dayRef); }
        }
      if(m_haltTotal) { if(HasOwn()) CloseAll(); return false; }
      if(eq<=TotalFloor())
        { Print(Tag(),"MAX TOTAL DD raggiunto: equity ",DoubleToString(eq,2)," <= ",DoubleToString(TotalFloor(),2),". Chiudo tutto e mi fermo."); CloseAll(); m_haltTotal=true; Put("HALTT",1); return false; }
      if(m_dayRef-eq>=DailyLimitMoney())
        { if(!m_haltDay) Print(Tag(),"MAX DAILY DD raggiunto: perdita ",DoubleToString(m_dayRef-eq,2)," >= ",DoubleToString(DailyLimitMoney(),2),". Chiudo tutto fino al giorno dopo."); CloseAll(); m_haltDay=true; return false; }
      if(m_haltDay) { if(HasOwn()) CloseAll(); return false; }
      if(InpShFridayCloseHr>=0)
        { MqlDateTime d; TimeToStruct(TimeCurrent(),d);
          if(d.day_of_week==5 && d.hour>=InpShFridayCloseHr){ if(HasOwn()){ CloseAll(); m_friClosed=true; } } }
      return true;
     }
   bool InSession()
     {
      if(InpShSessStart==InpShSessEnd) return true;
      MqlDateTime d; TimeToStruct(TimeCurrent(),d); int h=d.hour;
      return (InpShSessStart<InpShSessEnd) ? (h>=InpShSessStart && h<InpShSessEnd) : (h>=InpShSessStart || h<InpShSessEnd);
     }
   bool EntriesAllowed()
     {
      if(m_haltDay || m_haltTotal) return false;
      if(m_req>=InpShMaxReqDay) return false;
      if(!InSession()) return false;
      if(InpShMaxSpreadPts>0 && SymbolInfoInteger(_Symbol,SYMBOL_SPREAD)>InpShMaxSpreadPts) return false;
      if(InpShFridayCloseHr>=0){ MqlDateTime d; TimeToStruct(TimeCurrent(),d); if(d.day_of_week==5 && d.hour>=InpShFridayCloseHr) return false; }
      return true;
     }
   // perdita in denaro per 1 lotto se lo SL e a distanza dist (prezzo)
   double LossPerLot(const bool buy,const double price,const double dist)
     {
      double prof=0; double p2=buy?price-dist:price+dist;
      if(!OrderCalcProfit(buy?ORDER_TYPE_BUY:ORDER_TYPE_SELL,_Symbol,1.0,price,p2,prof)) return 0;
      return MathAbs(prof);
     }
   double Lots(const bool buy,const double price,const double dist,double &riskMoney)
     {
      riskMoney=0; if(dist<=0) return 0;
      double lpl=LossPerLot(buy,price,dist); if(lpl<=0) return 0;
      double want=AccountInfoDouble(ACCOUNT_BALANCE)*InpShRiskPct/100.0;
      double step=SymbolInfoDouble(_Symbol,SYMBOL_VOLUME_STEP), mn=SymbolInfoDouble(_Symbol,SYMBOL_VOLUME_MIN), mx=SymbolInfoDouble(_Symbol,SYMBOL_VOLUME_MAX);
      if(step<=0) step=0.01;
      double lot=MathFloor(want/lpl/step)*step;
      if(lot<mn){ if(mn*lpl>2.0*want) return 0; lot=mn; }   // il lotto minimo rischierebbe piu del doppio: non entro
      if(lot>mx) lot=mx;
      riskMoney=lot*lpl; return NormalizeDouble(lot,2);
     }
   // apre SOLO con SL fisico; rifiuta se manca lo SL o se il rischio non entra nei limiti
   bool Open(const bool buy,double sl,double tp,const string comment)
     {
      if(!EntriesAllowed()) return false;
      if(sl<=0){ Print(Tag(),"ordine RIFIUTATO: manca lo stop loss"); return false; }
      double tick=SymbolInfoDouble(_Symbol,SYMBOL_TRADE_TICK_SIZE); if(tick<=0) tick=_Point;
      sl=NormalizeDouble(MathRound(sl/tick)*tick,_Digits); if(tp>0) tp=NormalizeDouble(MathRound(tp/tick)*tick,_Digits);
      double price=buy?SymbolInfoDouble(_Symbol,SYMBOL_ASK):SymbolInfoDouble(_Symbol,SYMBOL_BID);
      double rm; double lot=Lots(buy,price,MathAbs(price-sl),rm); if(lot<=0){ Print(Tag(),"lotto non valido o rischio minimo troppo alto"); return false; }
      double eq=AccountInfoDouble(ACCOUNT_EQUITY);
      if((m_dayRef-eq)+rm>DailyLimitMoney() || (eq-rm)<=TotalFloor()){ if(m_skipDay!=m_dayKey){ Print(Tag(),"ingresso saltato: il rischio non entra nei limiti residui (messaggio una volta al giorno)"); m_skipDay=m_dayKey; } return false; }
      string cm=comment; StringReplace(cm,";"," "); if(StringLen(cm)>24) cm=StringSubstr(cm,0,24);
      m_req++;
      return buy ? m_t.Buy(lot,_Symbol,0,sl,tp,cm) : m_t.Sell(lot,_Symbol,0,sl,tp,cm);
     }
   bool Modify(const double sl,const double tp)
     { if(sl<=0) return false; m_req++; return m_t.PositionModify(_Symbol,sl,tp); }
   bool Modify(const ulong ticket,const double sl,const double tp)
     { if(sl<=0) return false; m_req++; return m_t.PositionModify(ticket,sl,tp); }
   void CloseOwn(){ CloseAll(); }
   bool TakeFridayClosed(){ bool r=m_friClosed; m_friClosed=false; return r; }
   long Magic(){ return m_magic; }
   int  Requests(){ return m_req; }
  };
