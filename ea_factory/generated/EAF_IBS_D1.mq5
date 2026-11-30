//+------------------------------------------------------------------+
//| EAF_IBS_D1.mq5 - GENERATO da EA Factory (mql5_generator.py), NON modificare a mano |
//| specifica sha 05979a508862  | EA proprietario, SL fisico, Prop Firm Shield            |
//| parametri liberi (max 6): InpEntryP1, InpStopAtr, InpTimeBars, InpF0Period
//+------------------------------------------------------------------+
#property copyright "Claudio - EA Factory (proprietario)"
#property version   "1.00"
#include <EAF/Engine.mqh>

input long   InpMagic = 975002;   // magic univoco
input double InpEntryP1 = 0.2;
input double InpStopAtr = 2.0;
input int    InpTimeBars = 1;
input int    InpF0Period = 200;

CPropShield g_shield;
CEafEngine  g_eng;

int OnInit()
 {
  if(!g_shield.Init(InpMagic)) return INIT_FAILED;
  g_eng.SetMain(PERIOD_D1,14);
  g_eng.SetEntry(EAF_E_IBS,0,InpEntryP1,1.1);
  g_eng.SetExit(InpStopAtr,0.0,0.0,InpTimeBars);
  g_eng.SetSides(true,false);
  g_eng.SetReentry(0);
  g_eng.SetWaitAfterExit(false);
  g_eng.SetFilter(0,EAF_F_TREND_EMA,PERIOD_D1,InpF0Period,0,0.0,0.0);
  if(!g_eng.Init(GetPointer(g_shield),"EAF IBS")) return INIT_FAILED;
  return INIT_SUCCEEDED;
 }
void OnDeinit(const int reason){ g_eng.Deinit(); }
void OnTick(){ g_eng.OnTick(); }
