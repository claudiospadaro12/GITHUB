//+------------------------------------------------------------------+
//| ClauBigben.mq5 - copia di EAF_RSIPB_GBPUSD_H.mq5 (EA Factory) con SOLO il nome e il commento ordini cambiati; logica, parametri e magic 976302 IDENTICI |
//| specifica sha 088a7b9c9c9e  | EA proprietario, SL fisico, Prop Firm Shield            |
//| parametri liberi (max 6): InpEntryN, InpEntryP1, InpStopAtr, InpTimeBars
//+------------------------------------------------------------------+
#property copyright "Claudio - EA Factory (proprietario)"
#property version   "1.01"
#include <EAF/Engine.mqh>
#include <ABTG/ABTG_StatusPanel.mqh>   // v1.01: specchietto di stato (sola lettura)
input bool InpPanel = true;                    // mostra lo specchietto di stato sul grafico

input long   InpMagic = 976302;   // magic univoco
input int    InpEntryN = 14;
input int    InpEntryP1 = 30;
input double InpStopAtr = 2.0;
input int    InpTimeBars = 18;

CPropShield g_shield;
CEafEngine  g_eng;

int OnInit()
 {
  if(!g_shield.Init(InpMagic)) return INIT_FAILED;
  g_eng.SetMain(PERIOD_H4,14);
  g_eng.SetEntry(EAF_E_RSI,InpEntryN,InpEntryP1,70);
  g_eng.SetExit(InpStopAtr,0.0,1.0,InpTimeBars);
  g_eng.SetSides(true,true);
  g_eng.SetReentry(0);
  g_eng.SetWaitAfterExit(false);
  g_eng.SetFilter(0,EAF_F_TREND_EMA,PERIOD_D1,200,0,0.0,0.0);
  g_eng.SetFilter(1,EAF_F_HOUR,PERIOD_H4,0,0,16773119.0,0.0);
  if(!g_eng.Init(GetPointer(g_shield),"ClauBigben")) return INIT_FAILED;
  if(InpPanel) SpInit("ClauBigben","1.01",InpMagic,"ClauBigben","RSI pullback H4 GBPUSD | rischio "+DoubleToString(InpShRiskPct,2)+"% saldo",
                      InpShFridayCloseHr,0,InpShFridayCloseHr,0);
  return INIT_SUCCEEDED;
 }
void OnTimer(){ if(InpPanel) SpUpdate(); }
void OnDeinit(const int reason){ SpDeinit(); g_eng.Deinit(); }
void OnTick(){ g_eng.OnTick(); }
