//+------------------------------------------------------------------+
//| EAF_ShieldSmoke.mq5 - EA di COLLAUDO dello Shield (solo tester/demo). |
//| Ogni N barre apre una posizione in direzione alternata con SL ATR,  |
//| per vedere nel tester: lotto da rischio, stop del DD giornaliero e  |
//| totale, chiusura del venerdi. NON e una strategia.                  |
//+------------------------------------------------------------------+
#property copyright "Claudio - EA Factory (proprietario)"
#property version   "1.00"
#include <EAF/PropFirmShield.mqh>
input long InpMagic   = 990001;
input int  InpEveryN  = 6;      // barre fra un ingresso e l altro
input double InpSlAtr = 1.5;
CPropShield shield; int hAtr=INVALID_HANDLE; datetime lastBar=0; int cnt=0; bool dir=true;
int OnInit(){ hAtr=iATR(_Symbol,PERIOD_H1,14); shield.Init(InpMagic); return hAtr==INVALID_HANDLE?INIT_FAILED:INIT_SUCCEEDED; }
void OnTick()
  {
   if(!shield.Tick()) return;
   datetime t0=iTime(_Symbol,PERIOD_H1,0); if(t0==lastBar) return; lastBar=t0; cnt++;
   if(cnt%InpEveryN!=0) return;
   for(int i=PositionsTotal()-1;i>=0;i--){ ulong tk=PositionGetTicket(i); if(tk>0 && PositionGetInteger(POSITION_MAGIC)==InpMagic) return; }
   double a[]; ArraySetAsSeries(a,true); if(CopyBuffer(hAtr,0,1,1,a)<1) return;
   double px=dir?SymbolInfoDouble(_Symbol,SYMBOL_ASK):SymbolInfoDouble(_Symbol,SYMBOL_BID);
   double sl=dir?px-InpSlAtr*a[0]:px+InpSlAtr*a[0], tp=dir?px+2*InpSlAtr*a[0]:px-2*InpSlAtr*a[0];
   if(shield.Open(dir,sl,tp,"EAF smoke")) dir=!dir;
  }
