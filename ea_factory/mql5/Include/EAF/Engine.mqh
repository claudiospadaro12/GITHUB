//+------------------------------------------------------------------+
//| Engine.mqh v1.00 (01/12/2026) - EA FACTORY, motore comune.        |
//| Un EA generato = parametri + Shield + questo motore.              |
//| Logica come GoldenZoe_H4 v1.14: segnale sulla barra CHIUSA, ordine |
//| a mercato all'apertura della barra dopo, SL fisico = stopAtr*ATR,  |
//| stop mobile (chandelier), TP in R opzionale, uscita a tempo        |
//| opzionale, una posizione per EA, rientro dopo chiusura del venerdi |
//| solo su nuovo segnale (reentry=1). Niente martingala/griglie.      |
//+------------------------------------------------------------------+
#property copyright "Claudio - EA Factory (proprietario)"
#include <EAF/PropFirmShield.mqh>
#include <EAF/Blocks.mqh>

#define EAF_E_DONCHIAN 0
#define EAF_E_RSI      1
#define EAF_E_IBS      2
#define EAF_F_NONE         0
#define EAF_F_TREND_EMA    1
#define EAF_F_VOLREL       2
#define EAF_F_DOW          3
#define EAF_F_COMPRESSION  4
#define EAF_F_HOUR         5

class CEafEngine
  {
private:
   CPropShield     *m_sh;
   ENUM_TIMEFRAMES  m_tf;
   int              m_atrPer, m_entry, m_eN, m_timeBars, m_reentry;
   double           m_eP1, m_eP2, m_stopAtr, m_trailAtr, m_tpR;
   bool             m_long, m_short;
   int              m_fType[3], m_fPer[3], m_fLb[3], m_fH[3];
   ENUM_TIMEFRAMES  m_fTf[3];
   double           m_fP1[3], m_fP2[3];
   int              m_hAtr, m_hSig;
   datetime         m_lastBar, m_hadPos;
   bool             m_block, m_wait;
   string           m_cm;
   ulong SelectOwn()
     {
      for(int i=PositionsTotal()-1;i>=0;i--)
        { ulong tk=PositionGetTicket(i); if(tk==0) continue;
          if(PositionGetInteger(POSITION_MAGIC)!=m_sh.Magic() || PositionGetString(POSITION_SYMBOL)!=_Symbol) continue;
          return tk; }
      return 0;
     }
   int RawSignal()
     {
      if(m_entry==EAF_E_DONCHIAN) return Eaf_SigDonchian(_Symbol,m_tf,m_eN);
      if(m_entry==EAF_E_RSI)      return Eaf_SigRsi(m_hSig,m_eP1,m_eP2);
      if(m_entry==EAF_E_IBS)      return Eaf_SigIbs(_Symbol,m_tf,m_eP1,m_eP2);
      return 0;
     }
   int Signal(const datetime tNow)
     {
      int s=RawSignal(); if(s==0) return 0;
      if(s>0 && !m_long) return 0;
      if(s<0 && !m_short) return 0;
      for(int k=0;k<3;k++)
        {
         if(m_fType[k]==EAF_F_NONE) continue;
         bool okL=true, okS=true;
         if(m_fType[k]==EAF_F_TREND_EMA) Eaf_FTrendEma(_Symbol,m_fTf[k],m_fH[k],okL,okS);
         else if(m_fType[k]==EAF_F_VOLREL){ okL=Eaf_FVolRel(m_fH[k],m_fLb[k],m_fP1[k],m_fP2[k]); okS=okL; }
         else if(m_fType[k]==EAF_F_DOW){ okL=Eaf_FDow((int)m_fP1[k],tNow); okS=okL; }
         else if(m_fType[k]==EAF_F_COMPRESSION){ okL=Eaf_FCompression(_Symbol,m_fH[k],m_fP1[k]); okS=okL; }
         else if(m_fType[k]==EAF_F_HOUR){ MqlDateTime dh; TimeToStruct(tNow,dh); okL=((((int)m_fP1[k])>>dh.hour)&1)==1; okS=okL; }
         if(s>0 && !okL) return 0;
         if(s<0 && !okS) return 0;
        }
      return s;
     }
   bool Manage(const ulong tk,const double atr)
     {
      if(!PositionSelectByTicket(tk)) return false;
      long type=PositionGetInteger(POSITION_TYPE);
      datetime to=(datetime)PositionGetInteger(POSITION_TIME);
      double ent=PositionGetDouble(POSITION_PRICE_OPEN), cur=PositionGetDouble(POSITION_SL), tp=PositionGetDouble(POSITION_TP);
      int sOpen=iBarShift(_Symbol,m_tf,to,false);
      if(m_timeBars>0 && sOpen>=m_timeBars){ m_sh.CloseOwn(); return true; }
      if(m_trailAtr<=0 || sOpen<1) return false;
      double tick=SymbolInfoDouble(_Symbol,SYMBOL_TRADE_TICK_SIZE); if(tick<=0) tick=_Point;
      double minDist=(double)SymbolInfoInteger(_Symbol,SYMBOL_TRADE_STOPS_LEVEL)*_Point;
      double bid=SymbolInfoDouble(_Symbol,SYMBOL_BID), ask=SymbolInfoDouble(_Symbol,SYMBOL_ASK);
      if(type==POSITION_TYPE_BUY)
        {
         int ih=iHighest(_Symbol,m_tf,MODE_HIGH,sOpen,1); if(ih<0) return false;
         double ext=MathMax(ent,iHigh(_Symbol,m_tf,ih));
         double ns=NormalizeDouble(MathRound((ext-m_trailAtr*atr)/tick)*tick,_Digits);
         if(ns>cur+_Point && ns<=bid-minDist) m_sh.Modify(tk,ns,tp);
        }
      else if(type==POSITION_TYPE_SELL)
        {
         int il=iLowest(_Symbol,m_tf,MODE_LOW,sOpen,1); if(il<0) return false;
         double ext=MathMin(ent,iLow(_Symbol,m_tf,il));
         double ns=NormalizeDouble(MathRound((ext+m_trailAtr*atr)/tick)*tick,_Digits);
         if((cur<=0.0 || ns<cur-_Point) && ns>=ask+minDist) m_sh.Modify(tk,ns,tp);
        }
      return false;
     }
public:
   CEafEngine()
     {
      m_sh=NULL; m_tf=PERIOD_H1; m_atrPer=14; m_entry=EAF_E_DONCHIAN; m_eN=20; m_eP1=0; m_eP2=0;
      m_stopAtr=2.0; m_trailAtr=0; m_tpR=0; m_timeBars=0; m_long=true; m_short=false; m_reentry=0;
      m_hAtr=INVALID_HANDLE; m_hSig=INVALID_HANDLE; m_lastBar=0; m_hadPos=0; m_block=false; m_wait=true; m_cm="EAF";
      for(int i=0;i<3;i++){ m_fType[i]=0; m_fPer[i]=0; m_fLb[i]=0; m_fH[i]=INVALID_HANDLE; m_fTf[i]=PERIOD_D1; m_fP1[i]=0; m_fP2[i]=0; }
     }
   void SetMain(const ENUM_TIMEFRAMES tf,const int atrPeriod){ m_tf=tf; m_atrPer=atrPeriod; }
   void SetEntry(const int type,const int n,const double p1,const double p2){ m_entry=type; m_eN=n; m_eP1=p1; m_eP2=p2; }
   void SetExit(const double stopAtr,const double trailAtr,const double tpR,const int timeBars){ m_stopAtr=stopAtr; m_trailAtr=trailAtr; m_tpR=tpR; m_timeBars=timeBars; }
   void SetSides(const bool lng,const bool sht){ m_long=lng; m_short=sht; }
   void SetReentry(const int mode){ m_reentry=mode; }
   void SetWaitAfterExit(const bool w){ m_wait=w; }
   void SetFilter(const int k,const int type,const ENUM_TIMEFRAMES tf,const int period,const int lookback,const double p1,const double p2)
     { if(k<0||k>2) return; m_fType[k]=type; m_fTf[k]=tf; m_fPer[k]=period; m_fLb[k]=lookback; m_fP1[k]=p1; m_fP2[k]=p2; }
   bool Init(CPropShield *sh,const string comment)
     {
      m_sh=sh; m_cm=comment;
      if(m_stopAtr<=0){ Print("[EAF] stopAtr deve essere > 0: SL fisico obbligatorio"); return false; }
      m_hAtr=iATR(_Symbol,m_tf,m_atrPer); if(m_hAtr==INVALID_HANDLE) return false;
      if(m_entry==EAF_E_RSI){ m_hSig=iRSI(_Symbol,m_tf,m_eN,PRICE_CLOSE); if(m_hSig==INVALID_HANDLE) return false; }
      for(int k=0;k<3;k++)
        {
         if(m_fType[k]==EAF_F_TREND_EMA) m_fH[k]=iMA(_Symbol,m_fTf[k],m_fPer[k],0,MODE_EMA,PRICE_CLOSE);
         else if(m_fType[k]==EAF_F_VOLREL) m_fH[k]=iATR(_Symbol,m_fTf[k],m_fPer[k]);
         else if(m_fType[k]==EAF_F_COMPRESSION) m_fH[k]=iATR(_Symbol,PERIOD_D1,14);
         if(m_fType[k]!=EAF_F_NONE && m_fType[k]!=EAF_F_DOW && m_fType[k]!=EAF_F_HOUR && m_fH[k]==INVALID_HANDLE) return false;
        }
      return true;
     }
   void Deinit()
     {
      if(m_hAtr!=INVALID_HANDLE) IndicatorRelease(m_hAtr);
      if(m_hSig!=INVALID_HANDLE) IndicatorRelease(m_hSig);
      for(int k=0;k<3;k++) if(m_fH[k]!=INVALID_HANDLE) IndicatorRelease(m_fH[k]);
     }
   void OnTick()
     {
      if(m_sh==NULL) return;
      if(!m_sh.Tick()) return;
      if(m_sh.TakeFridayClosed() && m_reentry==1) m_block=true;
      ulong tk=SelectOwn();
      if(tk>0) m_hadPos=iTime(_Symbol,m_tf,0);
      datetime t0=iTime(_Symbol,m_tf,0);
      if(t0==m_lastBar) return;
      m_lastBar=t0;
      if(Bars(_Symbol,m_tf)<300) return;
      double atr=Eaf_Buf(m_hAtr,1); if(atr<=0) return;
      if(tk>0){ bool chiusa=Manage(tk,atr); if(!chiusa || m_wait) return; }   // uscita a tempo: se non si aspetta, si valuta subito il nuovo segnale
      if(m_wait && m_hadPos>=iTime(_Symbol,m_tf,1)) return;      // posizione chiusa nella barra appena finita: aspetto
      int s=Signal(t0);
      if(m_block && s==0) m_block=false;               // il segnale e sparito: il prossimo sara nuovo
      if(m_block) return;
      if(s==0) return;
      bool buy=(s>0);
      double price=buy?SymbolInfoDouble(_Symbol,SYMBOL_ASK):SymbolInfoDouble(_Symbol,SYMBOL_BID);
      double dist=m_stopAtr*atr;
      double sl=buy?price-dist:price+dist;
      double tp=(m_tpR>0)?(buy?price+m_tpR*dist:price-m_tpR*dist):0.0;
      m_sh.Open(buy,sl,tp,m_cm+(buy?" Buy":" Sell"));
     }
  };
