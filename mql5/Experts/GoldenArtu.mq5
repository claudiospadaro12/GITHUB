//+------------------------------------------------------------------+
//|                                            GoldenArtu.mq5 |
//|  GoldenArtu: breakout giornaliero NOSTRO sull'oro (famiglia 2):    |
//|  dopo un giorno COMPRESSO (range di ieri < 0,8 x ATR14) piazza   |
//|  Buy Stop sull'ultimo pivot alto e Sell Stop sull'ultimo pivot   |
//|  basso (forza 3, ultimi 60 giorni), OCO. SL = 1 ATR, TP = 3R.    |
//|  Un solo trade al giorno, uscita a fine giornata (nessuna notte  |
//|  ne weekend). Ora = ORA SERVER. DEMO / tester. Nessuna garanzia. |
//|  v1.01 (30/11/2026): chiusura legata alla sessione del broker    |
//|  v1.02 (01/12/2026): chiusura rigida del VENERDI (no weekend)    |
//|  v1.03 (01/12/2026): venerdi chiusura 20:30 e niente ingressi dopo 19:30 |
//+------------------------------------------------------------------+
#property copyright "Progetto EA Aperture Mercati"
#property version   "1.04"
#property strict

#include <Trade/Trade.mqh>
#include <ABTG/ABTG_StatusPanel.mqh>   // v1.04: specchietto di stato (sola lettura)
input bool InpPanel = true;                    // mostra lo specchietto di stato sul grafico
CTrade gTrade;

//==================== INPUT ====================
input group "=== Regola (valori della cella di riferimento) ==="
input int    InpAtrPeriod     = 14;      // ATR giornaliero (media semplice del true range)
input double InpCompressMax   = 0.8;     // si opera solo se range di ieri < N x ATR (0 = filtro spento)
input int    InpPivotStrength = 3;       // barre per lato del pivot
input int    InpPivotLookback = 60;      // il pivot deve essere stato confermato negli ultimi N giorni
input double InpSlAtr         = 1.0;     // stop = N x ATR (dal prezzo di ingresso reale)
input double InpTpR           = 3.0;     // target = N x stop
input bool   InpAllowLong     = true;
input bool   InpAllowShort    = true;

input group "=== Lotti ==="
input int    InpLotMode       = 0;       // 0 = lotti fissi, 1 = % del capitale rischiata sullo stop (OrderCalcProfit)
input double InpLots          = 0.10;
input double InpRiskPercent   = 0.50;

input group "=== Orari (ORA SERVER) e controlli ==="
input int    InpCloseHour     = 23;      // chiude tutto e cancella gli ordini a questa ora server
input int    InpCloseMin      = 50;
input int    InpCloseBeforeMin= 10;      // chiude almeno N minuti PRIMA della fine della sessione di trading del simbolo (vale il piu presto fra i due orari)
input int    InpFridayCloseHour= 20;     // v1.03: il VENERDI chiude tutto a quest'ora server (mai posizioni nel weekend); -1 = disattivato
input int    InpFridayCloseMin = 30;
input int    InpFridayNoEntryHour= 19;   // v1.03: dal VENERDI a quest'ora server niente nuovi ingressi (si cancellano gli ordini pendenti); -1 = disattivato
input int    InpFridayNoEntryMin = 30;
input int    InpMaxSpreadPts  = 0;       // 0 = nessun limite; solo per gli ingressi a mercato (gap)
input long   InpMagic         = 974311;
input string InpComment       = "GoldenArtu";
input bool   InpVerbose       = true;    // stampa la riga BRKCOMP_DAY ogni giorno (serve al confronto col simulatore)

//==================== STATO ====================
datetime gDay       = 0;      // apertura della barra D1 corrente
bool     gPlaced    = false;  // ordini di oggi gia piazzati (o decisione presa)
bool     gTraded    = false;  // oggi c'e stato un ingresso
bool     gAdjusted  = false;  // SL/TP riallineati al prezzo reale di ingresso
bool     gClosed    = false;  // fine giornata gestita
double   gSlDist    = 0.0;    // distanza SL di oggi (in prezzo)
datetime gNoEntryT=0;   // v1.03: venerdi, ora dopo la quale non si entra piu
datetime gCloseT    = 0;

void Say(const string s){ if(InpVerbose) Print("[GoldenArtu] ",s); }

//==================== UTILITA ====================
double NormP(const double p){ return NormalizeDouble(p,_Digits); }

double NormLots(double v)
  {
   double mn=SymbolInfoDouble(_Symbol,SYMBOL_VOLUME_MIN), mx=SymbolInfoDouble(_Symbol,SYMBOL_VOLUME_MAX), st=SymbolInfoDouble(_Symbol,SYMBOL_VOLUME_STEP);
   if(st<=0) st=0.01;
   v=MathFloor(v/st+1e-9)*st;
   if(v<mn) v=mn;
   if(v>mx) v=mx;
   return NormalizeDouble(v,2);
  }

double CalcLots(const bool isBuy,const double price,const double slDist)
  {
   if(InpLotMode==0) return NormLots(InpLots);
   double eq=AccountInfoDouble(ACCOUNT_EQUITY), risk=eq*InpRiskPercent/100.0, p=0.0;
   double sl=isBuy?price-slDist:price+slDist;
   if(!OrderCalcProfit(isBuy?ORDER_TYPE_BUY:ORDER_TYPE_SELL,_Symbol,1.0,price,sl,p)) return NormLots(InpLots);
   p=MathAbs(p);
   if(p<=0) return NormLots(InpLots);
   return NormLots(risk/p);
  }

bool MyPosition(ulong &ticket,datetime &openT,double &openP,long &type,double &vol)
  {
   for(int i=PositionsTotal()-1;i>=0;i--)
     {
      ulong tk=PositionGetTicket(i);
      if(tk==0) continue;
      if(PositionGetString(POSITION_SYMBOL)!=_Symbol) continue;
      if(PositionGetInteger(POSITION_MAGIC)!=InpMagic) continue;
      ticket=tk; openT=(datetime)PositionGetInteger(POSITION_TIME); openP=PositionGetDouble(POSITION_PRICE_OPEN);
      type=PositionGetInteger(POSITION_TYPE); vol=PositionGetDouble(POSITION_VOLUME);
      return true;
     }
   return false;
  }

// modo: 0 = tutti, 1 = solo dei giorni precedenti (< d0), 2 = solo di oggi (>= d0)
int CountMyPositions(const int mode,const datetime d0)
  {
   int n=0;
   for(int i=PositionsTotal()-1;i>=0;i--)
     {
      ulong tk=PositionGetTicket(i);
      if(tk==0) continue;
      if(PositionGetString(POSITION_SYMBOL)!=_Symbol) continue;
      if(PositionGetInteger(POSITION_MAGIC)!=InpMagic) continue;
      datetime t=(datetime)PositionGetInteger(POSITION_TIME);
      if(mode==1 && t>=d0) continue;
      if(mode==2 && t<d0) continue;
      n++;
     }
   return n;
  }

int CountMyPending(const int mode,const datetime d0)
  {
   int n=0;
   for(int i=OrdersTotal()-1;i>=0;i--)
     {
      ulong tk=OrderGetTicket(i);
      if(tk==0) continue;
      if(OrderGetString(ORDER_SYMBOL)!=_Symbol) continue;
      if(OrderGetInteger(ORDER_MAGIC)!=InpMagic) continue;
      datetime t=(datetime)OrderGetInteger(ORDER_TIME_SETUP);
      if(mode==1 && t>=d0) continue;
      if(mode==2 && t<d0) continue;
      n++;
     }
   return n;
  }

void DeleteMyPending(const int mode,const datetime d0)
  {
   for(int i=OrdersTotal()-1;i>=0;i--)
     {
      ulong tk=OrderGetTicket(i);
      if(tk==0) continue;
      if(OrderGetString(ORDER_SYMBOL)!=_Symbol) continue;
      if(OrderGetInteger(ORDER_MAGIC)!=InpMagic) continue;
      datetime t=(datetime)OrderGetInteger(ORDER_TIME_SETUP);
      if(mode==1 && t>=d0) continue;
      if(mode==2 && t<d0) continue;
      if(!gTrade.OrderDelete(tk)) Say("cancellazione ordine fallita (riprovo), retcode "+IntegerToString((int)gTrade.ResultRetcode()));
     }
  }

void CloseMyPositions(const int mode,const datetime d0)
  {
   for(int i=PositionsTotal()-1;i>=0;i--)
     {
      ulong tk=PositionGetTicket(i);
      if(tk==0) continue;
      if(PositionGetString(POSITION_SYMBOL)!=_Symbol) continue;
      if(PositionGetInteger(POSITION_MAGIC)!=InpMagic) continue;
      datetime t=(datetime)PositionGetInteger(POSITION_TIME);
      if(mode==1 && t>=d0) continue;
      if(mode==2 && t<d0) continue;
      if(!gTrade.PositionClose(tk)) Say("chiusura posizione fallita (riprovo), retcode "+IntegerToString((int)gTrade.ResultRetcode()));
     }
  }

// orario di chiusura di oggi: il piu presto fra InpCloseHour:InpCloseMin e (fine sessione di trading del simbolo - InpCloseBeforeMin)
datetime TodayCloseTime(const datetime d0)
  {
   datetime c=d0+InpCloseHour*3600+InpCloseMin*60;
   MqlDateTime dt; TimeToStruct(d0,dt);
   datetime from,to; int best=-1;
   for(int k=0;k<10;k++)
     {
      if(!SymbolInfoSessionTrade(_Symbol,(ENUM_DAY_OF_WEEK)dt.day_of_week,k,from,to)) break;
      int e=(int)(to-0);            // secondi dalla mezzanotte
      if(e<=0) e=86400;
      if(e>best) best=e;
     }
   if(best>0)
     {
      datetime cs=d0+best-InpCloseBeforeMin*60;
      if(cs<c) c=cs;
     }
   else
     {
      datetime cf=d0+21*3600+50*60;   // sessione non leggibile: prudenza, prima della chiusura invernale e di quella estiva
      if(cf<c) c=cf;
     }
   if(InpFridayCloseHour>=0 && dt.day_of_week==5)
     {
      datetime cfri=d0+InpFridayCloseHour*3600+InpFridayCloseMin*60;
      if(cfri<c) c=cfri;
     }
   return c;
  }

// true se oggi (da d0 in poi) c'e gia stato un ingresso col nostro magic (utile se l'EA riparte a meta giornata)
bool TradedSince(const datetime d0)
  {
   if(!HistorySelect(d0,TimeCurrent()+60)) return false;
   int n=HistoryDealsTotal();
   for(int i=0;i<n;i++)
     {
      ulong tk=HistoryDealGetTicket(i);
      if(tk==0) continue;
      if(HistoryDealGetString(tk,DEAL_SYMBOL)!=_Symbol) continue;
      if(HistoryDealGetInteger(tk,DEAL_MAGIC)!=InpMagic) continue;
      if(HistoryDealGetInteger(tk,DEAL_ENTRY)==DEAL_ENTRY_IN) return true;
     }
   return false;
  }

//==================== NUOVO GIORNO ====================
void NewDay(const datetime d0)
  {
   gDay=d0; gPlaced=false; gTraded=false; gAdjusted=false; gClosed=false; gSlDist=0.0;
   gCloseT=TodayCloseTime(d0);
   gNoEntryT=0;
   { MqlDateTime dn; TimeToStruct(d0,dn);
     if(InpFridayNoEntryHour>=0 && dn.day_of_week==5) gNoEntryT=d0+InpFridayNoEntryHour*3600+InpFridayNoEntryMin*60; }
   { MqlDateTime dd; TimeToStruct(d0,dd); if(dd.day_of_week>=4) Print("GoldenArtu v1.03: chiusura di oggi (server) ",TimeToString(gCloseT,TIME_DATE|TIME_MINUTES)," | stop ingressi ",(gNoEntryT>0?TimeToString(gNoEntryT,TIME_MINUTES):"-")); }
   // residui dei giorni precedenti
   CloseMyPositions(1,d0);
   DeleteMyPending(1,d0);

   MqlDateTime dt; TimeToStruct(d0,dt);
   if(dt.day_of_week<1 || dt.day_of_week>5){ gPlaced=true; return; }

   // se l'EA riparte a meta giornata e c'e gia qualcosa di oggi, non si rifa nulla
   ulong tk; datetime ot; double op; long ty; double vv;
   if(CountMyPositions(2,d0)>0 || CountMyPending(2,d0)>0 || TradedSince(d0))
     { gPlaced=true; gTraded=true; gAdjusted=true; return; }

   int need=InpPivotLookback+InpPivotStrength*2+InpAtrPeriod+5;
   double H[],L[],C[];
   ArraySetAsSeries(H,true); ArraySetAsSeries(L,true); ArraySetAsSeries(C,true);
   if(CopyHigh(_Symbol,PERIOD_D1,1,need,H)<need || CopyLow(_Symbol,PERIOD_D1,1,need,L)<need || CopyClose(_Symbol,PERIOD_D1,1,need,C)<need)
     { Say("storico D1 insufficiente"); gPlaced=true; return; }
   // indice 0 = ieri (ultimo giorno chiuso), 1 = l'altro ieri, ...

   // ATR = media semplice del true range sugli ultimi N giorni chiusi
   double sum=0.0;
   for(int k=0;k<InpAtrPeriod;k++)
     {
      double tr=MathMax(H[k]-L[k],MathMax(MathAbs(H[k]-C[k+1]),MathAbs(L[k]-C[k+1])));
      sum+=tr;
     }
   double atr=sum/InpAtrPeriod, rng=H[0]-L[0];
   bool filt=(InpCompressMax<=0.0) || (rng<InpCompressMax*atr);

   // ultimo pivot confermato (forza S) negli ultimi InpPivotLookback giorni: indice di conferma m=0..lookback-1, pivot a p=m+S
   int S=InpPivotStrength; double hh=0.0, ll=0.0; bool hasH=false, hasL=false;
   for(int m=0;m<InpPivotLookback && !(hasH && hasL);m++)
     {
      int p=m+S;
      if(!hasH)
        {
         bool ok=true;
         for(int q=1;q<=S && ok;q++){ if(!(H[p]>H[p+q]) || !(H[p]>H[p-q])) ok=false; }
         if(ok){ hh=H[p]; hasH=true; }
        }
      if(!hasL)
        {
         bool ok=true;
         for(int q=1;q<=S && ok;q++){ if(!(L[p]<L[p+q]) || !(L[p]<L[p-q])) ok=false; }
         if(ok){ ll=L[p]; hasL=true; }
        }
     }
   if(hasH && hh<=C[0]) hasH=false;   // il livello deve stare sopra la chiusura di ieri
   if(hasL && ll>=C[0]) hasL=false;   // e quello di vendita sotto

   if(InpVerbose)
      PrintFormat("BRKCOMP_DAY;%s;atr=%.3f;rng=%.3f;ratio=%.3f;filtro=%d;hh=%s;ll=%s;chiusuraIeri=%.3f;chiusuraEA=%s",
                  TimeToString(d0,TIME_DATE),atr,rng,(atr>0?rng/atr:0.0),(int)filt,(hasH?DoubleToString(hh,_Digits):"-"),(hasL?DoubleToString(ll,_Digits):"-"),C[0],TimeToString(gCloseT,TIME_MINUTES));

   if(!filt || atr<=0 || (!hasH && !hasL)){ gPlaced=true; return; }
   if(TimeCurrent()>=gCloseT || (gNoEntryT>0 && TimeCurrent()>=gNoEntryT)){ gPlaced=true; return; }

   gSlDist=InpSlAtr*atr;
   double ask=SymbolInfoDouble(_Symbol,SYMBOL_ASK), bid=SymbolInfoDouble(_Symbol,SYMBOL_BID), pt=SymbolInfoDouble(_Symbol,SYMBOL_POINT);
   double stopsLvl=(double)SymbolInfoInteger(_Symbol,SYMBOL_TRADE_STOPS_LEVEL)*pt;
   long spread=SymbolInfoInteger(_Symbol,SYMBOL_SPREAD);

   // ---- rialzo: se il prezzo e gia sopra il livello (gap) ingresso a mercato, altrimenti Buy Stop
   if(hasH && InpAllowLong)
     {
      if(ask>=hh)
        {
         if(InpMaxSpreadPts>0 && spread>InpMaxSpreadPts){ Say("gap: spread troppo largo, salto"); gPlaced=true; return; }
         double lots=CalcLots(true,ask,gSlDist);
         if(gTrade.Buy(lots,_Symbol,0.0,NormP(ask-gSlDist),NormP(ask+InpTpR*gSlDist),InpComment+" Buy")){ gTraded=true; DeleteMyPending(0,d0); Say("ingresso a mercato BUY (gap sopra il livello)"); gPlaced=true; return; }
         Say("BUY a mercato fallito, errore "+IntegerToString(GetLastError()));
        }
      else if(hh-ask>=stopsLvl+pt)
        {
         double lots=CalcLots(true,hh,gSlDist);
         if(!gTrade.BuyStop(lots,NormP(hh),_Symbol,NormP(hh-gSlDist),NormP(hh+InpTpR*gSlDist),ORDER_TIME_GTC,0,InpComment+" Buy"))
            Say("BuyStop fallito, errore "+IntegerToString(GetLastError()));
        }
      else Say("livello di acquisto troppo vicino al prezzo (stops level): lato saltato");
     }
   // ---- ribasso
   if(hasL && InpAllowShort && !gTraded)
     {
      if(bid<=ll)
        {
         if(InpMaxSpreadPts>0 && spread>InpMaxSpreadPts){ Say("gap: spread troppo largo, salto"); gPlaced=true; return; }
         double lots=CalcLots(false,bid,gSlDist);
         if(gTrade.Sell(lots,_Symbol,0.0,NormP(bid+gSlDist),NormP(bid-InpTpR*gSlDist),InpComment+" Sell")){ gTraded=true; DeleteMyPending(0,d0); Say("ingresso a mercato SELL (gap sotto il livello)"); gPlaced=true; return; }
         Say("SELL a mercato fallito, errore "+IntegerToString(GetLastError()));
        }
      else if(bid-ll>=stopsLvl+pt)
        {
         double lots=CalcLots(false,ll,gSlDist);
         if(!gTrade.SellStop(lots,NormP(ll),_Symbol,NormP(ll+gSlDist),NormP(ll-InpTpR*gSlDist),ORDER_TIME_GTC,0,InpComment+" Sell"))
            Say("SellStop fallito, errore "+IntegerToString(GetLastError()));
        }
      else Say("livello di vendita troppo vicino al prezzo (stops level): lato saltato");
     }
   gPlaced=true;
  }

//==================== GESTIONE DURANTE LA GIORNATA ====================
void Manage()
  {
   ulong tk; datetime ot; double op; long ty; double vv;
   bool has=MyPosition(tk,ot,op,ty,vv);
   bool today=(has && ot>=gDay);
   if(today && !gTraded){ gTraded=true; }
   if(today)
     {
      DeleteMyPending(0,gDay);   // OCO: l'altro ordine non serve piu
      if(!gAdjusted && gSlDist>0.0)
        {
         bool buy=(ty==POSITION_TYPE_BUY);
         double sl=NormP(buy?op-gSlDist:op+gSlDist), tp=NormP(buy?op+InpTpR*gSlDist:op-InpTpR*gSlDist);
         double csl=PositionGetDouble(POSITION_SL), ctp=PositionGetDouble(POSITION_TP);
         double pt=SymbolInfoDouble(_Symbol,SYMBOL_POINT);
         if(MathAbs(csl-sl)>pt*0.5 || MathAbs(ctp-tp)>pt*0.5)
           {
            if(gTrade.PositionModify(tk,sl,tp)) Say("SL/TP riallineati al prezzo reale di ingresso");
            else Say("PositionModify fallita, errore "+IntegerToString(GetLastError()));
           }
         gAdjusted=true;
        }
     }
   // v1.03: venerdi, dopo l'ora di stop ingressi non resta nessun ordine pendente (i trade gia aperti restano e si chiudono all'orario del venerdi)
   if(gNoEntryT>0 && TimeCurrent()>=gNoEntryT && CountMyPending(0,gDay)>0) DeleteMyPending(0,gDay);
   // residui dei giorni precedenti (es. chiusura fallita perche il mercato era chiuso): si riprova una volta al minuto
   static datetime lastSweep=0;
   if(TimeCurrent()-lastSweep>=60)
     {
      lastSweep=TimeCurrent();
      if(CountMyPositions(1,gDay)>0) CloseMyPositions(1,gDay);
      if(CountMyPending(1,gDay)>0)   DeleteMyPending(1,gDay);
     }
   // fine giornata: si riprova finche non e tutto chiuso
   if(!gClosed && TimeCurrent()>=gCloseT)
     {
      CloseMyPositions(0,gDay);
      DeleteMyPending(0,gDay);
      if(CountMyPositions(0,gDay)==0 && CountMyPending(0,gDay)==0) gClosed=true;
     }
  }

//==================== EVENTI ====================
int OnInit()
  {
   gTrade.SetExpertMagicNumber(InpMagic);
   gTrade.SetTypeFillingBySymbol(_Symbol);
   gTrade.SetDeviationInPoints(100);
   gDay=0;
   if(InpPanel) SpInit("GoldenArtu","1.04",InpMagic,InpComment,
                       "Breakout compressione oro | "+(InpLotMode==0?("lotti fissi "+DoubleToString(InpLots,2)):("rischio "+DoubleToString(InpRiskPercent,2)+"%")),
                       InpFridayNoEntryHour,InpFridayNoEntryMin,InpFridayCloseHour,InpFridayCloseMin);
   return INIT_SUCCEEDED;
  }

void OnTimer(){ if(InpPanel) SpUpdate(); }

void OnDeinit(const int reason){ SpDeinit(); }

void OnTick()
  {
   datetime d0=iTime(_Symbol,PERIOD_D1,0);
   if(d0==0) return;
   if(d0!=gDay) NewDay(d0);
   Manage();
  }
