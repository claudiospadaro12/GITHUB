//+------------------------------------------------------------------+
//| ABTG_SpreadLog v1.00  (16/12/2026)                               |
//| SOLA LETTURA: campiona bid/ask di un simbolo ogni N secondi per  |
//| un certo numero di minuti e scrive in MQL5\Files un riepilogo    |
//| (mediana, 90 percentile, massimo dello spread, per fasce da 30   |
//| minuti e in sessione). Non apre, modifica o chiude ordini.       |
//+------------------------------------------------------------------+
#property copyright "ABTG"
#property version   "1.00"
#property strict
#property script_show_inputs

input string InpSymbol       = "TSLA";
input int    InpMinuti       = 300;   // durata del campionamento (minuti)
input int    InpPassoSec     = 5;     // un campione ogni N secondi
input int    InpSessInizioMin = 995;  // inizio sessione in minuti dalla mezzanotte server (16:35)
input int    InpSessFineMin   = 1370; // fine analisi (22:50)

int    g_m[];   // minuto del giorno (ora server)
double g_p[];   // spread in punti
double g_c[];   // spread in % del prezzo medio
int    g_n = 0;

double Perc(double &a[], const double p)
  {
   int n = ArraySize(a);
   if(n <= 0) return 0.0;
   ArraySort(a);
   int i = (int)MathFloor(p * (n - 1));
   return a[i];
  }

string Riepilogo(const string s, const datetime t0)
  {
   string out = StringFormat("ABTG_SpreadLog %s  avvio %s  ora server %s  campioni %d  (nel tester: 13 punti fissi = circa 0,046%% del prezzo)\r\n",
                             s, TimeToString(t0, TIME_DATE | TIME_MINUTES),
                             TimeToString(TimeTradeServer(), TIME_DATE | TIME_MINUTES), g_n);
   double ap[], ac[];
   ArrayResize(ap, 0); ArrayResize(ac, 0);
   for(int i = 0; i < g_n; i++)
     {
      if(g_m[i] >= InpSessInizioMin && g_m[i] <= InpSessFineMin)
        {
         int k = ArraySize(ap);
         ArrayResize(ap, k + 1); ArrayResize(ac, k + 1);
         ap[k] = g_p[i]; ac[k] = g_c[i];
        }
     }
   int n = ArraySize(ap);
   if(n > 0)
     {
      double mp  = Perc(ap, 0.5);
      double p9  = Perc(ap, 0.9);
      double mx  = ap[n - 1];
      double mc  = Perc(ac, 0.5);
      double p9c = Perc(ac, 0.9);
      out += StringFormat("INSESSIONE n=%d med_pts=%.1f med_pct=%.4f p90_pts=%.1f p90_pct=%.4f max_pts=%.1f\r\n", n, mp, mc, p9, p9c, mx);
     }
   else out += "INSESSIONE n=0 (nessun campione dentro la sessione: lancialo durante 16:35-22:50 ora server)\r\n";
   out += "FASCE da 30 minuti (ora server), spread in punti:\r\n";
   for(int b = 0; b < 48; b++)
     {
      double ab[];
      ArrayResize(ab, 0);
      for(int i = 0; i < g_n; i++)
         if(g_m[i] >= b * 30 && g_m[i] < (b + 1) * 30)
           { int k = ArraySize(ab); ArrayResize(ab, k + 1); ab[k] = g_p[i]; }
      int nb = ArraySize(ab);
      if(nb <= 0) continue;
      double mb = Perc(ab, 0.5);
      double pb = Perc(ab, 0.9);
      double xb = ab[nb - 1];
      out += StringFormat("  FASCIA %02d:%02d n=%d med=%.1f p90=%.1f max=%.1f\r\n", (b * 30) / 60, (b * 30) % 60, nb, mb, pb, xb);
     }
   return out;
  }

void Scrivi(const string fn, const string testo)
  {
   int h = FileOpen(fn, FILE_WRITE | FILE_TXT | FILE_ANSI);
   if(h != INVALID_HANDLE) { FileWriteString(h, testo); FileClose(h); }
  }

void OnStart()
  {
   string s = InpSymbol;
   if(!SymbolSelect(s, true)) { Alert("ABTG_SpreadLog: simbolo non trovato: " + s); return; }
   double pt = SymbolInfoDouble(s, SYMBOL_POINT);
   if(pt <= 0) pt = 0.01;
   int passo = MathMax(1, InpPassoSec);
   datetime t0 = TimeTradeServer();
   datetime fine = t0 + (datetime)(InpMinuti * 60);
   datetime ultimo = 0;
   string fn = "ABTG_SPREADLOG_" + s + ".txt";
   Print("ABTG_SpreadLog: campiono ", s, " per ", InpMinuti, " minuti, un campione ogni ", passo, " secondi. Non tocca ordini.");
   while(!IsStopped() && TimeTradeServer() < fine)
     {
      MqlTick tk;
      if(SymbolInfoTick(s, tk) && tk.bid > 0 && tk.ask >= tk.bid)
        {
         MqlDateTime d; TimeToStruct(TimeTradeServer(), d);
         ArrayResize(g_m, g_n + 1, 4096); ArrayResize(g_p, g_n + 1, 4096); ArrayResize(g_c, g_n + 1, 4096);
         g_m[g_n] = d.hour * 60 + d.min;
         g_p[g_n] = (tk.ask - tk.bid) / pt;
         g_c[g_n] = (tk.ask - tk.bid) / ((tk.ask + tk.bid) / 2.0) * 100.0;
         g_n++;
        }
      if(TimeTradeServer() - ultimo >= 300) { Scrivi(fn, Riepilogo(s, t0)); ultimo = TimeTradeServer(); }
      Sleep(passo * 1000);
     }
   Scrivi(fn, Riepilogo(s, t0));
   Alert("ABTG_SpreadLog fatto (" + IntegerToString(g_n) + " campioni): ABTG_SPREADLOG_" + s + ".txt in MQL5\\Files. Rilancia la riga PowerShell.");
  }
