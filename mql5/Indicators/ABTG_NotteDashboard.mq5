//+------------------------------------------------------------------+
//|                                       ABTG_NotteDashboard.mq5    |
//|  Dashboard di SOLA LETTURA (stessa impostazione di               |
//|  ABTG_EMA200_Dashboard): per ogni simbolo elencato mostra il MAX |
//|  e il MIN della NOTTE (box del corso MAX-MIN, default 00:00-     |
//|  05:59 ora ITALIANA, convertito da solo in ora server), i PUNTI  |
//|  che mancano perche' il prezzo tocchi la linea, e per ogni TF    |
//|  (M5, M15, H1, H4) se la linea e' stata TOCCATA oggi (T) o se una|
//|  candela di quel TF ha CHIUSO oltre la linea (C).                |
//|                                                                  |
//|  CLIC sulla casella di un TF = PIANO d'ordine "da strategia":    |
//|  BUY STOP sopra il MAX e SELL STOP sotto il MIN (+10 punti),     |
//|  SL 30 (oppure estremo opposto del box), TP 30 / 87 / 113,       |
//|  lotti al rischio scelto da Claudio. Regole del PDF MAX-MIN ABTG.|
//|  Solo CALCOLO: gli ordini li piazza Claudio.                     |
//|                                                                  |
//|  ATTENZIONE: la strategia NON e' validata. Misurata il 07/12:    |
//|  DAX 0/16, oro 0/8, GBPUSD 0/8, indici USA 0/42 celle (nessun    |
//|  set passa i cancelli); le parti discrezionali del corso         |
//|  (correlazioni, livelli del giorno prima, volumi) non sono qui.  |
//|  E' uno strumento per ALLENAMENTO e DIARIO, non una promessa.    |
//|                                                                  |
//|  Unita' di misura "punto": forex = 1 pip; indici e metalli = 1,0 |
//|  di prezzo. Le distanze del piano (10/30/87/113) sono "punti     |
//|  equivalenti a 12.000" (prezzo/12000) per indici e metalli, pip  |
//|  veri sul forex: come il simulatore usato per i test.            |
//|                                                                  |
//|  Segno nelle colonne >MAX e >MIN: + = MANCANO N punti,           |
//|  - = il prezzo e' gia' OLTRE la linea di N punti.                |
//|                                                                  |
//|  NON apre, NON modifica, NON chiude ordini. Non e' un EA.        |
//|  Unico effetto sul terminale: SymbolSelect() sui simboli lista.  |
//|  Il clic sul simbolo cambia grafico SOLO se sul grafico non gira |
//|  un EA (altrimenti lo dice nel Journal).                         |
//|                                                                  |
//|  v1.00 - NON compilato da chi l'ha scritto: se MetaEditor dice   |
//|  errori, mandare lo screenshot.                                  |
//+------------------------------------------------------------------+
#property copyright "ABTG - progetto Claudio"
#property version   "1.00"
#property strict
#property indicator_chart_window
#property indicator_buffers 0
#property indicator_plots   0

enum ENUM_SRV
  {
   SRV_BCM    = 0,   // BCM: server GMT+1 fisso (ora italiana - 1 h in ora legale)
   SRV_FTMO   = 1,   // FTMO: server = ora italiana + 1 h
   SRV_CUSTOM = 2    // Altro: server = ora italiana + scarto a mano
  };

enum ENUM_SLMODE
  {
   SL_FISSO  = 0,    // SL fisso (30 punti dall'ingresso)
   SL_OPPOSTO = 1    // SL all'estremo opposto del box
  };

input bool            InpForex        = true;      // Mostra FOREX
input string          InpSymForex     = "EURUSD,GBPUSD,AUDUSD,NZDUSD,USDCAD,USDCHF,USDJPY,EURGBP,EURAUD,EURNZD,EURCAD,EURCHF,EURJPY,GBPAUD,GBPNZD,GBPCAD,GBPCHF,GBPJPY,AUDNZD,AUDCAD,AUDCHF,AUDJPY,NZDCAD,NZDCHF,NZDJPY,CADCHF,CADJPY,CHFJPY"; // Lista forex: tutti i 28 cross (virgola)
input bool            InpIndici       = true;      // Mostra INDICI
input string          InpSymIndici    = "D30EUR,F40EUR,U30USD,NASUSD,SPXUSD,200AUD,225JPY"; // Lista indici (nomi BCM)
input bool            InpMetalli      = true;      // Mostra METALLI
input string          InpSymMetalli   = "XAUUSD,XAGUSD"; // Lista metalli
input string          InpSuffix       = "";        // Suffisso broker (se serve)
input string          InpSymUS        = "U30USD,NASUSD,SPXUSD"; // Indici USA (finestra 15:30-17:00 IT)
input ENUM_SRV        InpServerKind   = SRV_BCM;   // Server del terminale
input int             InpCustomShiftH = 0;         // Solo se "Altro": server = IT + N ore
input int             InpBoxStartIT   = 0;         // Box: inizio (ora italiana)
input int             InpBoxEndIT     = 6;         // Box: fine, ESCLUSA (6 = fino alle 05:59)
input int             InpMinBars      = 12;        // Barre M5 minime per fidarsi del box
input bool            InpTfM5         = true;      // Colonna M5
input bool            InpTfM15        = true;      // Colonna M15
input bool            InpTfH1         = true;      // Colonna H1
input bool            InpTfH4         = true;      // Colonna H4
input int             InpAtrPeriod    = 14;        // Periodo ATR (H1) per i colori
input double          InpNearAtr      = 1.00;      // "Vicino": distanza <= N ATR H1 (giallo)
input double          InpHotAtr       = 0.30;      // "Vicinissimo": <= N ATR H1 (arancione)
input int             InpRefreshSec   = 3;         // Aggiornamento (secondi)
input bool            InpClickSymbol  = true;      // Clic sul simbolo = cambia grafico
input bool            InpDrawLines    = true;      // Linee MAX/MIN sul grafico del simbolo corrente
input bool            InpAlert        = false;     // Avviso Alert al primo tocco / vicinissimo
input bool            InpPush         = false;     // Avviso push al telefono (serve MetaQuotes ID)
input int             InpX            = 10;        // Posizione X
input int             InpY            = 20;        // Posizione Y
input int             InpFontSize     = 9;         // Dimensione carattere
input bool            InpPiano        = true;      // Clic su una casella TF = piano d'ordine
input double          InpRiskPct      = 1.0;       // Piano: rischio % del saldo (scelta di Claudio), su UN lato
input double          InpBufferPts    = 10.0;      // Piano: distanza dell'ordine dal box (punti equivalenti)
input ENUM_SLMODE     InpSlMode       = SL_FISSO;  // Piano: tipo di stop
input double          InpSlPts        = 30.0;      // Piano: SL fisso (punti equivalenti)
input double          InpTp1Pts       = 30.0;      // Piano: 1o target (R/R 1:1 con SL 30)
input double          InpTp2Pts       = 87.0;      // Piano: 2o target (50% volatilita)
input double          InpTp3Pts       = 113.0;     // Piano: 3o target (EMA 200 nel corso: qui fisso)
input int             InpOrdersAtMin  = 59;        // Piano: ordini alle 08:59 IT (minuto)

#define PFX "ABTGN_"

int             gNT = 0;
ENUM_TIMEFRAMES gTf[];
string          gTfName[];
string          gSym[];
int             gN = 0;
int             gIdx[];

double   gMax[], gMin[];
datetime gSta[], gEnd[], gKey[];
bool     gOk[], gForm[];
datetime gTMax[], gTMin[];       // primo tocco (M5) dopo la fine del box
double   gAtr[];
double   gToMax[], gToMin[];     // punti che mancano (+) o oltre (-)
datetime gCMax[], gCMin[];       // [s*gNT+t] prima chiusura oltre la linea sul TF
bool     gSeen[], gAlTouch[], gAlHot[];
int      gHAtr[];

int    gRowH = 0, gColSym = 0, gColNum = 0, gColW = 0;
int    gSelS = -1, gSelT = -1;
bool   gPlanDrawn = false;
bool   gLotSrcLogged = false;
bool   gLotTvRaw = false;
double gLotPtVal = 0.0;
datetime gLastBoxCalc = 0;

//+------------------------------------------------------------------+
void Lbl(const string name, const int x, const int y, const string txt, const color c)
  {
   if(ObjectFind(0, name) < 0)
     {
      ObjectCreate(0, name, OBJ_LABEL, 0, 0, 0);
      ObjectSetInteger(0, name, OBJPROP_CORNER, CORNER_LEFT_UPPER);
      ObjectSetInteger(0, name, OBJPROP_ANCHOR, ANCHOR_LEFT_UPPER);
      ObjectSetInteger(0, name, OBJPROP_SELECTABLE, false);
      ObjectSetInteger(0, name, OBJPROP_HIDDEN, true);
      ObjectSetInteger(0, name, OBJPROP_ZORDER, 10);
      ObjectSetString(0, name, OBJPROP_FONT, "Consolas");
      ObjectSetInteger(0, name, OBJPROP_FONTSIZE, InpFontSize);
     }
   ObjectSetInteger(0, name, OBJPROP_XDISTANCE, x);
   ObjectSetInteger(0, name, OBJPROP_YDISTANCE, y);
   ObjectSetString(0, name, OBJPROP_TEXT, txt);
   ObjectSetInteger(0, name, OBJPROP_COLOR, c);
  }

//+------------------------------------------------------------------+
//| Ultima domenica del mese alle 00:00 UTC (marzo e ottobre: 31 gg) |
//+------------------------------------------------------------------+
datetime LastSunday(const int year, const int month)
  {
   MqlDateTime d;
   d.year = year;
   d.mon = month;
   d.day = 31;
   d.hour = 0;
   d.min = 0;
   d.sec = 0;
   datetime t = StructToTime(d);
   TimeToStruct(t, d);
   return t - (datetime)(d.day_of_week * 86400);
  }

//+------------------------------------------------------------------+
//| Ora legale italiana (UE): dall'ultima domenica di marzo 01:00 UTC|
//| all'ultima domenica di ottobre 01:00 UTC                          |
//+------------------------------------------------------------------+
bool ItDstUtc(const datetime utc)
  {
   MqlDateTime d;
   TimeToStruct(utc, d);
   datetime a = LastSunday(d.year, 3) + 3600;
   datetime b = LastSunday(d.year, 10) + 3600;
   return (utc >= a && utc < b);
  }

//+------------------------------------------------------------------+
//| Secondi da AGGIUNGERE a un orario "italiano" per avere l'orario  |
//| del server del terminale (nella data dell'orario dato).          |
//|  BCM   : server = UTC+1 fisso -> in ora legale IT (UTC+2) -1 h,  |
//|          in ora solare 0.                                        |
//|  FTMO  : server = IT + 1 h.                                      |
//|  Altro : server = IT + scarto a mano.                            |
//| Vicino al cambio d'ora (la domenica alle 01:00 UTC) puo' essere  |
//| sbagliata di un'ora: il box di quella notte va guardato a mano.  |
//+------------------------------------------------------------------+
int ItShiftSec(const datetime itLocal)
  {
   if(InpServerKind == SRV_FTMO)
      return 3600;
   if(InpServerKind == SRV_CUSTOM)
      return InpCustomShiftH * 3600;
   if(ItDstUtc(itLocal - 3600))             // ora legale italiana: il server BCM e' 1 ora INDIETRO
      return -3600;
   return 0;
  }

//+------------------------------------------------------------------+
bool IsForex(const string sym)
  {
   string valute = ",AUD,CAD,CHF,CNH,CNY,CZK,DKK,EUR,GBP,HKD,HUF,ILS,INR,JPY,MXN,NOK,NZD,PLN,RUB,SEK,SGD,THB,TRY,USD,ZAR,";
   string b = SymbolInfoString(sym, SYMBOL_CURRENCY_BASE);
   string p = SymbolInfoString(sym, SYMBOL_CURRENCY_PROFIT);
   StringToUpper(b);
   StringToUpper(p);
   if(StringLen(b) != 3 || StringLen(p) != 3 || b == p)
      return false;
   return (StringFind(valute, "," + b + ",") >= 0 && StringFind(valute, "," + p + ",") >= 0);
  }

double PipSize(const string sym)
  {
   double pt = SymbolInfoDouble(sym, SYMBOL_POINT);
   if(pt <= 0.0)
      return 0.0;
   if(IsForex(sym))
     {
      int dg = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
      return (dg == 3 || dg == 5) ? pt * 10.0 : pt;
     }
   return 1.0;
  }

//+------------------------------------------------------------------+
//| 1 "punto equivalente" del piano in prezzo: forex = 1 pip;        |
//| indici e metalli = prezzo / 12000 (come il simulatore dei test). |
//+------------------------------------------------------------------+
double PlanUnit(const string sym, const double px)
  {
   if(IsForex(sym))
      return PipSize(sym);
   return px / 12000.0;
  }

bool IsUS(const string sym)
  {
   string parts[];
   int n = StringSplit(InpSymUS, ',', parts);
   for(int i = 0; i < n; i++)
     {
      string p = parts[i];
      StringTrimLeft(p);
      StringTrimRight(p);
      if(StringLen(p) > 0 && StringFind(sym, p) == 0)
         return true;
     }
   return false;
  }

string PtsText(const string sym, const double v)
  {
   if(v == EMPTY_VALUE)
      return "n/d";
   if(IsForex(sym))
      return StringFormat("%+.1fp", v);
   int dg = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
   if(dg >= 3)
      return StringFormat("%+.2fpt", v);
   return StringFormat("%+.1fpt", v);
  }

string Hm(const datetime t)
  {
   return TimeToString(t, TIME_MINUTES);
  }

//+------------------------------------------------------------------+
//| Box della notte per il simbolo s: ultimo completato (o quello in  |
//| formazione se adesso e' dentro la finestra di oggi).              |
//+------------------------------------------------------------------+
void ComputeBox(const int s)
  {
   gOk[s] = false;
   gForm[s] = false;
   datetime now = TimeTradeServer();
   if(now <= 0)
      now = TimeCurrent();
   datetime d0 = now - (now % 86400);
   for(int k = 0; k < 8; k++)
     {
      datetime d = d0 - (datetime)(k * 86400);
      MqlDateTime md;
      TimeToStruct(d, md);
      if(md.day_of_week == 0 || md.day_of_week == 6)
         continue;
      datetime endL = d + (datetime)(InpBoxEndIT * 3600);
      datetime staL = d + (datetime)(InpBoxStartIT * 3600);
      int sh = ItShiftSec(endL);
      datetime endS = endL + sh;
      datetime staS = staL + sh;
      if(staS > now)
         continue;                         // box di un giorno che non e' ancora iniziato
      bool forming = (endS > now);
      datetime stopT = forming ? now : endS - 1;
      MqlRates r[];
      int n = CopyRates(gSym[s], PERIOD_M5, staS, stopT, r);
      if(n < InpMinBars)
         continue;
      double hi = r[0].high, lo = r[0].low;
      for(int i = 1; i < n; i++)
        {
         if(r[i].high > hi)
            hi = r[i].high;
         if(r[i].low < lo)
            lo = r[i].low;
        }
      gMax[s] = hi;
      gMin[s] = lo;
      gSta[s] = staS;
      gEnd[s] = endS;
      gOk[s]  = true;
      gForm[s] = forming;
      return;
     }
  }

//+------------------------------------------------------------------+
//| Tocchi (M5) e chiusure oltre la linea per TF, dopo la fine del    |
//| box. Nessun tocco finche' il box e' in formazione.                |
//+------------------------------------------------------------------+
void Touches(const int s)
  {
   gTMax[s] = 0;
   gTMin[s] = 0;
   for(int t = 0; t < gNT; t++)
     {
      gCMax[s * gNT + t] = 0;
      gCMin[s * gNT + t] = 0;
     }
   if(!gOk[s] || gForm[s])
      return;
   datetime now = TimeTradeServer();
   if(now <= 0)
      now = TimeCurrent();
   MqlRates r[];
   int n = CopyRates(gSym[s], PERIOD_M5, gEnd[s], now, r);
   for(int i = 0; i < n; i++)
     {
      if(gTMax[s] == 0 && r[i].high >= gMax[s])
         gTMax[s] = r[i].time;
      if(gTMin[s] == 0 && r[i].low <= gMin[s])
         gTMin[s] = r[i].time;
      if(gTMax[s] != 0 && gTMin[s] != 0)
         break;
     }
   for(int t = 0; t < gNT; t++)
     {
      MqlRates q[];
      int m = CopyRates(gSym[s], gTf[t], gEnd[s], now, q);
      int sec = PeriodSeconds(gTf[t]);
      for(int i = 0; i < m; i++)
        {
         if(q[i].time + sec > now)
            continue;                       // candela ancora aperta
         if(gCMax[s * gNT + t] == 0 && q[i].close > gMax[s])
            gCMax[s * gNT + t] = q[i].time + sec;
         if(gCMin[s * gNT + t] == 0 && q[i].close < gMin[s])
            gCMin[s * gNT + t] = q[i].time + sec;
        }
     }
  }

//+------------------------------------------------------------------+
void Measure()
  {
   datetime now = TimeCurrent();
   bool recalc = (now - gLastBoxCalc >= 30);
   for(int s = 0; s < gN; s++)
     {
      if(recalc || !gOk[s])
         ComputeBox(s);
      Touches(s);
      gToMax[s] = EMPTY_VALUE;
      gToMin[s] = EMPTY_VALUE;
      gAtr[s]   = 0.0;
      double px = SymbolInfoDouble(gSym[s], SYMBOL_BID);
      double ps = PipSize(gSym[s]);
      if(gOk[s] && px > 0.0 && ps > 0.0)
        {
         gToMax[s] = (gMax[s] - px) / ps;
         gToMin[s] = (px - gMin[s]) / ps;
        }
      if(gHAtr[s] != INVALID_HANDLE && BarsCalculated(gHAtr[s]) >= InpAtrPeriod + 1)
        {
         double a[1];
         if(CopyBuffer(gHAtr[s], 0, 1, 1, a) == 1 && a[0] > 0.0 && a[0] != EMPTY_VALUE)
            gAtr[s] = a[0];
        }
     }
   if(recalc)
      gLastBoxCalc = now;
  }

//+------------------------------------------------------------------+
double KeyOf(const int s)
  {
   if(!gOk[s] || gAtr[s] <= 0.0 || gToMax[s] == EMPTY_VALUE)
      return DBL_MAX;
   double ps = PipSize(gSym[s]);
   if(ps <= 0.0)
      return DBL_MAX;
   return MathMin(MathAbs(gToMax[s]), MathAbs(gToMin[s])) * ps / gAtr[s];
  }

void SortRows()
  {
   for(int i = 0; i < gN; i++)
      gIdx[i] = i;
   for(int i = 1; i < gN; i++)
     {
      int cur = gIdx[i];
      double kc = KeyOf(cur);
      int j = i - 1;
      while(j >= 0 && KeyOf(gIdx[j]) > kc)
        {
         gIdx[j + 1] = gIdx[j];
         j--;
        }
      gIdx[j + 1] = cur;
     }
  }

//+------------------------------------------------------------------+
//| Colore di una distanza (in punti col segno): oltre la linea =     |
//| azzurro, vicinissimo = arancione, vicino = giallo.                |
//+------------------------------------------------------------------+
color ColorDist(const int s, const double pts)
  {
   if(pts == EMPTY_VALUE || !gOk[s])
      return C'110,110,110';
   if(pts <= 0.0)
      return C'90,200,255';
   double ps = PipSize(gSym[s]);
   if(gAtr[s] <= 0.0 || ps <= 0.0)
      return C'190,190,190';
   double a = pts * ps / gAtr[s];
   if(a <= InpHotAtr)
      return C'255,140,0';
   if(a <= InpNearAtr)
      return C'255,220,60';
   return C'190,190,190';
  }

//+------------------------------------------------------------------+
//| Testo e colore della casella di un TF                             |
//+------------------------------------------------------------------+
string TfCell(const int s, const int t, color &col)
  {
   col = C'110,110,110';
   if(!gOk[s])
      return "n/d";
   if(gForm[s])
     {
      col = C'150,150,150';
      return "box in formazione";
     }
   int k = s * gNT + t;
   string a = "";
   string b = "";
   if(gCMax[k] != 0)
      a = "C MAX " + Hm(gCMax[k]);
   else
      if(gTMax[s] != 0)
         a = "T MAX " + Hm(gTMax[s]);
   if(gCMin[k] != 0)
      b = "C MIN " + Hm(gCMin[k]);
   else
      if(gTMin[s] != 0)
         b = "T MIN " + Hm(gTMin[s]);
   if(a == "" && b == "")
      return "-";
   col = (gCMax[k] != 0 || gCMin[k] != 0) ? C'90,200,255' : C'255,220,60';
   if(a != "" && b != "")
      return a + " " + b;
   return a + b;
  }

//+------------------------------------------------------------------+
int OnInit()
  {
   ENUM_TIMEFRAMES allTf[4] = {PERIOD_M5, PERIOD_M15, PERIOD_H1, PERIOD_H4};
   string          allNm[4] = {"M5", "M15", "H1", "H4"};
   bool            allOn[4];
   allOn[0] = InpTfM5;
   allOn[1] = InpTfM15;
   allOn[2] = InpTfH1;
   allOn[3] = InpTfH4;
   gNT = 0;
   ArrayResize(gTf, 0);
   ArrayResize(gTfName, 0);
   for(int i = 0; i < 4; i++)
     {
      if(!allOn[i])
         continue;
      ArrayResize(gTf, gNT + 1);
      ArrayResize(gTfName, gNT + 1);
      gTf[gNT] = allTf[i];
      gTfName[gNT] = allNm[i];
      gNT++;
     }
   if(gNT == 0)
     {
      Print("ABTG_NotteDashboard: nessun TF acceso.");
      return INIT_FAILED;
     }
   if(InpBoxEndIT <= InpBoxStartIT)
     {
      Print("ABTG_NotteDashboard: il box deve stare nello stesso giorno (fine > inizio).");
      return INIT_FAILED;
     }

   string lista = "";
   if(InpForex)
      lista += InpSymForex + ",";
   if(InpIndici)
      lista += InpSymIndici + ",";
   if(InpMetalli)
      lista += InpSymMetalli + ",";
   string parts[];
   int np = StringSplit(lista, ',', parts);
   ArrayResize(gSym, 0);
   gN = 0;
   for(int i = 0; i < np; i++)
     {
      string sy = parts[i];
      StringTrimLeft(sy);
      StringTrimRight(sy);
      if(StringLen(sy) == 0)
         continue;
      sy = sy + InpSuffix;
      bool dup = false;
      for(int q = 0; q < gN; q++)
         if(gSym[q] == sy)
            dup = true;
      if(dup)
         continue;
      if(!SymbolSelect(sy, true))
        {
         Print("ABTG_NotteDashboard: simbolo non trovato sul broker, saltato: ", sy);
         continue;
        }
      ArrayResize(gSym, gN + 1);
      gSym[gN] = sy;
      gN++;
     }
   if(gN == 0)
     {
      Print("ABTG_NotteDashboard: nessun simbolo valido.");
      return INIT_FAILED;
     }

   ArrayResize(gIdx, gN);
   ArrayResize(gMax, gN);
   ArrayResize(gMin, gN);
   ArrayResize(gSta, gN);
   ArrayResize(gEnd, gN);
   ArrayResize(gKey, gN);
   ArrayResize(gOk, gN);
   ArrayResize(gForm, gN);
   ArrayResize(gTMax, gN);
   ArrayResize(gTMin, gN);
   ArrayResize(gAtr, gN);
   ArrayResize(gToMax, gN);
   ArrayResize(gToMin, gN);
   ArrayResize(gSeen, gN);
   ArrayResize(gAlTouch, gN);
   ArrayResize(gAlHot, gN);
   ArrayResize(gHAtr, gN);
   ArrayResize(gCMax, gN * gNT);
   ArrayResize(gCMin, gN * gNT);
   for(int s = 0; s < gN; s++)
     {
      gIdx[s] = s;
      gOk[s] = false;
      gForm[s] = false;
      gKey[s] = 0;
      gSeen[s] = false;
      gAlTouch[s] = false;
      gAlHot[s] = false;
      gHAtr[s] = iATR(gSym[s], PERIOD_H1, InpAtrPeriod);
     }

   gRowH   = InpFontSize * 2 + 4;
   gColSym = 90 + (InpFontSize - 9) * 8;
   gColNum = 80 + (InpFontSize - 9) * 6;
   gColW   = 190 + (InpFontSize - 9) * 12;
   gSelS = -1;
   gSelT = -1;
   gPlanDrawn = false;
   gLotSrcLogged = false;
   gLastBoxCalc = 0;

   ObjectsDeleteAll(0, PFX);
   Measure();
   Refresh();
   EventSetTimer(MathMax(1, InpRefreshSec));
   return INIT_SUCCEEDED;
  }

//+------------------------------------------------------------------+
void OnDeinit(const int reason)
  {
   EventKillTimer();
   for(int s = 0; s < ArraySize(gHAtr); s++)
      if(gHAtr[s] != INVALID_HANDLE)
         IndicatorRelease(gHAtr[s]);
   gSelS = -1;
   gSelT = -1;
   gPlanDrawn = false;
   ObjectsDeleteAll(0, PFX);
   ChartRedraw(0);
  }

int OnCalculate(const int rates_total, const int prev_calculated, const int begin,
                const double &price[])
  {
   return rates_total;
  }

void OnTimer()
  {
   Measure();
   Refresh();
  }

//+------------------------------------------------------------------+
void OnChartEvent(const int id, const long &lparam, const double &dparam, const string &sparam)
  {
   if(id != CHARTEVENT_OBJECT_CLICK)
      return;
   if(InpPiano && StringFind(sparam, PFX + "C_") == 0)
     {
      SelectCell(ObjectGetString(0, sparam, OBJPROP_TOOLTIP));
      return;
     }
   if(!InpClickSymbol)
      return;
   if(StringFind(sparam, PFX + "S_") != 0)
      return;
   string sym = ObjectGetString(0, sparam, OBJPROP_TEXT);
   if(StringLen(sym) == 0 || !SymbolInfoInteger(sym, SYMBOL_EXIST))
      return;
   if(StringLen(ChartGetString(0, CHART_EXPERT_NAME)) > 0)
     {
      Print("ABTG_NotteDashboard: su questo grafico gira un EA: non cambio simbolo. Apri ", sym, " a mano su un grafico vuoto.");
      return;
     }
   ChartSetSymbolPeriod(0, sym, _Period);
  }

//+------------------------------------------------------------------+
void SelectCell(const string tip)
  {
   string p[];
   if(StringSplit(tip, '|', p) != 2)
      return;
   int t = (int)StringToInteger(p[1]);
   int s = -1;
   for(int i = 0; i < gN; i++)
      if(gSym[i] == p[0])
         s = i;
   if(s < 0 || t < 0 || t >= gNT)
      return;
   if(s == gSelS && t == gSelT)
     {
      gSelS = -1;
      gSelT = -1;
     }
   else
     {
      gSelS = s;
      gSelT = t;
     }
   gLotSrcLogged = false;
   Refresh();
  }

//+------------------------------------------------------------------+
//| Lotti, come ABTG_EMA200_Dashboard (OrderCalcProfit se il          |
//| terminale la accetta, altrimenti tick value in perdita)           |
//+------------------------------------------------------------------+
bool CfdOtherCcy(const string sym)
  {
   ENUM_SYMBOL_CALC_MODE cm = (ENUM_SYMBOL_CALC_MODE)SymbolInfoInteger(sym, SYMBOL_TRADE_CALC_MODE);
   if(cm == SYMBOL_CALC_MODE_FOREX || cm == SYMBOL_CALC_MODE_FOREX_NO_LEVERAGE)
      return false;
   string p = SymbolInfoString(sym, SYMBOL_CURRENCY_PROFIT);
   string a = AccountInfoString(ACCOUNT_CURRENCY);
   StringToUpper(p);
   StringToUpper(a);
   return (StringLen(p) > 0 && p != a);
  }

double LotForRisk(const string sym, const bool isLong, const double entry, const double sl,
                  const double riskMoney, double &lossPerLot)
  {
   lossPerLot = 0.0;
   if(riskMoney <= 0.0)
      return 0.0;
   double profit = 0.0;
   bool fromBroker = false;
   if(OrderCalcProfit(isLong ? ORDER_TYPE_BUY : ORDER_TYPE_SELL, sym, 1.0, entry, sl, profit) && profit < 0.0)
     {
      lossPerLot = -profit;
      fromBroker = true;
     }
   if(lossPerLot <= 0.0)
     {
      double tv  = SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_VALUE_LOSS);
      if(tv <= 0.0)
         tv = SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_VALUE);
      double tsz = SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_SIZE);
      if(tv <= 0.0 || tsz <= 0.0)
         return 0.0;
      lossPerLot = MathAbs(entry - sl) / tsz * tv;
      if(CfdOtherCcy(sym))
        {
         gLotTvRaw = true;
         gLotPtVal = tv / tsz;
        }
     }
   if(!gLotSrcLogged)
     {
      Print("ABTG_NotteDashboard: piano ", sym, ": perdita per lotto ", DoubleToString(lossPerLot, 2), " ",
            AccountInfoString(ACCOUNT_CURRENCY), (fromBroker ? " da OrderCalcProfit" : " dal tick value (OrderCalcProfit non disponibile)"));
      gLotSrcLogged = true;
     }
   if(lossPerLot <= 0.0)
      return 0.0;
   double lot  = riskMoney / lossPerLot;
   double step = SymbolInfoDouble(sym, SYMBOL_VOLUME_STEP);
   double mn   = SymbolInfoDouble(sym, SYMBOL_VOLUME_MIN);
   double mx   = SymbolInfoDouble(sym, SYMBOL_VOLUME_MAX);
   if(step > 0.0)
      lot = MathFloor(lot / step + 1e-9) * step;
   if(mx > 0.0 && lot > mx)
      lot = mx;
   if(lot < mn || lot <= 0.0)
      return 0.0;
   return lot;
  }

string LotText(const string sym, const double lot, const double lossPerLot)
  {
   double step = SymbolInfoDouble(sym, SYMBOL_VOLUME_STEP);
   int dec = 2;
   if(step > 0.0)
      dec = (int)MathMin(8.0, MathMax(0.0, MathCeil(-MathLog10(step) - 1e-9)));
   if(lot > 0.0)
      return DoubleToString(lot, dec);
   double mn = SymbolInfoDouble(sym, SYMBOL_VOLUME_MIN);
   if(lossPerLot > 0.0 && mn > 0.0)
      return StringFormat("n/d: il minimo %s rischia %.2f", DoubleToString(mn, dec), mn * lossPerLot);
   return "n/d (perdita per lotto non calcolabile)";
  }

// un terzo del lotto totale, arrotondato PER DIFETTO al passo (0 = sotto il minimo)
double ThirdLot(const string sym, const double lot)
  {
   double step = SymbolInfoDouble(sym, SYMBOL_VOLUME_STEP);
   double mn   = SymbolInfoDouble(sym, SYMBOL_VOLUME_MIN);
   double v = lot / 3.0;
   if(step > 0.0)
      v = MathFloor(v / step + 1e-9) * step;
   if(v < mn || v <= 0.0)
      return 0.0;
   return v;
  }

double NormPx(const string sym, const double price)
  {
   int    dg = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
   double ts = SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_SIZE);
   if(ts <= 0.0)
      return NormalizeDouble(price, dg);
   return NormalizeDouble(MathRound(price / ts) * ts, dg);
  }

// ora italiana -> ora server nella data di oggi (server)
datetime ItToSrv(const int hh, const int mm)
  {
   datetime now = TimeTradeServer();
   if(now <= 0)
      now = TimeCurrent();
   datetime d0 = now - (now % 86400);
   datetime l = d0 + (datetime)(hh * 3600 + mm * 60);
   return l + ItShiftSec(l);
  }

//+------------------------------------------------------------------+
//| Piano d'ordine "da strategia" (regole del PDF MAX-MIN ABTG)       |
//+------------------------------------------------------------------+
void DrawPlan(int xBox, int yTop, const int wMin)
  {
   if(!InpPiano || gSelS < 0 || gSelT < 0)
     {
      if(gPlanDrawn)
        {
         ObjectsDeleteAll(0, PFX + "P_");
         gPlanDrawn = false;
        }
      return;
     }
   int    s   = gSelS;
   string sym = gSym[s];
   int    dg  = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
   string lines[18];
   color  cols[18];
   int    n = 0;

   double px  = SymbolInfoDouble(sym, SYMBOL_BID);
   double ask = SymbolInfoDouble(sym, SYMBOL_ASK);
   if(!gOk[s] || px <= 0.0)
     {
      lines[n] = "PIANO " + sym + " " + gTfName[gSelT] + ": box della notte non pronto (storico M5 non caricato?), riprova tra poco.";
      cols[n++] = C'255,140,0';
     }
   else
     {
      double unit = PlanUnit(sym, px);
      double mx = gMax[s], mn = gMin[s];
      double buf = InpBufferPts * unit;
      double eB = NormPx(sym, mx + buf);
      double eS = NormPx(sym, mn - buf);
      double slB, slS;
      if(InpSlMode == SL_OPPOSTO)
        {
         slB = NormPx(sym, mn);
         slS = NormPx(sym, mx);
        }
      else
        {
         slB = NormPx(sym, eB - InpSlPts * unit);
         slS = NormPx(sym, eS + InpSlPts * unit);
        }
      double tpB[3], tpS[3];
      double tpp[3];
      tpp[0] = InpTp1Pts;
      tpp[1] = InpTp2Pts;
      tpp[2] = InpTp3Pts;
      for(int i = 0; i < 3; i++)
        {
         tpB[i] = NormPx(sym, eB + tpp[i] * unit);
         tpS[i] = NormPx(sym, eS - tpp[i] * unit);
        }
      double bal  = AccountInfoDouble(ACCOUNT_BALANCE);
      double risk = bal * InpRiskPct / 100.0;
      bool us = IsUS(sym);
      int pH = us ? 15 : 9, pM = us ? 30 : 0;       // inizio finestra (IT)
      int qH = us ? 17 : 11, qM = 0;                // fine finestra (IT)

      lines[n] = StringFormat("PIANO MAX-MIN NOTTE %s (casella %s): box %s %02d:00-%02d:59 IT = server %s-%s%s",
                              sym, gTfName[gSelT], TimeToString(gEnd[s], TIME_DATE),
                              InpBoxStartIT, InpBoxEndIT - 1, Hm(gSta[s]), Hm(gEnd[s] - 60),
                              gForm[s] ? "  [IN FORMAZIONE: livelli provvisori]" : "");
      cols[n++] = C'235,235,235';
      lines[n] = StringFormat("MAX %s   MIN %s   ampiezza %s   prezzo ora %s   (1 punto equivalente = %s)",
                              DoubleToString(mx, dg), DoubleToString(mn, dg),
                              PtsText(sym, (mx - mn) / PipSize(sym)), DoubleToString(px, dg),
                              DoubleToString(unit, dg + 1));
      cols[n++] = C'190,190,190';

      string stato;
      color  cst = C'60,220,110';
      if(gForm[s])
        {
         stato = "Box ancora in formazione: gli ordini si piazzano alle 08:59 IT, non adesso.";
         cst = C'255,220,60';
        }
      else
         if(gTMax[s] != 0 || gTMin[s] != 0)
           {
            stato = StringFormat("Il box e' GIA' STATO TOCCATO (%s%s%s): la regola testata piazza gli ordini solo se il prezzo e' ancora dentro il box.",
                                 gTMax[s] != 0 ? "MAX " + Hm(gTMax[s]) : "", (gTMax[s] != 0 && gTMin[s] != 0) ? ", " : "",
                                 gTMin[s] != 0 ? "MIN " + Hm(gTMin[s]) : "");
            cst = C'255,140,0';
           }
         else
            stato = "Prezzo ancora DENTRO il box: ordini piazzabili.";
      lines[n] = stato;
      cols[n++] = cst;

      gLotTvRaw = false;
      gLotPtVal = 0.0;
      for(int side = 0; side < 2; side++)
        {
         bool   buy = (side == 0);
         double e   = buy ? eB : eS;
         double sl  = buy ? slB : slS;
         double rk  = buy ? (e - sl) : (sl - e);
         string nm  = buy ? "BUY STOP " : "SELL STOP";
         color  cc  = buy ? C'60,220,110' : C'255,90,90';
         if(rk <= 0.0)
           {
            lines[n] = nm + ": SL non valido (rischio <= 0), salta.";
            cols[n++] = C'255,140,0';
            continue;
           }
         double lpl = 0.0;
         double lot = LotForRisk(sym, buy, e, sl, risk, lpl);
         double l3  = ThirdLot(sym, lot);
         bool oltre = buy ? (ask > 0.0 && e <= ask) : (px > 0.0 && e >= px);
         string lt  = (lot > 0.0 && l3 > 0.0)
                      ? StringFormat("%s (3 x %s)", LotText(sym, lot, lpl), LotText(sym, l3, lpl))
                      : LotText(sym, lot, lpl) + (lot > 0.0 ? " (troppo piccolo per 3 parti)" : "");
         lines[n] = StringFormat("%s %s  SL %s (%s)  TP1 %s  TP2 %s  TP3 %s  lotti %s%s", nm,
                                 DoubleToString(e, dg), DoubleToString(sl, dg), PtsText(sym, rk / PipSize(sym)),
                                 DoubleToString(buy ? tpB[0] : tpS[0], dg), DoubleToString(buy ? tpB[1] : tpS[1], dg),
                                 DoubleToString(buy ? tpB[2] : tpS[2], dg), lt,
                                 oltre ? "  [prezzo gia' oltre: NON piazzabile ora]" : "");
         cols[n++] = oltre ? C'255,140,0' : cc;
        }
      lines[n] = StringFormat("Rischio %.2f%% del saldo %.2f %s = %.2f su UN lato (quando uno scatta l'altro va cancellato: OCO).",
                              InpRiskPct, bal, AccountInfoString(ACCOUNT_CURRENCY), risk);
      cols[n++] = C'190,190,190';
      if(gLotTvRaw)
        {
         lines[n] = StringFormat("ATTENZIONE LOTTI: 1,0 di prezzo x 1 lotto = %s %s dal TICK VALUE: su BCM per gli indici in valuta diversa dal conto NON e' convertito -> lotti piu' PICCOLI del dovuto.",
                                 DoubleToString(gLotPtVal, 4), AccountInfoString(ACCOUNT_CURRENCY));
         cols[n++] = C'255,140,0';
        }
      datetime tA = ItToSrv(8, InpOrdersAtMin), tP = ItToSrv(pH, pM), tQ = ItToSrv(qH, qM), tC = ItToSrv(18, 30);
      lines[n] = StringFormat("Tempi (IT -> server): ordini STOP alle 08:%02d IT = %s; validi %02d:%02d-%02d:%02d IT = %s-%s; cancella i non scattati e chiudi tutto entro 18:30 IT = %s (o +3 ore dall'ingresso).",
                              InpOrdersAtMin, Hm(tA), pH, pM, qH, qM, Hm(tP), Hm(tQ), Hm(tC));
      cols[n++] = C'190,190,190';
      lines[n] = "Gestione provata nei test: 3 parti (1/3 a TP1, 1/3 a TP2, 1/3 a TP3); dopo TP1 SL in pari, dopo TP2 SL a +30 punti equivalenti.";
      cols[n++] = C'190,190,190';
      int k = s * gNT + gSelT;
      string conf = "Conferma sul TF " + gTfName[gSelT] + ": ";
      if(gCMax[k] != 0)
         conf += "una candela ha CHIUSO sopra il MAX alle " + Hm(gCMax[k]) + ". ";
      else
         conf += "nessuna chiusura sopra il MAX. ";
      if(gCMin[k] != 0)
         conf += "una candela ha CHIUSO sotto il MIN alle " + Hm(gCMin[k]) + ".";
      else
         conf += "nessuna chiusura sotto il MIN.";
      lines[n] = conf;
      cols[n++] = C'190,190,190';
      lines[n] = "NON VALIDATA: test del 07/12 su DAX 0/16, oro 0/8, GBPUSD 0/8, indici USA 0/42 celle (PF netto 0,76-0,96, costi > vantaggio lordo).";
      cols[n++] = C'255,140,0';
      lines[n] = "Mancano (discrezionali nel corso, non testati): correlazioni S&P/Nikkei/Dow, livelli del giorno prima, volumi, laterale. Allenamento e diario, non una promessa.";
      cols[n++] = C'255,140,0';
      lines[n] = StringFormat("Solo calcolo (conto %I64d di QUESTO terminale): gli ordini li metti tu. Il rischio %% e' scelta tua.",
                              AccountInfoInteger(ACCOUNT_LOGIN));
      cols[n++] = C'150,150,150';
     }

   int maxLen = 0;
   for(int i = 0; i < n; i++)
      maxLen = (int)MathMax(maxLen, StringLen(lines[i]));
   int wPlan = 16 + (int)MathCeil(maxLen * InpFontSize * 0.75);
   int w     = (int)MathMax(wMin, wPlan);
   int chH = (int)ChartGetInteger(0, CHART_HEIGHT_IN_PIXELS, 0);
   if(chH > 0 && yTop + n * gRowH + 12 > chH)
     {
      xBox = InpX + wMin + 8;
      yTop = InpY;
      w    = wPlan;
     }
   string bg = PFX + "P_BG";
   if(ObjectFind(0, bg) < 0)
     {
      ObjectCreate(0, bg, OBJ_RECTANGLE_LABEL, 0, 0, 0);
      ObjectSetInteger(0, bg, OBJPROP_CORNER, CORNER_LEFT_UPPER);
      ObjectSetInteger(0, bg, OBJPROP_SELECTABLE, false);
      ObjectSetInteger(0, bg, OBJPROP_HIDDEN, true);
      ObjectSetInteger(0, bg, OBJPROP_BORDER_TYPE, BORDER_FLAT);
      ObjectSetInteger(0, bg, OBJPROP_BGCOLOR, C'18,22,30');
      ObjectSetInteger(0, bg, OBJPROP_COLOR, C'70,78,95');
      ObjectSetInteger(0, bg, OBJPROP_BACK, false);
      ObjectSetInteger(0, bg, OBJPROP_ZORDER, 0);
     }
   ObjectSetInteger(0, bg, OBJPROP_XDISTANCE, xBox);
   ObjectSetInteger(0, bg, OBJPROP_YDISTANCE, yTop);
   ObjectSetInteger(0, bg, OBJPROP_XSIZE, w);
   ObjectSetInteger(0, bg, OBJPROP_YSIZE, n * gRowH + 12);
   for(int i = 0; i < 18; i++)
     {
      string nm = PFX + "P_" + IntegerToString(i);
      if(i < n)
         Lbl(nm, xBox + 8, yTop + 6 + i * gRowH, lines[i], cols[i]);
      else
         if(ObjectFind(0, nm) >= 0)
            ObjectDelete(0, nm);
     }
   gPlanDrawn = true;
  }

//+------------------------------------------------------------------+
//| Linee MAX/MIN sul grafico del simbolo corrente                    |
//+------------------------------------------------------------------+
void DrawChartLines()
  {
   string nM = PFX + "L_MAX", nm = PFX + "L_MIN";
   int s = -1;
   for(int i = 0; i < gN; i++)
      if(gSym[i] == _Symbol)
         s = i;
   if(!InpDrawLines || s < 0 || !gOk[s])
     {
      if(ObjectFind(0, nM) >= 0)
         ObjectDelete(0, nM);
      if(ObjectFind(0, nm) >= 0)
         ObjectDelete(0, nm);
      return;
     }
   string nms[2];
   double lv[2];
   string tx[2];
   nms[0] = nM;
   nms[1] = nm;
   lv[0] = gMax[s];
   lv[1] = gMin[s];
   tx[0] = "MAX notte";
   tx[1] = "MIN notte";
   for(int i = 0; i < 2; i++)
     {
      if(ObjectFind(0, nms[i]) < 0)
        {
         ObjectCreate(0, nms[i], OBJ_HLINE, 0, 0, lv[i]);
         ObjectSetInteger(0, nms[i], OBJPROP_COLOR, clrRed);
         ObjectSetInteger(0, nms[i], OBJPROP_STYLE, STYLE_DASH);
         ObjectSetInteger(0, nms[i], OBJPROP_WIDTH, 1);
         ObjectSetInteger(0, nms[i], OBJPROP_SELECTABLE, false);
         ObjectSetInteger(0, nms[i], OBJPROP_HIDDEN, true);
        }
      ObjectSetDouble(0, nms[i], OBJPROP_PRICE, lv[i]);
      ObjectSetString(0, nms[i], OBJPROP_TEXT, tx[i]);
      ObjectSetString(0, nms[i], OBJPROP_TOOLTIP, tx[i] + " " + DoubleToString(lv[i], (int)SymbolInfoInteger(_Symbol, SYMBOL_DIGITS)));
     }
  }

//+------------------------------------------------------------------+
void Alerts()
  {
   for(int s = 0; s < gN; s++)
     {
      if(!gOk[s] || gForm[s])
         continue;
      if(gKey[s] != gEnd[s])             // box nuovo: si riparte da zero, in silenzio la prima volta
        {
         gKey[s] = gEnd[s];
         gAlTouch[s] = (gTMax[s] != 0 || gTMin[s] != 0);
         double d0 = MathMin(MathAbs(gToMax[s]), MathAbs(gToMin[s]));
         double ps0 = PipSize(gSym[s]);
         gAlHot[s] = (gAtr[s] > 0.0 && ps0 > 0.0 && d0 * ps0 / gAtr[s] <= InpHotAtr);
         continue;
        }
      string msg = "";
      if(!gAlTouch[s] && (gTMax[s] != 0 || gTMin[s] != 0))
        {
         gAlTouch[s] = true;
         msg = StringFormat("%s ha toccato il %s della notte", gSym[s], gTMax[s] != 0 ? "MAX" : "MIN");
        }
      else
        {
         double d = MathMin(MathAbs(gToMax[s]), MathAbs(gToMin[s]));
         double ps = PipSize(gSym[s]);
         bool hot = (gAtr[s] > 0.0 && ps > 0.0 && d != EMPTY_VALUE && d * ps / gAtr[s] <= InpHotAtr);
         if(hot && !gAlHot[s])
            msg = StringFormat("%s vicinissimo a MAX/MIN della notte (%s dal MAX, %s dal MIN)", gSym[s],
                               PtsText(gSym[s], gToMax[s]), PtsText(gSym[s], gToMin[s]));
         gAlHot[s] = hot;
        }
      if(msg != "")
        {
         if(InpAlert)
            Alert(msg);
         if(InpPush)
            SendNotification(msg);
        }
     }
  }

//+------------------------------------------------------------------+
void Refresh()
  {
   SortRows();
   int nHot = 0, nTouch = 0;
   for(int s = 0; s < gN; s++)
     {
      if(!gOk[s])
         continue;
      if(gTMax[s] != 0 || gTMin[s] != 0)
         nTouch++;
      else
         if(KeyOf(s) <= InpHotAtr)
            nHot++;
     }
   string title = StringFormat("NOTTE %02d:00-%02d:59 IT | server %s | vicinissimi %d, toccati %d | T = toccato, C = chiusura TF oltre",
                               InpBoxStartIT, InpBoxEndIT - 1,
                               InpServerKind == SRV_BCM ? "BCM" : (InpServerKind == SRV_FTMO ? "FTMO" : "altro"), nHot, nTouch);

   int W = gColSym + 2 * gColNum + gNT * gColW + 20;
   W = (int)MathMax(W, 16 + (int)MathCeil(StringLen(title) * InpFontSize * 0.75));
   int H = (gN + 3) * gRowH + 10;

   string bg = PFX + "BG";
   if(ObjectFind(0, bg) < 0)
     {
      ObjectCreate(0, bg, OBJ_RECTANGLE_LABEL, 0, 0, 0);
      ObjectSetInteger(0, bg, OBJPROP_CORNER, CORNER_LEFT_UPPER);
      ObjectSetInteger(0, bg, OBJPROP_SELECTABLE, false);
      ObjectSetInteger(0, bg, OBJPROP_HIDDEN, true);
      ObjectSetInteger(0, bg, OBJPROP_BORDER_TYPE, BORDER_FLAT);
      ObjectSetInteger(0, bg, OBJPROP_BGCOLOR, C'18,22,30');
      ObjectSetInteger(0, bg, OBJPROP_COLOR, C'70,78,95');
      ObjectSetInteger(0, bg, OBJPROP_BACK, false);
      ObjectSetInteger(0, bg, OBJPROP_ZORDER, 0);
     }
   ObjectSetInteger(0, bg, OBJPROP_XDISTANCE, InpX);
   ObjectSetInteger(0, bg, OBJPROP_YDISTANCE, InpY);
   ObjectSetInteger(0, bg, OBJPROP_XSIZE, W);
   ObjectSetInteger(0, bg, OBJPROP_YSIZE, H);

   int x0 = InpX + 8;
   int y0 = InpY + 6;
   Lbl(PFX + "T", x0, y0, title, C'230,230,230');

   int yh = y0 + gRowH;
   Lbl(PFX + "H_S", x0, yh, "Simbolo", C'150,170,210');
   Lbl(PFX + "H_MX", x0 + gColSym, yh, ">MAX", C'150,170,210');
   Lbl(PFX + "H_MN", x0 + gColSym + gColNum, yh, ">MIN", C'150,170,210');
   for(int t = 0; t < gNT; t++)
      Lbl(PFX + "H_" + IntegerToString(t), x0 + gColSym + 2 * gColNum + t * gColW, yh, gTfName[t], C'150,170,210');

   for(int r = 0; r < gN; r++)
     {
      int s = gIdx[r];
      int y = yh + (r + 1) * gRowH;
      color cs = gOk[s] ? ((gTMax[s] != 0 || gTMin[s] != 0) ? C'90,200,255' : C'230,230,230') : C'110,110,110';
      Lbl(PFX + "S_" + IntegerToString(r), x0, y, gSym[s], cs);
      Lbl(PFX + "A_" + IntegerToString(r), x0 + gColSym, y, PtsText(gSym[s], gToMax[s]), ColorDist(s, gToMax[s]));
      Lbl(PFX + "B_" + IntegerToString(r), x0 + gColSym + gColNum, y, PtsText(gSym[s], gToMin[s]), ColorDist(s, gToMin[s]));
      for(int t = 0; t < gNT; t++)
        {
         color cc;
         string txt = TfCell(s, t, cc);
         string cn = PFX + "C_" + IntegerToString(r) + "_" + IntegerToString(t);
         Lbl(cn, x0 + gColSym + 2 * gColNum + t * gColW, y, txt, cc);
         ObjectSetString(0, cn, OBJPROP_TOOLTIP, gSym[s] + "|" + IntegerToString(t));
        }
     }

   Alerts();
   DrawChartLines();
   DrawPlan(InpX, InpY + H + 8, W);
   ChartRedraw(0);
  }
//+------------------------------------------------------------------+
