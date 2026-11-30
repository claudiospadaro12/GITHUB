//+------------------------------------------------------------------+
//| EAF_GoldenZoeF.mq5 - GENERATO da EA Factory (mql5_generator.py), NON modificare a mano |
//| specifica sha 82a211354fbf  | EA proprietario, SL fisico, Prop Firm Shield            |
//| parametri liberi (max 6): InpEntryN, InpStopAtr, InpTrailAtr
//+------------------------------------------------------------------+
#property copyright "Claudio - EA Factory (proprietario)"
#property version   "1.00"
#include <EAF/Engine.mqh>

input long   InpMagic = 975001;   // magic univoco
input int    InpEntryN = 55;
input double InpStopAtr = 3.0;
input double InpTrailAtr = 3.0;

CPropShield g_shield;
CEafEngine  g_eng;

int OnInit()
 {
  if(!g_shield.Init(InpMagic)) return INIT_FAILED;
  g_eng.SetMain(PERIOD_H4,14);
  g_eng.SetEntry(EAF_E_DONCHIAN,InpEntryN,0.0,0.0);
  g_eng.SetExit(InpStopAtr,InpTrailAtr,0.0,0);
  g_eng.SetSides(true,false);
  g_eng.SetReentry(1);
  g_eng.SetWaitAfterExit(true);
  if(!g_eng.Init(GetPointer(g_shield),"EAF GZF")) return INIT_FAILED;
  return INIT_SUCCEEDED;
 }
void OnDeinit(const int reason){ g_eng.Deinit(); }
void OnTick(){ g_eng.OnTick(); }
