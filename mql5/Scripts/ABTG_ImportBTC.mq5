//+------------------------------------------------------------------+
//|                                           ABTG_ImportBTC.mq5     |
//|  v1.00 (11/12/2026) -- NESSUN ORDINE. NON COMPILATA da agenti.   |
//|  Importa i CSV M1 del BTCUSD FTMO (time;open;high;low;close;     |
//|  tickvol;spread, ora del server FTMO = NY+7 h, verificato: le ore|
//|  di maggior range sono le stesse in inverno e in estate) in DUE  |
//|  simboli PERSONALIZZATI del terminale BCM, clonati da U30USD_T:  |
//|   BTCUSD_F_T  = swap FTMO reale (-30% annuo del prezzo, long e   |
//|                 short, triplo il venerdi)                        |
//|   BTCUSD_F0_T = stesse barre, swap 0 (sensibilita)               |
//|  Proprieta: digits 2, tick 0,01, contratto 1, volume 0,01-100,   |
//|  valuta di profitto USD, sessioni 24 ore su 24, 7 giorni su 7.   |
//|  Orario FTMO -> BCM (GMT+1 fisso): -1 h con ora solare USA, -2 h |
//|  con ora legale USA. Le righe 00:00 con tickvol > 2000 (aggregato|
//|  giornaliero finto dei CSV 2017-2021) sono SCARTATE. Spread 0 =  |
//|  InpSpreadFill. Ai cambi d ora una ora di barre si duplica o     |
//|  manca (circa 1 ora all anno, dichiarato).                       |
//|  I CSV stanno in Common\Files. Output ABTG_IMPORT_PROGRESSO.txt  |
//|  e ABTG_IMPORT_FINE.txt (Common).                                |
//+------------------------------------------------------------------+
#property script_show_inputs
#property version "1.00"

input string InpPrefix   = "ABTG_M1_BTCUSD_";   // nome file = prefisso + anno + .csv
input string InpYears    = "2017,2018,2019,2020,2021,2022,2023,2024,2025,2026";
input string InpTemplate = "U30USD_T";          // simbolo da cui copiare le proprieta
input string InpDst      = "BTCUSD_F_T";        // con swap FTMO
input string InpDst0     = "BTCUSD_F0_T";       // stesse barre, swap 0 ("" = non crearlo)
input int    InpSpreadFill = 300;               // spread (punti da 0,01) dove il CSV ha 0
input double InpSwapPct  = 30.0;                // swap annuo % del prezzo (long e short), solo su InpDst
input bool   InpChiudiTerminale = false;

const string F_PROGRESSO = "ABTG_IMPORT_PROGRESSO.txt";
const string F_FINE      = "ABTG_IMPORT_FINE.txt";
string g_righe[];
long   g_agg=0;

void Riga(const string s)
  {
   int n=ArraySize(g_righe);
   ArrayResize(g_righe,n+1);
   g_righe[n]=s;
   int h=FileOpen(F_PROGRESSO,FILE_WRITE|FILE_TXT|FILE_ANSI|FILE_COMMON);
   if(h!=INVALID_HANDLE)
     {
      for(int i=0;i<=n;i++) FileWriteString(h,g_righe[i]+"\r\n");
      FileClose(h);
     }
   Print(s);
  }

void Chiudi()
  {
   if(InpChiudiTerminale) { Sleep(2000); TerminalClose(0); }
  }

// giorno della domenica richiesta: n-esima domenica a partire dal giorno d0
datetime DomenicaDa(int anno,int mese,int d0)
  {
   for(int d=d0; d<d0+7; d++)
     {
      MqlDateTime m; m.year=anno; m.mon=mese; m.day=d; m.hour=12; m.min=0; m.sec=0;
      datetime t=StructToTime(m);
      MqlDateTime c; TimeToStruct(t,c);
      if(c.day_of_week==0) return t;
     }
   return 0;
  }

// secondi da SOTTRARRE all'etichetta FTMO per ottenere l'ora BCM
int Shift(const datetime t)
  {
   MqlDateTime m; TimeToStruct(t,m);
   datetime s=DomenicaDa(m.year,3,8);   // seconda domenica di marzo
   datetime e=DomenicaDa(m.year,11,1);  // prima domenica di novembre
   if(t>=s && t<e) return 7200;
   return 3600;
  }

bool Scrivi(const string dst,MqlRates &r[],const int n)
  {
   if(dst=="") return true;
   if(CustomRatesReplace(dst,r[0].time,r[n-1].time,r)<0) { Riga("  ERRORE: CustomRatesReplace "+dst+" err="+IntegerToString(GetLastError())); return false; }
   return true;
  }

bool LeggiAnno(const string file,long &barre,datetime &prima,datetime &ultima,long &saltate,long &riempite,long &agg)
  {
   barre=0; prima=0; ultima=0; saltate=0; riempite=0; agg=0;
   int h=FileOpen(file,FILE_READ|FILE_TXT|FILE_ANSI|FILE_COMMON);
   if(h==INVALID_HANDLE) { Riga("  NON TROVATO: "+file+" (Common\\Files) err="+IntegerToString(GetLastError())); return false; }
   string intest=FileReadString(h);
   MqlRates r[];
   ArrayResize(r,100000);
   int n=0;
   datetime ult=0;
   while(!FileIsEnding(h))
     {
      string riga=FileReadString(h);
      if(StringLen(riga)<10) continue;
      string f[];
      if(StringSplit(riga,';',f)<7) { saltate++; continue; }
      datetime t=StringToTime(f[0]);
      if(t<=0) { saltate++; continue; }
      MqlDateTime mq; TimeToStruct(t,mq);
      long tv=StringToInteger(f[5]);
      if(mq.hour==0 && mq.min==0 && tv>2000) { agg++; continue; }   // riga aggregata giornaliera finta
      t-=Shift(t);
      if(t<=ult) { saltate++; continue; }
      ult=t;
      r[n].time=t;
      r[n].open=StringToDouble(f[1]);
      r[n].high=StringToDouble(f[2]);
      r[n].low=StringToDouble(f[3]);
      r[n].close=StringToDouble(f[4]);
      r[n].tick_volume=tv;
      int sp=(int)StringToInteger(f[6]);
      if(sp<=0) { sp=InpSpreadFill; riempite++; }
      r[n].spread=sp;
      r[n].real_volume=0;
      n++;
      if(prima==0) prima=t;
      if(n==100000)
        {
         if(!Scrivi(InpDst,r,n) || !Scrivi(InpDst0,r,n)) { FileClose(h); return false; }
         barre+=n; n=0;
        }
     }
   FileClose(h);
   if(n>0)
     {
      MqlRates q[];
      ArrayResize(q,n);
      for(int i=0;i<n;i++) q[i]=r[i];
      if(!Scrivi(InpDst,q,n) || !Scrivi(InpDst0,q,n)) return false;
      barre+=n;
     }
   ultima=ult;
   return (barre>0);
  }

// informativo: ore (BCM) con il range medio piu alto nei giorni feriali di un mese
void InfoOre(const string dst,const int anno,const int mese)
  {
   MqlDateTime a; a.year=anno; a.mon=mese; a.day=1; a.hour=0; a.min=0; a.sec=0;
   datetime t0=StructToTime(a);
   MqlRates r[];
   int c=CopyRates(dst,PERIOD_M1,t0,t0+31*86400,r);
   if(c<=0) { Riga("  info ore "+IntegerToString(anno)+"-"+StringFormat("%02d",mese)+": nessuna barra"); return; }
   double somma[24]; int cnt[24];
   ArrayInitialize(somma,0.0); ArrayInitialize(cnt,0);
   for(int i=0;i<c;i++)
     {
      MqlDateTime m; TimeToStruct(r[i].time,m);
      if(m.mon!=mese || m.day_of_week==0 || m.day_of_week==6) continue;
      if(r[i].close<=0) continue;
      somma[m.hour]+=(r[i].high-r[i].low)/r[i].close*10000.0;
      cnt[m.hour]++;
     }
   int b1=-1,b2=-1;
   double v1=-1,v2=-1;
   for(int h2=0;h2<24;h2++)
     {
      if(cnt[h2]<50) continue;
      double v=somma[h2]/cnt[h2];
      if(v>v1) { b2=b1; v2=v1; b1=h2; v1=v; }
      else if(v>v2) { b2=h2; v2=v; }
     }
   Riga("  info ore "+IntegerToString(anno)+"-"+StringFormat("%02d",mese)+": barre="+IntegerToString(c)+" ore (BCM) con il range medio piu alto: "+IntegerToString(b1)+" ("+DoubleToString(v1,1)+" bp) e "+IntegerToString(b2)+" ("+DoubleToString(v2,1)+" bp)");
  }

void Prop(const string s,const bool swap)
  {
   bool ok=true;
   ok=CustomSymbolSetInteger(s,SYMBOL_DIGITS,2) && ok;
   ok=CustomSymbolSetDouble(s,SYMBOL_TRADE_CONTRACT_SIZE,1.0) && ok;
   ok=CustomSymbolSetDouble(s,SYMBOL_TRADE_TICK_SIZE,0.01) && ok;
   ok=CustomSymbolSetDouble(s,SYMBOL_VOLUME_MIN,0.01) && ok;
   ok=CustomSymbolSetDouble(s,SYMBOL_VOLUME_STEP,0.01) && ok;
   ok=CustomSymbolSetDouble(s,SYMBOL_VOLUME_MAX,100.0) && ok;
   ok=CustomSymbolSetInteger(s,SYMBOL_TRADE_STOPS_LEVEL,0) && ok;
   ok=CustomSymbolSetInteger(s,SYMBOL_TRADE_FREEZE_LEVEL,0) && ok;
   ok=CustomSymbolSetInteger(s,SYMBOL_TRADE_CALC_MODE,SYMBOL_CALC_MODE_CFD) && ok;
   ok=CustomSymbolSetString(s,SYMBOL_CURRENCY_BASE,"BTC") && ok;
   ok=CustomSymbolSetString(s,SYMBOL_CURRENCY_PROFIT,"USD") && ok;
   ok=CustomSymbolSetString(s,SYMBOL_CURRENCY_MARGIN,"USD") && ok;
   if(swap && InpSwapPct>0.0)
     {
      ok=CustomSymbolSetInteger(s,SYMBOL_SWAP_MODE,SYMBOL_SWAP_MODE_INTEREST_CURRENT) && ok;
      ok=CustomSymbolSetDouble(s,SYMBOL_SWAP_LONG,-InpSwapPct) && ok;
      ok=CustomSymbolSetDouble(s,SYMBOL_SWAP_SHORT,-InpSwapPct) && ok;
      ok=CustomSymbolSetInteger(s,SYMBOL_SWAP_ROLLOVER3DAYS,FRIDAY) && ok;
     }
   else
     {
      ok=CustomSymbolSetInteger(s,SYMBOL_SWAP_MODE,SYMBOL_SWAP_MODE_DISABLED) && ok;
      ok=CustomSymbolSetDouble(s,SYMBOL_SWAP_LONG,0.0) && ok;
      ok=CustomSymbolSetDouble(s,SYMBOL_SWAP_SHORT,0.0) && ok;
     }
   bool okS=true;
   for(int d=0;d<7;d++)
     {
      okS=CustomSymbolSetSessionQuote(s,(ENUM_DAY_OF_WEEK)d,0,(datetime)0,(datetime)86400) && okS;
      okS=CustomSymbolSetSessionTrade(s,(ENUM_DAY_OF_WEEK)d,0,(datetime)0,(datetime)86400) && okS;
     }
   if(!okS)
     {
      okS=true;
      for(int d=0;d<7;d++)
        {
         okS=CustomSymbolSetSessionQuote(s,(ENUM_DAY_OF_WEEK)d,0,(datetime)0,(datetime)86399) && okS;
         okS=CustomSymbolSetSessionTrade(s,(ENUM_DAY_OF_WEEK)d,0,(datetime)0,(datetime)86399) && okS;
        }
      Riga("  sessioni: 24:00 rifiutato, usato 23:59:59 (ok="+(okS?"si":"NO")+")");
     }
   CustomSymbolSetString(s,SYMBOL_DESCRIPTION,"ABTG BTCUSD FTMO importato dai CSV M1, orario BCM (solo tester)");
   SymbolSelect(s,true);
   datetime f1=0,t1=0;
   bool sess=SymbolInfoSessionTrade(s,SATURDAY,0,f1,t1);
   Riga("  "+s+": impostazioni_ok="+(ok?"si":"NO")+" sessioni_ok="+(okS?"si":"NO")+" digits="+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_DIGITS))
        +" tick_size="+DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_TICK_SIZE),8)
        +" tick_value="+DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_TICK_VALUE),8)
        +" contract="+DoubleToString(SymbolInfoDouble(s,SYMBOL_TRADE_CONTRACT_SIZE),2)
        +" vol_min/step/max="+DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_MIN),2)+"/"+DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_STEP),2)+"/"+DoubleToString(SymbolInfoDouble(s,SYMBOL_VOLUME_MAX),2)
        +" calc_mode="+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_TRADE_CALC_MODE))
        +" swap_mode="+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_SWAP_MODE))
        +" swap_long="+DoubleToString(SymbolInfoDouble(s,SYMBOL_SWAP_LONG),2)
        +" swap_short="+DoubleToString(SymbolInfoDouble(s,SYMBOL_SWAP_SHORT),2)
        +" sabato_sessione="+(sess?(IntegerToString((int)f1)+"-"+IntegerToString((int)t1)):"nessuna")
        +" stops_level="+IntegerToString((int)SymbolInfoInteger(s,SYMBOL_TRADE_STOPS_LEVEL)));
  }

bool Prepara(const string s,const bool swap)
  {
   bool cd=false;
   if(SymbolExist(s,cd))
     {
      if(!cd) { Riga("PROBLEMI;"+s+" esiste ed e un simbolo del broker: non lo tocco"); return false; }
      Riga("il simbolo "+s+" esiste gia: lo aggiorno (barre cancellate e reimportate)");
     }
   else
     {
      if(!CustomSymbolCreate(s,"",InpTemplate)) { Riga("PROBLEMI;CustomSymbolCreate "+s+" err="+IntegerToString(GetLastError())); return false; }
     }
   SymbolSelect(s,true);
   Prop(s,swap);
   CustomRatesDelete(s,D'2000.01.01',D'2035.01.01');
   return true;
  }

void OnStart()
  {
   ArrayResize(g_righe,0);
   Riga("IMPORT M1 BTCUSD FTMO -> "+InpDst+(InpDst0!=""?" e "+InpDst0:"")+" (template "+InpTemplate+") - "+TimeToString(TimeLocal(),TIME_DATE|TIME_SECONDS)+" ora locale");
   int problemi=0, ok=0;
   bool custom=false;
   if(!SymbolExist(InpTemplate,custom)) { Riga("PROBLEMI;template "+InpTemplate+" NON ESISTE"); problemi++; }
   else
     {
      if(!Prepara(InpDst,true)) problemi++;
      if(InpDst0!="" && !Prepara(InpDst0,false)) problemi++;
     }
   if(problemi==0)
     {
      string anni[];
      int n=StringSplit(InpYears,',',anni);
      for(int i=0;i<n;i++)
        {
         string file=InpPrefix+anni[i]+".csv";
         long b,sa,ri,ag; datetime p,u;
         Riga("--- "+file);
         bool e=LeggiAnno(file,b,p,u,sa,ri,ag);
         if(e) { ok++; g_agg+=ag; Riga("  OK;"+file+";barre="+IntegerToString((int)b)+";prima="+TimeToString(p,TIME_DATE|TIME_MINUTES)+";ultima="+TimeToString(u,TIME_DATE|TIME_MINUTES)+";saltate="+IntegerToString((int)sa)+";aggregati_00:00_scartati="+IntegerToString((int)ag)+";spread_riempiti="+IntegerToString((int)ri)); }
         else { problemi++; Riga("  PROBLEMI;"+file); }
        }
      if(ok>0)
        {
         InfoOre(InpDst,2023,1);
         InfoOre(InpDst,2023,7);
         InfoOre(InpDst,2025,1);
         InfoOre(InpDst,2025,7);
        }
     }
   Riga("RIEPILOGO: anni_ok="+IntegerToString(ok)+" aggregati_scartati="+IntegerToString((int)g_agg)+" problemi="+IntegerToString(problemi));
   int hf=FileOpen(F_FINE,FILE_WRITE|FILE_TXT|FILE_ANSI|FILE_COMMON);
   if(hf!=INVALID_HANDLE)
     {
      for(int i=0;i<ArraySize(g_righe);i++) FileWriteString(hf,g_righe[i]+"\r\n");
      FileClose(hf);
     }
   Chiudi();
  }
//+------------------------------------------------------------------+
