//+------------------------------------------------------------------+
//| ABTG_StatusPanelEA.mq5  v1.00  (10/12/2026)                      |
//| Specchietto di stato come INDICATORE: da mettere sullo stesso    |
//| grafico di un EA che non possiamo modificare (set UBS di Wim:    |
//| DowCla, YenZoe, NasLory, Golden*, StefyGold ecc.). Legge per     |
//| MAGIC posizioni, ordini e storico. NON apre ne chiude ordini.    |
//| Un grafico = un indicatore = un set (il magic del set).          |
//+------------------------------------------------------------------+
#property copyright "Claudio - ABTG"
#property version   "1.00"
#property indicator_chart_window
#property indicator_plots 0
#define SP_AS_INDICATOR
#include <ABTG/ABTG_StatusPanel.mqh>

input string InpName       = "DowCla";          // nome mostrato nel titolo
input long   InpMagicSet   = 984012;            // MAGIC del set che gira su questo grafico
input string InpCommentSet = "DowCla MEDIO";    // commento del set
input string InpRiskText   = "set UBS (motore di Wim)"; // riga libera sul rischio
input int    InpNoEntryH   = -1;                // venerdi: stop ingressi ora SERVER (-1 = non mostrare)
input int    InpNoEntryM   = 0;
input int    InpCloseH     = -1;                // venerdi: chiusura ora SERVER (-1 = non mostrare)
input int    InpCloseM     = 0;

int OnInit()
  {
   g_spIndicator=true;
   SpInit(InpName,"1.00",InpMagicSet,InpCommentSet,InpRiskText,InpNoEntryH,InpNoEntryM,InpCloseH,InpCloseM);
   return(INIT_SUCCEEDED);
  }
void OnDeinit(const int reason){ SpDeinit(); }
void OnTimer(){ SpUpdate(); }
int OnCalculate(const int rates_total,const int prev_calculated,const datetime &time[],const double &open[],
                const double &high[],const double &low[],const double &close[],const long &tick_volume[],
                const long &volume[],const int &spread[])
  { return(rates_total); }
