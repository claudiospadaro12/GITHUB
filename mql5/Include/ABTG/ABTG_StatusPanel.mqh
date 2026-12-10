//+------------------------------------------------------------------+
//| ABTG_StatusPanel.mqh  v1.00  (10/12/2026)                        |
//| Specchietto di stato per gli EA NOSTRI: sta in un angolo del     |
//| grafico e dice a colpo d'occhio cosa sta facendo l'EA.           |
//| NON apre, NON modifica e NON chiude ordini: legge soltanto.      |
//|                                                                  |
//| Uso nell'EA:                                                     |
//|   #include <ABTG/ABTG_StatusPanel.mqh>                           |
//|   input bool InpPanel=true;                                      |
//|   OnInit():   if(InpPanel) SpInit("Nome","1.00",InpMagic,        |
//|                  InpComment,"rischio 0,5%",19,30,20,30);         |
//|   OnTimer():  if(InpPanel) SpUpdate();                           |
//|   OnDeinit(): SpDeinit();                                        |
//| Gli ultimi 4 numeri (facoltativi) sono ora:minuto SERVER dello   |
//| stop ingressi e della chiusura del venerdi (-1 = nessuno).       |
//| L'EA puo aggiungere una nota con SpNote("testo").                |
//| Nel tester senza grafico (non visuale) non fa niente.            |
//+------------------------------------------------------------------+
#ifndef ABTG_STATUS_PANEL_MQH
#define ABTG_STATUS_PANEL_MQH

input group "=== Specchietto di stato (ABTG_StatusPanel) ==="
#ifdef SP_AS_INDICATOR
input ENUM_BASE_CORNER InpSpCorner = CORNER_LEFT_LOWER; // angolo del grafico (in basso a sinistra: il pannello di Wim sta in alto)
input int    InpSpX      = 10;      // distanza orizzontale dall'angolo (pixel)
input int    InpSpY      = 40;      // distanza verticale dall'angolo (pixel)
#else
input ENUM_BASE_CORNER InpSpCorner = CORNER_LEFT_UPPER; // angolo del grafico
input int    InpSpX      = 10;      // distanza orizzontale dall'angolo (pixel)
input int    InpSpY      = 28;      // distanza verticale dall'angolo (pixel)
#endif
input int    InpSpFont   = 9;       // dimensione del carattere
input bool   InpSpMinimized = false; // true = parte ridotto (solo titolo e stato)

#define SP_LINES 14

bool     g_spOn      = false;
bool     g_spIndicator = false;   // true se usato da un indicatore (non puo leggere MQL_TRADE_ALLOWED dell'EA)
string   g_spPrefix  = "";
string   g_spName    = "";
string   g_spVer     = "";
string   g_spComment = "";
string   g_spRisk    = "";
long     g_spMagic   = 0;
int      g_spFriNoEntry = -1;   // minuti dalla mezzanotte server
int      g_spFriClose   = -1;
string   g_spNote    = "";
datetime g_spNoteT   = 0;
datetime g_spHistT   = 0;       // ultimo calcolo dello storico
double   g_spTotNet  = 0.0;
int      g_spTotN    = 0;
int      g_spTotWin  = 0;
double   g_spDayNet  = 0.0;
int      g_spDayN    = 0;
int      g_spCharW   = 0;
bool     g_spMin     = false;

//--- la nota dell'EA vale 10 minuti, poi sparisce da sola
void SpNote(const string s){ g_spNote=s; g_spNoteT=TimeCurrent(); }

string SpMoney(const double v,const bool sign=false)
  {
   string s=DoubleToString(MathAbs(v),2);
   // separatore delle migliaia
   int p=StringFind(s,".");
   string ip=StringSubstr(s,0,p), dp=StringSubstr(s,p);
   string out="";
   int n=StringLen(ip);
   for(int i=0;i<n;i++)
     {
      out+=StringSubstr(ip,i,1);
      int rest=n-1-i;
      if(rest>0 && rest%3==0) out+=" ";
     }
   out+=dp;
   if(v<0) out="-"+out; else if(sign) out="+"+out;
   return out;
  }

void SpPutLabel(const int i,const string text,const color clr)
  {
   string nm=g_spPrefix+"L"+IntegerToString(i);
   if(ObjectFind(0,nm)<0) return;
   ObjectSetString(0,nm,OBJPROP_TEXT,text);
   ObjectSetInteger(0,nm,OBJPROP_COLOR,clr);
  }

bool SpMarketOpenNow()
  {
   MqlDateTime d; TimeToStruct(TimeTradeServer(),d);
   long nowSec=(long)(d.hour*3600+d.min*60+d.sec);
   for(int k=0;k<12;k++)
     {
      datetime f=0,t=0;
      if(!SymbolInfoSessionTrade(_Symbol,(ENUM_DAY_OF_WEEK)d.day_of_week,k,f,t)) break;
      long fs=(long)f, ts=(long)t;
      if(ts==0 && fs==0) continue;
      if(ts<=fs) ts+=86400;           // fine = 24:00
      if(nowSec>=fs && nowSec<ts) return true;
     }
   return false;
  }

void SpRecalcHistory()
  {
   g_spTotNet=0; g_spTotN=0; g_spTotWin=0; g_spDayNet=0; g_spDayN=0;
   datetime now=TimeCurrent();
   MqlDateTime d; TimeToStruct(now,d);
   d.hour=0; d.min=0; d.sec=0;
   datetime day0=StructToTime(d);
   if(!HistorySelect(0,now+60)) return;
   int n=HistoryDealsTotal();
   for(int i=0;i<n;i++)
     {
      ulong tk=HistoryDealGetTicket(i);
      if(tk==0) continue;
      if(HistoryDealGetInteger(tk,DEAL_MAGIC)!=g_spMagic) continue;
      long typ=HistoryDealGetInteger(tk,DEAL_TYPE);
      if(typ!=DEAL_TYPE_BUY && typ!=DEAL_TYPE_SELL) continue;
      double net=HistoryDealGetDouble(tk,DEAL_PROFIT)+HistoryDealGetDouble(tk,DEAL_SWAP)
                +HistoryDealGetDouble(tk,DEAL_COMMISSION)+HistoryDealGetDouble(tk,DEAL_FEE);
      long ent=HistoryDealGetInteger(tk,DEAL_ENTRY);
      datetime tm=(datetime)HistoryDealGetInteger(tk,DEAL_TIME);
      g_spTotNet+=net;
      if(tm>=day0) g_spDayNet+=net;
      if(ent==DEAL_ENTRY_OUT || ent==DEAL_ENTRY_OUT_BY || ent==DEAL_ENTRY_INOUT)
        {
         g_spTotN++; if(net>0) g_spTotWin++;
         if(tm>=day0) g_spDayN++;
        }
     }
  }

void SpDeinit()
  {
   if(!g_spOn) return;
   EventKillTimer();
   ObjectsDeleteAll(0,g_spPrefix);
   g_spOn=false;
   ChartRedraw(0);
  }

void SpInit(const string name,const string ver,const long magic,const string comment,const string riskTxt,
            const int friNoEntryH=-1,const int friNoEntryM=0,const int friCloseH=-1,const int friCloseM=0)
  {
   g_spOn=false;
   if(MQLInfoInteger(MQL_TESTER) && !MQLInfoInteger(MQL_VISUAL_MODE)) return;
   g_spName=name; g_spVer=ver; g_spMagic=magic; g_spComment=comment; g_spRisk=riskTxt;
   g_spFriNoEntry=(friNoEntryH>=0 ? friNoEntryH*60+friNoEntryM : -1);
   g_spFriClose  =(friCloseH>=0   ? friCloseH*60+friCloseM     : -1);
   g_spPrefix="ABTGSP_"+IntegerToString(magic)+"_";
   g_spMin=InpSpMinimized;
   ObjectsDeleteAll(0,g_spPrefix);
   int fs=InpSpFont; if(fs<7) fs=7;
   int lh=fs+7;
   int w=(int)MathRound(fs*42.0)+20;       // larghezza in pixel
   int h=SP_LINES*lh+12;
   string bg=g_spPrefix+"BG";
   ObjectCreate(0,bg,OBJ_RECTANGLE_LABEL,0,0,0);
   ObjectSetInteger(0,bg,OBJPROP_CORNER,InpSpCorner);
   ObjectSetInteger(0,bg,OBJPROP_XDISTANCE,InpSpX);
   ObjectSetInteger(0,bg,OBJPROP_YDISTANCE,InpSpY);
   ObjectSetInteger(0,bg,OBJPROP_XSIZE,w);
   ObjectSetInteger(0,bg,OBJPROP_YSIZE,h);
   ObjectSetInteger(0,bg,OBJPROP_BGCOLOR,C'14,20,32');
   ObjectSetInteger(0,bg,OBJPROP_BORDER_TYPE,BORDER_FLAT);
   ObjectSetInteger(0,bg,OBJPROP_COLOR,C'60,90,130');
   ObjectSetInteger(0,bg,OBJPROP_BACK,false);
   ObjectSetInteger(0,bg,OBJPROP_SELECTABLE,false);
   ObjectSetInteger(0,bg,OBJPROP_HIDDEN,true);
   // ancoraggio delle righe: per gli angoli in basso/destra si usa lo stesso angolo
   for(int i=0;i<SP_LINES;i++)
     {
      string nm=g_spPrefix+"L"+IntegerToString(i);
      ObjectCreate(0,nm,OBJ_LABEL,0,0,0);
      ObjectSetInteger(0,nm,OBJPROP_CORNER,InpSpCorner);
      bool right=(InpSpCorner==CORNER_RIGHT_UPPER || InpSpCorner==CORNER_RIGHT_LOWER);
      bool lower=(InpSpCorner==CORNER_LEFT_LOWER  || InpSpCorner==CORNER_RIGHT_LOWER);
      ENUM_ANCHOR_POINT anc=ANCHOR_LEFT_UPPER;
      if(right && lower) anc=ANCHOR_RIGHT_LOWER; else if(right) anc=ANCHOR_RIGHT_UPPER; else if(lower) anc=ANCHOR_LEFT_LOWER;
      ObjectSetInteger(0,nm,OBJPROP_ANCHOR,anc);
      int dx=InpSpX+8;
      int dy= lower ? (InpSpY+6+(SP_LINES-1-i)*lh) : (InpSpY+6+i*lh);
      ObjectSetInteger(0,nm,OBJPROP_XDISTANCE,dx);
      ObjectSetInteger(0,nm,OBJPROP_YDISTANCE,dy);
      ObjectSetString(0,nm,OBJPROP_FONT,"Consolas");
      ObjectSetInteger(0,nm,OBJPROP_FONTSIZE,fs);
      ObjectSetInteger(0,nm,OBJPROP_COLOR,clrSilver);
      ObjectSetInteger(0,nm,OBJPROP_BACK,false);
      ObjectSetInteger(0,nm,OBJPROP_SELECTABLE,false);
      ObjectSetInteger(0,nm,OBJPROP_HIDDEN,true);
      ObjectSetString(0,nm,OBJPROP_TEXT," ");
     }
   g_spOn=true;
   g_spHistT=0;
   EventSetTimer(1);
   SpUpdate();
  }

void SpUpdate()
  {
   if(!g_spOn) return;
   datetime now=TimeCurrent();
   if(g_spHistT==0 || now-g_spHistT>=30){ SpRecalcHistory(); g_spHistT=now; }

   // posizioni e ordini di QUESTO set (magic)
   int np=0; double fl=0; string pd=""; string slp="";
   for(int i=PositionsTotal()-1;i>=0;i--)
     {
      ulong tk=PositionGetTicket(i);
      if(tk==0) continue;
      if(PositionGetInteger(POSITION_MAGIC)!=g_spMagic) continue;
      np++;
      fl+=PositionGetDouble(POSITION_PROFIT)+PositionGetDouble(POSITION_SWAP);
      if(np==1)
        {
         string sy=PositionGetString(POSITION_SYMBOL);
         int dg=(int)SymbolInfoInteger(sy,SYMBOL_DIGITS);
         bool buy=(PositionGetInteger(POSITION_TYPE)==POSITION_TYPE_BUY);
         pd=(buy?"BUY ":"SELL ")+DoubleToString(PositionGetDouble(POSITION_VOLUME),2)+" @ "+DoubleToString(PositionGetDouble(POSITION_PRICE_OPEN),dg);
         double sl=PositionGetDouble(POSITION_SL), tp=PositionGetDouble(POSITION_TP);
         slp="SL "+(sl>0?DoubleToString(sl,dg):"--")+"   TP "+(tp>0?DoubleToString(tp,dg):"--");
        }
     }
   int nord=0; string od="";
   for(int i=OrdersTotal()-1;i>=0;i--)
     {
      ulong tk=OrderGetTicket(i);
      if(tk==0) continue;
      if(OrderGetInteger(ORDER_MAGIC)!=g_spMagic) continue;
      nord++;
      if(nord==1)
        {
         string sy=OrderGetString(ORDER_SYMBOL);
         int dg=(int)SymbolInfoInteger(sy,SYMBOL_DIGITS);
         long ty=OrderGetInteger(ORDER_TYPE);
         string tn=(ty==ORDER_TYPE_BUY_STOP?"BUY STOP":ty==ORDER_TYPE_SELL_STOP?"SELL STOP":ty==ORDER_TYPE_BUY_LIMIT?"BUY LIMIT":ty==ORDER_TYPE_SELL_LIMIT?"SELL LIMIT":"ORDINE");
         od=tn+" "+DoubleToString(OrderGetDouble(ORDER_VOLUME_CURRENT),2)+" @ "+DoubleToString(OrderGetDouble(ORDER_PRICE_OPEN),dg);
        }
     }

   // stato
   MqlDateTime d; TimeToStruct(TimeTradeServer(),d);
   int minNow=d.hour*60+d.min;
   string stato="ATTIVO: aspetta il segnale"; color cs=clrLime;
   if(!TerminalInfoInteger(TERMINAL_TRADE_ALLOWED)){ stato="ALGO TRADING SPENTO (terminale)"; cs=clrRed; }
   else if((!g_spIndicator && !MQLInfoInteger(MQL_TRADE_ALLOWED)) || !AccountInfoInteger(ACCOUNT_TRADE_EXPERT)){ stato="TRADING NON CONSENTITO ALL'EA"; cs=clrRed; }
   else if(SymbolInfoInteger(_Symbol,SYMBOL_TRADE_MODE)!=SYMBOL_TRADE_MODE_FULL && np==0 && nord==0){ stato="SIMBOLO NON OPERATIVO"; cs=clrOrangeRed; }
   else if(d.day_of_week==5 && g_spFriClose>=0 && minNow>=g_spFriClose){ stato="VENERDI: CHIUSO, niente weekend"; cs=clrOrange; }
   else if(d.day_of_week==5 && g_spFriNoEntry>=0 && minNow>=g_spFriNoEntry){ stato="VENERDI: STOP INGRESSI"; cs=clrOrange; }
   else if(!SpMarketOpenNow()){ stato="MERCATO CHIUSO"; cs=clrGray; }
   else if(np>0){ stato="IN POSIZIONE"; cs=clrDeepSkyBlue; }
   else if(nord>0){ stato="ORDINI PENDENTI IN ATTESA"; cs=clrGold; }

   string fri="";
   if(g_spFriNoEntry>=0 || g_spFriClose>=0)
     {
      fri="Venerdi:";
      if(g_spFriNoEntry>=0) fri+=" stop ingressi "+StringFormat("%02d:%02d",g_spFriNoEntry/60,g_spFriNoEntry%60);
      if(g_spFriClose>=0)   fri+=" chiude "+StringFormat("%02d:%02d",g_spFriClose/60,g_spFriClose%60);
      fri+=" (server)";
     }

   string note="";
   if(g_spNote!="" && now-g_spNoteT<600) note="Nota: "+g_spNote;

   double bal=AccountInfoDouble(ACCOUNT_BALANCE), eq=AccountInfoDouble(ACCOUNT_EQUITY);
   long spr=SymbolInfoInteger(_Symbol,SYMBOL_SPREAD);
   string win=(g_spTotN>0 ? DoubleToString(100.0*g_spTotWin/g_spTotN,0)+"%" : "--");

   color cT=C'120,200,255', cB=clrSilver, cD=C'150,160,175';
   color cPl=(fl>=0?clrLime:clrTomato);
   color cDay=(g_spDayNet>=0?clrLime:clrTomato);
   color cTot=(g_spTotNet>=0?clrLime:clrTomato);

   SpPutLabel(0,g_spName+" v"+g_spVer+"  [ABTG]"+(g_spMin?"   (ridotto)":""),cT);
   SpPutLabel(1,"STATO: "+stato,cs);
   if(g_spMin)
     {
      for(int i=2;i<SP_LINES;i++) SpPutLabel(i," ",cB);
      ChartRedraw(0); return;
     }
   SpPutLabel(2,note!="" ? note : " ",clrGold);
   SpPutLabel(3,"Set: "+g_spComment+"   Magic "+IntegerToString(g_spMagic),cB);
   SpPutLabel(4,_Symbol+" "+StringSubstr(EnumToString((ENUM_TIMEFRAMES)_Period),7)+"   Spread "+IntegerToString((int)spr)+" pt",cB);
   SpPutLabel(5,g_spRisk,cD);
   SpPutLabel(6,"Saldo "+SpMoney(bal)+"   Equity "+SpMoney(eq),cB);
   SpPutLabel(7,np>0 ? "Posizione: "+pd+(np>1?"  (+"+IntegerToString(np-1)+")":"") : "Posizione: nessuna",np>0?clrWhite:cD);
   SpPutLabel(8,np>0 ? slp+"   P/L aperto "+SpMoney(fl,true) : " ",np>0?cPl:cD);
   SpPutLabel(9,nord>0 ? "Pendenti: "+IntegerToString(nord)+"  ("+od+")" : "Pendenti: nessuno",nord>0?clrGold:cD);
   SpPutLabel(10,"Oggi: "+IntegerToString(g_spDayN)+" chiuse   "+SpMoney(g_spDayNet,true),cDay);
   SpPutLabel(11,"Totale: "+IntegerToString(g_spTotN)+" op, vincenti "+win+"   "+SpMoney(g_spTotNet,true),cTot);
   SpPutLabel(12,fri!="" ? fri : " ",cD);
   SpPutLabel(13,"Ora server "+TimeToString(TimeTradeServer(),TIME_SECONDS),cD);
   ChartRedraw(0);
  }

#endif
