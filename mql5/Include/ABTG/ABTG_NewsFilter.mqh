//+------------------------------------------------------------------+
//|                                         ABTG_NewsFilter.mqh      |
//|  v1.00 (09/12/2026) - filtro news CONDIVISO da inserire negli EA |
//|  Legge un CSV di notizie (calendario ForexFactory scaricato da   |
//|  NEWS_FF_AGGIORNA.ps1, oppure l'export storico dal calendario    |
//|  MT5) e dice all'EA se in questo momento NON si deve entrare.    |
//|                                                                  |
//|  Uso nell'EA:                                                    |
//|    #include <ABTG/ABTG_NewsFilter.mqh>                           |
//|    OnInit():   NfInit();                                         |
//|    OnTick():   NfTick(); NfManage(InpMagic);                     |
//|                prima di OGNI nuovo ingresso/ordine pendente:     |
//|                if(NfBlocked()) return;                           |
//|  Con InpNfEnabled=false (default) NON cambia nulla nell'EA.      |
//|  Formato file: Data Ora;Impatto;Valuta;Titolo (riga 1 = testata) |
//|  Orari del file: UTC (InpNfFileTime=0) oppure ora SERVER (=1).   |
//|  NON apre mai ordini: al piu cancella i PROPRI pendenti e (solo  |
//|  se InpNfFlattenMajorMin>0) chiude le PROPRIE posizioni.         |
//+------------------------------------------------------------------+
#ifndef ABTG_NEWSFILTER_MQH
#define ABTG_NEWSFILTER_MQH

input group "=== Filtro news (ABTG_NewsFilter) ==="
input bool   InpNfEnabled          = false;   // true = filtro attivo (false = EA identico a prima)
input string InpNfFile             = "abtg_news_ff_utc.csv"; // cartella Common\Files
input int    InpNfFileTime         = 0;       // orari del file: 0 = UTC, 1 = gia in ora SERVER
input int    InpNfServerMode       = 0;       // conversione UTC->server: 0 = BCM (GMT+1 fisso), 1 = FTMO (GMT+2, +3 con ora legale USA), 2 = fisso (InpNfServerGmt)
input int    InpNfServerGmt        = 1;       // ore rispetto a GMT se InpNfServerMode=2
input int    InpNfMinImpact        = 3;       // 3 = alto, 2 = medio, 1 = basso
input string InpNfCurrencies       = "";      // vuoto = dedotte dal simbolo (XAUUSD->USD, USDJPY->USD,JPY...); oppure es. "USD,EUR"
input int    InpNfBeforeMin        = 30;      // minuti PRIMA della news: niente ingressi
input int    InpNfAfterMin         = 15;      // minuti DOPO la news: niente ingressi
input string InpNfMajorTitles      = "FOMC~Federal Funds~Non-Farm~Nonfarm~CPI~ECB~Main Refinancing~Monetary Policy~Interest Rate~Rate Statement~BOE~BOJ"; // notizie 'maggiori' (parti di titolo separate da ~)
input int    InpNfMajorBeforeMin   = 60;      // finestra piu larga per le maggiori: prima
input int    InpNfMajorAfterMin    = 30;      // ... e dopo
input int    InpNfCancelPending    = 1;       // 1 = nella finestra cancella i PROPRI ordini pendenti (NfManage)
input int    InpNfFlattenMajorMin  = 0;       // >0 = chiude le PROPRIE posizioni N minuti prima di una notizia maggiore (0 = no)
input int    InpNfFailMode         = 0;       // calendario mancante/scaduto: 0 = si opera lo stesso (avviso nel log), 1 = si BLOCCANO i nuovi ingressi (solo fuori dal tester)
input int    InpNfReloadMin        = 30;      // rilegge il file ogni N minuti (solo fuori dal tester)
input bool   InpNfVerbose          = true;    // messaggi nel giornale

struct NfEvent { datetime t; int before; int after; bool major; string title; string ccy; };
NfEvent   g_nf[];
int       g_nfN=0;
bool      g_nfOk=false;
datetime  g_nfLast=0;
int       g_nfMaxBefore=0, g_nfMaxAfter=0;
string    g_nfSym="";
string    g_nfCcyList="";
ulong     g_nfLoadMs=0;
datetime  g_nfLastMan=0;
bool      g_nfWasBlocked=false;

//------------------------------------------------------------------
string NfLower(string s){ StringToLower(s); return s; }
string NfUpper(string s){ StringToUpper(s); return s; }
string NfTrim(string s){ StringTrimLeft(s); StringTrimRight(s); return s; }

datetime NfNthSunday(const int y,const int mo,const int n)
  {
   MqlDateTime d; d.year=y; d.mon=mo; d.day=1; d.hour=0; d.min=0; d.sec=0; d.day_of_week=0; d.day_of_year=0;
   datetime first=StructToTime(d);
   MqlDateTime f; TimeToStruct(first,f);
   int add=(7-f.day_of_week)%7;
   return first+(datetime)((add+7*(n-1))*86400);
  }
bool NfUsDst(const datetime utc)
  {
   MqlDateTime d; TimeToStruct(utc,d);
   datetime a=NfNthSunday(d.year,3,2)+7*3600;   // 2a domenica di marzo, 02:00 EST = 07:00 UTC
   datetime z=NfNthSunday(d.year,11,1)+6*3600;  // 1a domenica di novembre, 02:00 EDT = 06:00 UTC
   return (utc>=a && utc<z);
  }
// secondi da aggiungere all'orario UTC per ottenere l'ora SERVER
int NfServerOffset(const datetime utc)
  {
   if(InpNfServerMode==1) return 7200+(NfUsDst(utc)?3600:0);
   if(InpNfServerMode==2) return InpNfServerGmt*3600;
   return 3600;
  }

// valute dedotte dal simbolo
string NfCurrenciesFor(string sym)
  {
   string s=NfUpper(sym);
   string idxUsd[]={"US30","US100","US500","USTEC","NAS","SPX","U30","NDX","DJ30","US2000","BTC","ETH"};
   string idxEur[]={"GER","DE40","DE30","DAX","D30","EU50","STOXX","FRA40","F40","CAC"};
   string idxGbp[]={"UK100","FTSE"};
   string idxJpy[]={"JP225","225JPY","NIKKEI","NK225"};
   string met[]={"XAU","XAG","XPT","XPD"};
   for(int i=0;i<ArraySize(met);i++) if(StringFind(s,met[i])==0) return "USD";
   for(int i=0;i<ArraySize(idxJpy);i++) if(StringFind(s,idxJpy[i])>=0) return "JPY";
   for(int i=0;i<ArraySize(idxGbp);i++) if(StringFind(s,idxGbp[i])>=0) return "GBP";
   for(int i=0;i<ArraySize(idxEur);i++) if(StringFind(s,idxEur[i])>=0) return "EUR";
   for(int i=0;i<ArraySize(idxUsd);i++) if(StringFind(s,idxUsd[i])>=0) return "USD";
   string ccy[]={"USD","EUR","GBP","JPY","CHF","CAD","AUD","NZD"};
   if(StringLen(s)>=6)
     {
      string a=StringSubstr(s,0,3), b=StringSubstr(s,3,3); string out="";
      for(int i=0;i<ArraySize(ccy);i++){ if(ccy[i]==a) out=a; }
      string o2="";
      for(int i=0;i<ArraySize(ccy);i++){ if(ccy[i]==b) o2=b; }
      if(out!="" && o2!="") return out+","+o2;
      if(out!="") return out;
      if(o2!="") return o2;
     }
   return "USD";
  }

bool NfIsMajor(const string titleLower)
  {
   if(StringLen(InpNfMajorTitles)==0) return false;
   string parts[]; int n=StringSplit(NfLower(InpNfMajorTitles),'~',parts);
   for(int i=0;i<n;i++){ string p=NfTrim(parts[i]); if(StringLen(p)>0 && StringFind(titleLower,p)>=0) return true; }
   return false;
  }

int NfImpactOf(string s)
  {
   s=NfLower(NfTrim(s));
   if(s=="high") return 3;
   if(s=="medium" || s=="moderate") return 2;
   if(s=="low") return 1;
   return 0;
  }

int NfLower2(const datetime x)   // primo indice con t >= x
  {
   int lo=0, hi=g_nfN;
   while(lo<hi){ int m=(lo+hi)/2; if(g_nf[m].t<x) lo=m+1; else hi=m; }
   return lo;
  }

bool NfLoad()
  {
   g_nfN=0; ArrayResize(g_nf,0); g_nfOk=false; g_nfLast=0;
   g_nfMaxBefore=MathMax(InpNfBeforeMin,InpNfMajorBeforeMin);
   g_nfMaxAfter=MathMax(InpNfAfterMin,InpNfMajorAfterMin);
   int h=FileOpen(InpNfFile,FILE_READ|FILE_TXT|FILE_ANSI|FILE_COMMON|FILE_SHARE_READ|FILE_SHARE_WRITE);
   if(h==INVALID_HANDLE){ if(InpNfVerbose) Print("[NF] FILE NEWS NON TROVATO (Common\\Files\\",InpNfFile,"): errore ",GetLastError()); return false; }
   string ccyList=NfUpper(StringLen(InpNfCurrencies)>0 ? InpNfCurrencies : g_nfCcyList);
   NfEvent tmp[]; long keys[]; int n=0;
   while(!FileIsEnding(h))
     {
      string line=FileReadString(h); StringReplace(line,"\r",""); if(StringLen(line)<10) continue;
      string p[]; int np=StringSplit(line,';',p); if(np<3) continue;
      datetime tt=StringToTime(NfTrim(p[0])); if(tt<=0) continue;
      int imp=NfImpactOf(p[1]); if(imp<InpNfMinImpact || imp<=0) continue;
      string c=NfUpper(NfTrim(p[2])); if(StringFind(ccyList,c)<0 || StringLen(c)<3) continue;
      string title=(np>=4)?NfTrim(p[3]):"";
      if(InpNfFileTime==0) tt+=NfServerOffset(tt);
      bool mj=NfIsMajor(NfLower(title));
      ArrayResize(tmp,n+1); ArrayResize(keys,n+1);
      tmp[n].t=tt; tmp[n].major=mj; tmp[n].title=title; tmp[n].ccy=c;
      tmp[n].before=mj?InpNfMajorBeforeMin:InpNfBeforeMin; tmp[n].after=mj?InpNfMajorAfterMin:InpNfAfterMin;
      keys[n]=(long)tt*1000000+n; n++;
     }
   FileClose(h);
   if(n==0){ if(InpNfVerbose) Print("[NF] nessuna notizia utile nel file (valute ",ccyList,", impatto>=",InpNfMinImpact,")"); return false; }
   ArraySort(keys);
   ArrayResize(g_nf,n);
   for(int i=0;i<n;i++){ int idx=(int)(keys[i]%1000000); g_nf[i]=tmp[idx]; }
   g_nfN=n; g_nfLast=g_nf[n-1].t; g_nfOk=true;
   g_nfLoadMs=GetTickCount64();
   if(InpNfVerbose) Print("[NF] caricate ",n," notizie (valute ",ccyList,"; dal ",TimeToString(g_nf[0].t)," al ",TimeToString(g_nfLast)," ora server)");
   return true;
  }

bool NfInit(string symbol="")
  {
   g_nfSym=(StringLen(symbol)>0)?symbol:_Symbol;
   g_nfCcyList=NfCurrenciesFor(g_nfSym);
   g_nfLastMan=0; g_nfWasBlocked=false;
   if(!InpNfEnabled){ if(InpNfVerbose) Print("[NF] filtro news SPENTO (InpNfEnabled=false)"); return true; }
   bool ok=NfLoad();
   if(!(bool)MQLInfoInteger(MQL_TESTER))
     {
      long live=(long)(TimeTradeServer()-TimeGMT());
      long att=NfServerOffset(TimeGMT());
      if(InpNfFileTime==0 && MathAbs(live-att)>1800)
         Print("[NF] ATTENZIONE: offset server misurato ",(int)(live/3600),"h (",(int)live," s), atteso dalla modalita ",InpNfServerMode,": ",(int)(att/3600),"h. Controlla InpNfServerMode.");
     }
   if(InpNfVerbose) Print("[NF] ",NfStatus());
   return ok;
  }

void NfTick()
  {
   if(!InpNfEnabled || (bool)MQLInfoInteger(MQL_TESTER)) return;
   if(GetTickCount64()-g_nfLoadMs >= (ulong)InpNfReloadMin*60000)
     { g_nfLoadMs=GetTickCount64(); NfLoad(); }
  }

// nucleo: c'e una notizia che copre l'istante t? (nessun controllo su InpNfEnabled)
bool NfWindowHit(const datetime t,string &why)
  {
   why="";
   for(int k=NfLower2(t-g_nfMaxAfter*60); k<g_nfN; k++)
     {
      if(g_nf[k].t>t+g_nfMaxBefore*60) break;
      if(t>=g_nf[k].t-g_nf[k].before*60 && t<=g_nf[k].t+g_nf[k].after*60)
        { why=g_nf[k].ccy+" "+g_nf[k].title+" "+TimeToString(g_nf[k].t); return true; }
     }
   return false;
  }
// true se in questo istante NON si devono aprire nuovi ordini
bool NfBlockedEx(datetime t,string &why)
  {
   why="";
   if(!InpNfEnabled) return false;
   if(t==0) t=TimeCurrent();
   bool tester=(bool)MQLInfoInteger(MQL_TESTER);
   if(!g_nfOk){ if(InpNfFailMode==1 && !tester){ why="calendario non caricato"; return true; } return false; }
   if(!tester && InpNfFailMode==1 && g_nfLast<t+86400){ why="calendario scaduto (ultima notizia "+TimeToString(g_nfLast)+")"; return true; }
   return NfWindowHit(t,why);
  }
bool NfBlocked(datetime t=0){ string w; return NfBlockedEx(t,w); }

// minuti alla prossima notizia 'maggiore' (>=0) o -1 se nessuna entro 24 ore
int NfMinutesToNextMajor(datetime t=0)
  {
   if(!InpNfEnabled || !g_nfOk) return -1;
   if(t==0) t=TimeCurrent();
   for(int k=NfLower2(t); k<g_nfN; k++)
     {
      if(g_nf[k].t>t+86400) break;
      if(g_nf[k].major) return (int)((g_nf[k].t-t)/60);
     }
   return -1;
  }

int NfFilling(const string sym)
  {
   int m=(int)SymbolInfoInteger(sym,SYMBOL_FILLING_MODE);
   if((m&SYMBOL_FILLING_FOK)!=0) return ORDER_FILLING_FOK;
   if((m&SYMBOL_FILLING_IOC)!=0) return ORDER_FILLING_IOC;
   return ORDER_FILLING_RETURN;
  }

// da chiamare a ogni tick: cancella i PROPRI pendenti nella finestra, e (opzionale) chiude le PROPRIE posizioni prima di una notizia maggiore
void NfManage(const long magic)
  {
   if(!InpNfEnabled) return;
   datetime now=TimeCurrent();
   if(now-g_nfLastMan<5) return;
   g_nfLastMan=now;
   string why=""; bool bl=NfBlockedEx(now,why);
   if(bl!=g_nfWasBlocked){ g_nfWasBlocked=bl; if(InpNfVerbose) Print(bl?("[NF] BLOCCO ingressi: "+why):"[NF] fine del blocco"); }
   if(bl && InpNfCancelPending==1 && g_nfOk)   // niente cancellazioni se il blocco e solo per calendario mancante
     {
      bool inEvent=false; for(int k=NfLower2(now-g_nfMaxAfter*60); k<g_nfN; k++){ if(g_nf[k].t>now+g_nfMaxBefore*60) break; if(now>=g_nf[k].t-g_nf[k].before*60 && now<=g_nf[k].t+g_nf[k].after*60){ inEvent=true; break; } }
      if(inEvent)
         for(int i=OrdersTotal()-1;i>=0;i--)
           {
            ulong tk=OrderGetTicket(i); if(tk==0) continue;
            if(OrderGetInteger(ORDER_MAGIC)!=magic || OrderGetString(ORDER_SYMBOL)!=g_nfSym) continue;
            ENUM_ORDER_TYPE ot=(ENUM_ORDER_TYPE)OrderGetInteger(ORDER_TYPE);
            if(ot==ORDER_TYPE_BUY || ot==ORDER_TYPE_SELL) continue;
            MqlTradeRequest rq; MqlTradeResult rs; ZeroMemory(rq); ZeroMemory(rs);
            rq.action=TRADE_ACTION_REMOVE; rq.order=tk;
            bool ok=OrderSend(rq,rs);
            if(InpNfVerbose) Print("[NF] cancello pendente #",tk," (",why,"): ",ok?"ok":"ERRORE "+IntegerToString(rs.retcode));
           }
     }
   if(InpNfFlattenMajorMin>0)
     {
      int mm=NfMinutesToNextMajor(now);
      if(mm>=0 && mm<=InpNfFlattenMajorMin)
         for(int i=PositionsTotal()-1;i>=0;i--)
           {
            ulong tk=PositionGetTicket(i); if(tk==0) continue;
            if(PositionGetInteger(POSITION_MAGIC)!=magic || PositionGetString(POSITION_SYMBOL)!=g_nfSym) continue;
            ENUM_POSITION_TYPE pt=(ENUM_POSITION_TYPE)PositionGetInteger(POSITION_TYPE);
            MqlTradeRequest rq; MqlTradeResult rs; ZeroMemory(rq); ZeroMemory(rs);
            rq.action=TRADE_ACTION_DEAL; rq.symbol=g_nfSym; rq.position=tk; rq.volume=PositionGetDouble(POSITION_VOLUME);
            rq.type=(pt==POSITION_TYPE_BUY)?ORDER_TYPE_SELL:ORDER_TYPE_BUY;
            rq.price=(pt==POSITION_TYPE_BUY)?SymbolInfoDouble(g_nfSym,SYMBOL_BID):SymbolInfoDouble(g_nfSym,SYMBOL_ASK);
            rq.deviation=50; rq.magic=magic; rq.type_filling=(ENUM_ORDER_TYPE_FILLING)NfFilling(g_nfSym); rq.comment="NF flatten";
            bool ok=OrderSend(rq,rs);
            if(InpNfVerbose) Print("[NF] chiudo posizione #",tk," tra ",mm," min dalla notizia maggiore: ",ok?"ok":"ERRORE "+IntegerToString(rs.retcode));
           }
     }
  }

string NfStatus()
  {
   if(!InpNfEnabled) return "filtro news SPENTO";
   string s="simbolo "+g_nfSym+" valute "+(StringLen(InpNfCurrencies)>0?InpNfCurrencies:g_nfCcyList)+" | ";
   if(!g_nfOk) return s+"CALENDARIO NON CARICATO ("+InpNfFile+") modo "+(InpNfFailMode==1?"CHIUSO (blocca gli ingressi)":"aperto (opera lo stesso)");
   s+=IntegerToString(g_nfN)+" notizie, ultima "+TimeToString(g_nfLast)+" server";
   if(!(bool)MQLInfoInteger(MQL_TESTER) && g_nfLast<TimeCurrent()+86400) s+=" | CALENDARIO SCADUTO";
   return s;
  }

// autotest: DST USA, conversioni UTC->server e finestre su eventi sintetici (non tocca il file). Ritorna il numero di errori e stampa i dettagli.
int NfSelfTest()
  {
   int err=0; string w;
   // 1) ora legale USA (2026: 8 marzo 07:00 UTC -> 1 novembre 06:00 UTC)
   if(NfUsDst(D'2026.03.08 06:59')){ err++; Print("[NF TEST] DST 08/03 06:59 doveva essere NO"); }
   if(!NfUsDst(D'2026.03.08 07:00')){ err++; Print("[NF TEST] DST 08/03 07:00 doveva essere SI"); }
   if(!NfUsDst(D'2026.11.01 05:59')){ err++; Print("[NF TEST] DST 01/11 05:59 doveva essere SI"); }
   if(NfUsDst(D'2026.11.01 06:00')){ err++; Print("[NF TEST] DST 01/11 06:00 doveva essere NO"); }
   if(NfUsDst(D'2026.12.09 14:30')){ err++; Print("[NF TEST] DST dicembre doveva essere NO"); }
   if(!NfUsDst(D'2026.07.01 14:30')){ err++; Print("[NF TEST] DST luglio doveva essere SI"); }
   // 2) finestre su eventi sintetici: una normale (30/15) e una maggiore (60/30), ai minuti 12:00 e 15:00
   NfEvent sv[]; int svN=g_nfN; bool svOk=g_nfOk; int svB=g_nfMaxBefore, svA=g_nfMaxAfter;
   ArrayResize(sv,g_nfN); for(int i=0;i<g_nfN;i++) sv[i]=g_nf[i];
   ArrayResize(g_nf,2); g_nfN=2; g_nfOk=true; g_nfMaxBefore=MathMax(InpNfBeforeMin,InpNfMajorBeforeMin); g_nfMaxAfter=MathMax(InpNfAfterMin,InpNfMajorAfterMin);
   datetime t0=D'2026.12.09 12:00', t1=D'2026.12.09 15:00';
   g_nf[0].t=t0; g_nf[0].before=InpNfBeforeMin; g_nf[0].after=InpNfAfterMin; g_nf[0].major=false; g_nf[0].title="TEST normale"; g_nf[0].ccy="USD";
   g_nf[1].t=t1; g_nf[1].before=InpNfMajorBeforeMin; g_nf[1].after=InpNfMajorAfterMin; g_nf[1].major=true; g_nf[1].title="TEST maggiore"; g_nf[1].ccy="USD";
   if(NfWindowHit(t0-(InpNfBeforeMin+1)*60,w)){ err++; Print("[NF TEST] prima della finestra normale: blocco inatteso"); }
   if(!NfWindowHit(t0-(InpNfBeforeMin-1)*60,w)){ err++; Print("[NF TEST] dentro la finestra normale (prima): nessun blocco"); }
   if(!NfWindowHit(t0+(InpNfAfterMin-1)*60,w)){ err++; Print("[NF TEST] dentro la finestra normale (dopo): nessun blocco"); }
   if(NfWindowHit(t0+(InpNfAfterMin+1)*60,w)){ err++; Print("[NF TEST] dopo la finestra normale: blocco inatteso"); }
   if(NfWindowHit(t1-(InpNfMajorBeforeMin+1)*60,w)){ err++; Print("[NF TEST] prima della finestra maggiore: blocco inatteso"); }
   if(!NfWindowHit(t1-(InpNfMajorBeforeMin-1)*60,w)){ err++; Print("[NF TEST] dentro la finestra maggiore (prima): nessun blocco"); }
   if(!NfWindowHit(t1+(InpNfMajorAfterMin-1)*60,w)){ err++; Print("[NF TEST] dentro la finestra maggiore (dopo): nessun blocco"); }
   if(NfWindowHit(t1+(InpNfMajorAfterMin+1)*60,w)){ err++; Print("[NF TEST] dopo la finestra maggiore: blocco inatteso"); }
   if(NfWindowHit(D'2026.12.09 13:00',w)){ err++; Print("[NF TEST] tra le due notizie: blocco inatteso"); }
   // 3) valute dedotte dal simbolo
   string sy[]={"XAUUSD","USDJPY","EURUSD","GBPUSD","US30.cash","U30USD","NASUSD_T","GER40.cash","D30EUR","JP225.cash","UK100"};
   string ex[]={"USD","USD,JPY","EUR,USD","GBP,USD","USD","USD","USD","EUR","EUR","JPY","GBP"};
   for(int i=0;i<ArraySize(sy);i++){ string r=NfCurrenciesFor(sy[i]); if(r!=ex[i]){ err++; Print("[NF TEST] valute ",sy[i],": ottenuto ",r," atteso ",ex[i]); } }
   // ripristino
   ArrayResize(g_nf,svN); for(int i=0;i<svN;i++) g_nf[i]=sv[i]; g_nfN=svN; g_nfOk=svOk; g_nfMaxBefore=svB; g_nfMaxAfter=svA;
   Print("[NF TEST] errori: ",err);
   return err;
  }
#endif
