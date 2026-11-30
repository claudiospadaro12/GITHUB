//+------------------------------------------------------------------+
//|  ABTG_LottoRischio.mq5  v1.00  (30/11/2026)                       |
//|  Pannello piccolo in alto a destra: calcola il LOTTO dal rischio %|
//|  del saldo, per il simbolo del grafico. Non apre ordini.          |
//|  Si mette sul grafico come indicatore: convive con qualsiasi EA   |
//|  (sta sotto la scritta dell'EA, InpTopOffset).                    |
//|  Il lotto dipende dalla distanza dello stop: campo "SL punti"     |
//|  (1 punto = SYMBOL_POINT; sull'oro di solito 0,01 USD).           |
//+------------------------------------------------------------------+
#property copyright "ABTG"
#property version   "1.00"
#property strict
#property indicator_chart_window
#property indicator_plots   0
#property indicator_buffers 0

input int    InpTopOffset       = 32;    // distanza dall'alto in pixel (sotto la scritta dell'EA)
input int    InpRightMargin     = 8;     // distanza dal bordo destro in pixel
input double InpDefaultSLPoints = 500;   // stop iniziale in PUNTI se non ancora salvato per il simbolo
input double InpFixedBase       = 0;     // base fissa (es. capitale iniziale della prop); 0 = non usata
input color  InpColBack         = C'28,30,38';
input color  InpColBtn          = C'58,62,78';
input color  InpColBtnSel       = C'0,122,204';
input color  InpColText         = clrWhite;

#define PFX "ABTGLOT_"
#define PW  236
#define PH  252

double g_risks[9] = {0.5,1.0,1.5,2.0,2.5,3.0,3.5,4.0,4.5};
double g_risk = 0.0;     // rischio selezionato in % (0 = nessuno)
int    g_mode = 0;       // 0 saldo, 1 equity, 2 base fissa
bool   g_min  = false;   // pannello ridotto
bool   g_edit = false;   // sto scrivendo nel campo SL: il timer non lo riscrive
double g_sl   = 500.0;   // stop in punti per il simbolo corrente

string GVName(const string k) { return PFX + k; }
string GVSl()                 { return PFX + "SL_" + _Symbol; }

void LoadState()
  {
   g_risk = GlobalVariableCheck(GVName("RISK")) ? GlobalVariableGet(GVName("RISK")) : 0.0;
   g_mode = GlobalVariableCheck(GVName("MODE")) ? (int)GlobalVariableGet(GVName("MODE")) : 0;
   g_min  = GlobalVariableCheck(GVName("MIN"))  ? (GlobalVariableGet(GVName("MIN")) > 0.5) : false;
   g_sl   = GlobalVariableCheck(GVSl())         ? GlobalVariableGet(GVSl()) : InpDefaultSLPoints;
   if(g_sl <= 0.0) g_sl = InpDefaultSLPoints;
   if(g_mode < 0 || g_mode > 2) g_mode = 0;
   if(g_mode == 2 && InpFixedBase <= 0.0) g_mode = 0;
  }

void SaveState()
  {
   GlobalVariableSet(GVName("RISK"), g_risk);
   GlobalVariableSet(GVName("MODE"), (double)g_mode);
   GlobalVariableSet(GVName("MIN"),  g_min ? 1.0 : 0.0);
   GlobalVariableSet(GVSl(), g_sl);
  }

double BaseValue(string &name)
  {
   if(g_mode == 1) { name = "EQUITY";     return AccountInfoDouble(ACCOUNT_EQUITY); }
   if(g_mode == 2) { name = "BASE FISSA"; return InpFixedBase; }
   name = "SALDO";
   return AccountInfoDouble(ACCOUNT_BALANCE);
  }

int VolDigits(double step)
  {
   int d = 0; double s = step;
   while(d < 8 && MathAbs(s - MathRound(s)) > 1e-8) { s *= 10.0; d++; }
   return d;
  }

// Calcola il lotto per un rischio in % della base e uno stop in punti.
bool CalcLot(const double riskPct, const double slPoints, const double base,
             double &lot, double &riskMoney, double &realRiskPct, string &warn)
  {
   warn = ""; lot = 0.0; realRiskPct = 0.0;
   riskMoney = base * riskPct / 100.0;
   double point = SymbolInfoDouble(_Symbol, SYMBOL_POINT);
   if(point <= 0.0 || slPoints <= 0.0) { warn = "SL non valido"; return false; }
   double price = SymbolInfoDouble(_Symbol, SYMBOL_BID);
   if(price <= 0.0) price = SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   if(price <= 0.0) price = iClose(_Symbol, PERIOD_CURRENT, 0);
   double dist = slPoints * point, profit = 0.0, loss = 0.0;
   // perdita per 1 lotto se il prezzo scende di 'dist' (valuta del conto)
   if(OrderCalcProfit(ORDER_TYPE_BUY, _Symbol, 1.0, price, price - dist, profit) && profit < 0.0)
      loss = -profit;
   else
     {
      double tv = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE_LOSS);
      if(tv <= 0.0) tv = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE);
      double ts = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_SIZE);
      if(tv > 0.0 && ts > 0.0) loss = dist / ts * tv;
     }
   if(loss <= 0.0) { warn = "costo per lotto non calcolabile"; return false; }
   double step = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   double vmin = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN);
   double vmax = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX);
   if(step <= 0.0) step = 0.01;
   double raw = riskMoney / loss;
   lot = MathFloor(raw / step + 1e-9) * step;
   if(lot < vmin) { lot = vmin; warn = "lotto minimo: rischio reale piu alto"; }
   if(lot > vmax) { lot = vmax; warn = "lotto massimo del broker"; }
   lot = NormalizeDouble(lot, VolDigits(step));
   realRiskPct = (base > 0.0) ? lot * loss / base * 100.0 : 0.0;
   return true;
  }

//--- oggetti grafici ---------------------------------------------------------
void Place(const string n, const int x, const int y)
  {
   ObjectSetInteger(0, n, OBJPROP_CORNER, CORNER_LEFT_UPPER);
   ObjectSetInteger(0, n, OBJPROP_XDISTANCE, x);
   ObjectSetInteger(0, n, OBJPROP_YDISTANCE, y);
   ObjectSetInteger(0, n, OBJPROP_SELECTABLE, false);
   ObjectSetInteger(0, n, OBJPROP_HIDDEN, true);
   ObjectSetInteger(0, n, OBJPROP_BACK, false);
  }

void MkRect(const string n, const int x, const int y, const int w, const int h, const color bg)
  {
   if(ObjectFind(0, n) < 0) ObjectCreate(0, n, OBJ_RECTANGLE_LABEL, 0, 0, 0);
   Place(n, x, y);
   ObjectSetInteger(0, n, OBJPROP_XSIZE, w);
   ObjectSetInteger(0, n, OBJPROP_YSIZE, h);
   ObjectSetInteger(0, n, OBJPROP_BGCOLOR, bg);
   ObjectSetInteger(0, n, OBJPROP_COLOR, bg);
   ObjectSetInteger(0, n, OBJPROP_BORDER_TYPE, BORDER_FLAT);
  }

void MkBtn(const string n, const int x, const int y, const int w, const int h,
           const string txt, const color bg, const int fs)
  {
   if(ObjectFind(0, n) < 0) ObjectCreate(0, n, OBJ_BUTTON, 0, 0, 0);
   Place(n, x, y);
   ObjectSetInteger(0, n, OBJPROP_XSIZE, w);
   ObjectSetInteger(0, n, OBJPROP_YSIZE, h);
   ObjectSetString(0, n, OBJPROP_TEXT, txt);
   ObjectSetString(0, n, OBJPROP_FONT, "Arial");
   ObjectSetInteger(0, n, OBJPROP_FONTSIZE, fs);
   ObjectSetInteger(0, n, OBJPROP_COLOR, InpColText);
   ObjectSetInteger(0, n, OBJPROP_BGCOLOR, bg);
   ObjectSetInteger(0, n, OBJPROP_BORDER_COLOR, bg);
   ObjectSetInteger(0, n, OBJPROP_STATE, false);
   ObjectSetInteger(0, n, OBJPROP_ZORDER, 1);
  }

void MkEdit(const string n, const int x, const int y, const int w, const int h, const string txt, const bool setText)
  {
   if(ObjectFind(0, n) < 0) ObjectCreate(0, n, OBJ_EDIT, 0, 0, 0);
   Place(n, x, y);
   ObjectSetInteger(0, n, OBJPROP_XSIZE, w);
   ObjectSetInteger(0, n, OBJPROP_YSIZE, h);
   if(setText) ObjectSetString(0, n, OBJPROP_TEXT, txt);
   ObjectSetString(0, n, OBJPROP_FONT, "Arial");
   ObjectSetInteger(0, n, OBJPROP_FONTSIZE, 9);
   ObjectSetInteger(0, n, OBJPROP_ALIGN, ALIGN_CENTER);
   ObjectSetInteger(0, n, OBJPROP_READONLY, false);
   ObjectSetInteger(0, n, OBJPROP_COLOR, clrBlack);
   ObjectSetInteger(0, n, OBJPROP_BGCOLOR, clrWhite);
   ObjectSetInteger(0, n, OBJPROP_BORDER_COLOR, clrGray);
   ObjectSetInteger(0, n, OBJPROP_ZORDER, 1);
  }

void MkLbl(const string n, const int x, const int y, const string txt, const int fs, const color c, const bool bold)
  {
   if(ObjectFind(0, n) < 0) ObjectCreate(0, n, OBJ_LABEL, 0, 0, 0);
   Place(n, x, y);
   ObjectSetString(0, n, OBJPROP_TEXT, txt);
   ObjectSetString(0, n, OBJPROP_FONT, bold ? "Arial Bold" : "Arial");
   ObjectSetInteger(0, n, OBJPROP_FONTSIZE, fs);
   ObjectSetInteger(0, n, OBJPROP_COLOR, c);
   ObjectSetInteger(0, n, OBJPROP_ANCHOR, ANCHOR_LEFT_UPPER);
  }

string BodyNames(const int i)
  {
   switch(i)
     {
      case 0: return PFX + "BAL";
      case 1: return PFX + "SLT";
      case 2: return PFX + "SL";
      case 3: return PFX + "SLP";
      case 4: return PFX + "RES1";
      case 5: return PFX + "LOT";
      case 6: return PFX + "RES3";
     }
   return "";
  }

void Build()
  {
   int W = PW;
   int x0 = (int)ChartGetInteger(0, CHART_WIDTH_IN_PIXELS) - W - InpRightMargin;
   if(x0 < 0) x0 = 0;
   int y0 = InpTopOffset;
   int H = g_min ? 24 : PH;
   MkRect(PFX + "BG", x0, y0, W, H, InpColBack);
   MkLbl(PFX + "TIT", x0 + 8, y0 + 5, "LOTTO DA RISCHIO  -  " + _Symbol, 8, clrSilver, true);
   MkBtn(PFX + "MIN", x0 + W - 24, y0 + 3, 20, 18, g_min ? "+" : "-", InpColBtn, 9);

   string bname; double base = BaseValue(bname);
   string cur = AccountInfoString(ACCOUNT_CURRENCY);
   MkBtn(PFX + "BAL", x0 + 6, y0 + 28, W - 12, 24, bname + ": " + DoubleToString(base, 2) + " " + cur, InpColBtn, 10);

   double point = SymbolInfoDouble(_Symbol, SYMBOL_POINT);
   int pdig = (int)SymbolInfoInteger(_Symbol, SYMBOL_DIGITS);
   MkLbl(PFX + "SLT", x0 + 8, y0 + 62, "SL punti:", 9, clrSilver, false);
   MkEdit(PFX + "SL", x0 + 70, y0 + 58, 64, 22, DoubleToString(g_sl, 0), !g_edit);
   MkLbl(PFX + "SLP", x0 + 142, y0 + 62, "= " + DoubleToString(g_sl * point, pdig), 9, clrSilver, false);

   int bw = (W - 12 - 2 * 4) / 3, bh = 26;
   for(int i = 0; i < 9; i++)
     {
      int r = i / 3, c = i % 3;
      bool sel = (g_risk > 0.0 && MathAbs(g_risk - g_risks[i]) < 1e-9);
      MkBtn(PFX + "R" + IntegerToString(i), x0 + 6 + c * (bw + 4), y0 + 88 + r * 30, bw, bh,
            DoubleToString(g_risks[i], 1) + "%", sel ? InpColBtnSel : InpColBtn, 10);
     }

   string l1 = "Premi un tasto di rischio", l3 = "", lt = "";
   if(g_risk > 0.0)
     {
      double lot, money, realr; string warn;
      if(CalcLot(g_risk, g_sl, base, lot, money, realr, warn))
        {
         l1 = "Rischio " + DoubleToString(g_risk, 1) + "% = " + DoubleToString(money, 2) + " " + cur;
         lt = "LOTTO  " + DoubleToString(lot, VolDigits(SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP) > 0.0 ? SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP) : 0.01));
         l3 = (warn != "") ? warn : ("rischio reale " + DoubleToString(realr, 2) + "%");
        }
      else
        {
         l1 = "Rischio " + DoubleToString(g_risk, 1) + "%";
         lt = "LOTTO  ---";
         l3 = warn;
        }
     }
   MkLbl(PFX + "RES1", x0 + 8, y0 + 184, l1, 9, clrSilver, false);
   MkLbl(PFX + "LOT",  x0 + 8, y0 + 202, lt, 16, clrLime, true);
   MkLbl(PFX + "RES3", x0 + 8, y0 + 232, l3, 8, clrKhaki, false);

   // pannello ridotto: nasconde il corpo
   long vis = g_min ? 0 : OBJ_ALL_PERIODS;
   for(int k = 0; k < 7; k++) ObjectSetInteger(0, BodyNames(k), OBJPROP_TIMEFRAMES, vis);
   for(int i = 0; i < 9; i++) ObjectSetInteger(0, PFX + "R" + IntegerToString(i), OBJPROP_TIMEFRAMES, vis);
   ChartRedraw();
  }

//+------------------------------------------------------------------+
int OnInit()
  {
   LoadState();
   EventSetTimer(1);
   Build();
   return INIT_SUCCEEDED;
  }

void OnDeinit(const int reason)
  {
   EventKillTimer();
   ObjectsDeleteAll(0, PFX);
   ChartRedraw();
  }

void OnTimer()
  {
   Build();   // aggiorna saldo/equity e lotto
  }

int OnCalculate(const int rates_total, const int prev_calculated, const int begin, const double &price[])
  {
   return rates_total;
  }

void OnChartEvent(const int id, const long &lparam, const double &dparam, const string &sparam)
  {
   if(id == CHARTEVENT_CHART_CHANGE) { Build(); return; }
   if(id == CHARTEVENT_OBJECT_ENDEDIT && sparam == PFX + "SL")
     {
      string t = ObjectGetString(0, sparam, OBJPROP_TEXT);
      StringReplace(t, ",", ".");
      double v = StringToDouble(t);
      g_edit = false;
      if(v > 0.0) { g_sl = v; GlobalVariableSet(GVSl(), g_sl); }
      Build();
      return;
     }
   if(id == CHARTEVENT_OBJECT_CLICK && sparam == PFX + "SL") { g_edit = true; return; }
   if(id == CHARTEVENT_OBJECT_CLICK && StringFind(sparam, PFX) == 0)
     {
      string k = StringSubstr(sparam, StringLen(PFX));
      if(StringLen(k) == 2 && StringGetCharacter(k, 0) == 'R')
        {
         int i = (int)StringToInteger(StringSubstr(k, 1));
         if(i >= 0 && i < 9) g_risk = g_risks[i];
        }
      else if(k == "BAL")
        {
         g_mode = (g_mode + 1) % 3;
         if(g_mode == 2 && InpFixedBase <= 0.0) g_mode = 0;
        }
      else if(k == "MIN")
        {
         g_min = !g_min;
        }
      else
         return;
      ObjectSetInteger(0, sparam, OBJPROP_STATE, false);
      SaveState();
      Build();
     }
  }
//+------------------------------------------------------------------+
