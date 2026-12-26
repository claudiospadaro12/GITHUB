//+------------------------------------------------------------------+
//|                                           ABTG_ImportM1NY.mq5    |
//|  v1.00 (09/12/2026) -- NESSUN ORDINE. NON COMPILATA da agenti.   |
//|  Importa i CSV M1 degli indici USA (NASUSD_M1_<anno>.csv e       |
//|  SPXUSD_M1_<anno>.csv: Time,Open,High,Low,Close,Volume, ora di   |
//|  NEW YORK con il cambio d'ora: apertura cash sempre 09:30,       |
//|  verificato sui dati 2013-2025) in simboli PERSONALIZZATI del    |
//|  terminale BCM, clonati dai simboli _T esistenti (tick size 0,01)|
//|  L'orario e convertito al server BCM (GMT+1 fisso):              |
//|  +6 ore con l'ora solare USA, +5 ore con l'ora legale USA        |
//|  (dalla seconda domenica di marzo alla prima di novembre; confine|
//|  alla domenica ore 12:00 dell'etichetta: il mercato riapre alle  |
//|  18:00 NY, dopo il cambio).                                      |
//|  Il CSV non ha spread: valore fisso = mediana dello spread delle |
//|  barre del simbolo template (barre native BCM dal 26/09/2024),   |
//|  oppure InpSpreadFill se > 0. Il volume del CSV e 0: il volume   |
//|  tick e un indicatore di attivita = escursione in punti.         |
//|  I CSV stanno in Common\Files (FILE_COMMON). Output:             |
//|  ABTG_IMPORT_PROGRESSO.txt e ABTG_IMPORT_FINE.txt (Common).      |
//+------------------------------------------------------------------+
#property script_show_inputs
#property version "1.04"

// elenco lavori: prefisso file | simbolo template | simbolo da creare ; ...   (max 255 caratteri)
// v1.01: quarto campo facoltativo per QUEL lavoro (prefisso|template|dst|spread): numero = spread fisso in punti (vince su InpSpreadFill); "p0.0825" = spread proporzionale = 0,0825% della chiusura di ogni barra
// v1.02: campi facoltativi dal quarto in poi, in qualsiasi ordine: numero = spread fisso (punti); pX = spread proporzionale (% della chiusura);
//        xK = moltiplicatore dei PREZZI (open/high/low/close x K; serve a una prova di scala: stesse barre ma prezzo "di oggi"; il volume tick resta
//        calcolato sull escursione NON scalata; lo spread in punti NON viene scalato); yA-B (o yA) = anni DI QUEL lavoro (al posto di InpYears)
// v1.03: flag facoltativi dal quarto campo: d = il file e nel formato Dukascopy-node (timestamp in ms UTC,open,high,low,close,volume): ora BCM = UTC+1 fisso,
//        nessuna conversione NY; s = sessioni di quote/trade piene (domenica-venerdi 00:00-24:00, sabato chiuso) cosi il tester non blocca le barre importate;
//        w = swap DISATTIVATO sul simbolo creato (lo swap di oggi su prezzi vecchi falserebbe i netti); con d il controllo orologio di apertura USA e sostituito dal controllo EIA (mercoledi)
// v1.04: flag u (con d) = controllo orologio di apertura USA (massima escursione 15:30 BCM in inverno, 14:30 in estate) al posto del controllo EIA: serve per gli indici USA di Dukascopy
input string InpJobs     = "NASUSD_M1_|NASUSD_T|NASUSD_F_T;SPXUSD_M1_|SPXUSD_T|SPXUSD_F_T";
input string InpYears    = "2012,2013,2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024,2025,2026";
input int    InpSpreadFill = 0;           // punti; 0 = automatico (mediana dello spread del template)
input int    InpSpreadFallback = 150;     // punti, se il template non ha spread leggibile
input double InpVolMax = 0.0;       // v1.01: se > 0 imposta SYMBOL_VOLUME_MAX del simbolo creato (solo personalizzati)
input bool   InpChiudiTerminale = false;

const string F_PROGRESSO = "ABTG_IMPORT_PROGRESSO.txt";
const string F_FINE      = "ABTG_IMPORT_FINE.txt";
string g_righe[];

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

// n-esima domenica a partire dal giorno d0 del mese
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

// secondi da AGGIUNGERE all'etichetta New York per ottenere l'ora BCM (GMT+1 fisso)
int Shift(const datetime t)
  {
   MqlDateTime m; TimeToStruct(t,m);
   datetime s=DomenicaDa(m.year,3,8);   // seconda domenica di marzo, ore 12:00
   datetime e=DomenicaDa(m.year,11,1);  // prima domenica di novembre, ore 12:00
   if(t>=s && t<e) return 5*3600;       // ora legale USA: NY = GMT-4, BCM = GMT+1
   return 6*3600;                       // ora solare USA: NY = GMT-5
  }

// mediana dello spread delle barre M1 del template (solo spread > 0)
int SpreadAuto(const string tpl)
  {
   MqlRates q[];
   int c=CopyRates(tpl,PERIOD_M1,D'2024.09.01',TimeCurrent(),q);
   if(c<=0) return 0;
   int v[];
   int n=0;
   ArrayResize(v,c);
   for(int i=0;i<c;i++) if(q[i].spread>0) { v[n]=q[i].spread; n++; }
   if(n<1000) return 0;
   ArrayResize(v,n);
   ArraySort(v);
   return v[n/2];
  }

double g_spPct=0.0;
bool g_duka=false, g_sess=false, g_noswap=false, g_usa=false;
double g_mult=1.0;   // v1.02: moltiplicatore dei prezzi   // v1.01: se > 0 lo spread di ogni barra = chiusura * g_spPct / 100 / punto (spread proporzionale al prezzo)
bool LeggiAnno(const string file,const string dst,const int spread,const double punto,const int digits,long &barre,datetime &prima,datetime &ultima,long &saltate)
  {
   barre=0; prima=0; ultima=0; saltate=0;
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
      if(StringSplit(riga,',',f)<5) { saltate++; continue; }
      datetime t=0;
      if(g_duka) { long ms=StringToInteger(f[0]); if(ms<=0) { saltate++; continue; } t=(datetime)(ms/1000)+3600; }
      else { t=StringToTime(f[0]); if(t<=0) { saltate++; continue; } t+=Shift(t); }
      if(t<=ult) { saltate++; continue; }
      ult=t;
      double o0=StringToDouble(f[1]), hi0=StringToDouble(f[2]), lo0=StringToDouble(f[3]);
      double o=NormalizeDouble(o0*g_mult,digits);
      double hi=NormalizeDouble(hi0*g_mult,digits);
      double lo=NormalizeDouble(lo0*g_mult,digits);
      double cl=NormalizeDouble(StringToDouble(f[4])*g_mult,digits);
      if(o<=0 || hi<lo) { saltate++; continue; }
      r[n].time=t;
      r[n].open=o; r[n].high=hi; r[n].low=lo; r[n].close=cl;
      long tv=(long)MathRound((hi0-lo0)/punto);   // escursione NON scalata
      if(tv<1) tv=1;
      r[n].tick_volume=tv;
      r[n].spread=(g_spPct>0.0 ? (int)MathMax(1.0,MathRound(cl*g_spPct/100.0/punto)) : spread);
      r[n].real_volume=0;
      n++;
      if(prima==0) prima=t;
      if(n==100000)
        {
         if(CustomRatesReplace(dst,r[0].time,r[n-1].time,r)<0) { Riga("  ERRORE: CustomRatesReplace err="+IntegerToString(GetLastError())); FileClose(h); return false; }
         barre+=n; n=0;
        }
     }
   FileClose(h);
   if(n>0)
     {
      MqlRates q[];
      ArrayResize(q,n);
      for(int i=0;i<n;i++) q[i]=r[i];
      if(CustomRatesReplace(dst,q[0].time,q[n-1].time,q)<0) { Riga("  ERRORE: CustomRatesReplace err="+IntegerToString(GetLastError())); return false; }
      barre+=n;
     }
   ultima=ult;
   return (barre>0);
  }

// controllo orologio: giorni in cui il minuto di massima escursione (12:00-19:00 BCM) e quello atteso
void ControlloOrologio(const string dst,const int anno,const int mese,const int ora,const int minuto)
  {
   MqlDateTime a; a.year=anno; a.mon=mese; a.day=1; a.hour=0; a.min=0; a.sec=0;
   datetime t0=StructToTime(a);
   datetime t1=t0+31*86400;
   MqlRates r[];
   int c=CopyRates(dst,PERIOD_M1,t0,t1,r);
   if(c<=0) { Riga("  controllo orologio "+IntegerToString(anno)+"-"+IntegerToString(mese)+": nessuna barra"); return; }
   int giorni=0, ok=0;
   long maxv=-1; datetime tmax=0; int gcur=-1;
   for(int i=0;i<=c;i++)
     {
      int g=-1;
      if(i<c) { MqlDateTime m; TimeToStruct(r[i].time,m); g=m.day; if(m.mon!=mese) g=-2; }
      if(i==c || g!=gcur)
        {
         if(gcur>0 && tmax>0)
           {
            MqlDateTime mm; TimeToStruct(tmax,mm);
            giorni++;
            if(mm.hour==ora && mm.min==minuto) ok++;
           }
         maxv=-1; tmax=0; gcur=g;
        }
      if(i<c && g>0)
        {
         MqlDateTime m2; TimeToStruct(r[i].time,m2);
         int mn=m2.hour*60+m2.min;
         if(mn>=12*60 && mn<19*60 && r[i].tick_volume>maxv) { maxv=r[i].tick_volume; tmax=r[i].time; }
        }
     }
   Riga("  controllo orologio "+dst+" "+IntegerToString(anno)+"-"+StringFormat("%02d",mese)+": minuto di massima escursione = "+StringFormat("%02d:%02d",ora,minuto)+" in "+IntegerToString(ok)+" giorni su "+IntegerToString(giorni)+" (atteso: apertura cash USA in ora BCM; qualche giorno di dati macro alle 08:30 NY puo battere l'apertura)");
  }

// v1.03: controllo orologio per il petrolio: nei mercoledi del mese il minuto di massima escursione tra 14:00 e 18:00 BCM = report scorte EIA (10:30 New York) = 16:30 BCM con ora solare USA, 15:30 con ora legale
void ControlloEIA(const string dst,const int anno,const int mese)
  {
   MqlDateTime a; a.year=anno; a.mon=mese; a.day=1; a.hour=0; a.min=0; a.sec=0;
   datetime t0=StructToTime(a);
   MqlRates r[];
   int c=CopyRates(dst,PERIOD_M1,t0,t0+31*86400,r);
   if(c<=0) { Riga("  controllo EIA "+IntegerToString(anno)+"-"+IntegerToString(mese)+": nessuna barra"); return; }
   int giorni=0, ok=0, ok1=0, gcur=-1;
   long maxv=-1; datetime tmax=0;
   for(int i=0;i<=c;i++)
     {
      int g=-1; bool mer=false;
      if(i<c) { MqlDateTime m; TimeToStruct(r[i].time,m); g=m.day; mer=(m.day_of_week==3); if(m.mon!=mese) g=-2; }
      if(i==c || g!=gcur)
        {
         if(gcur>0 && tmax>0)
           {
            MqlDateTime mm; TimeToStruct(tmax,mm);
            datetime dm=tmax; int sh=Shift(dm-3600);   // New York = BCM - sh (sh = 6 h solare, 5 h legale)
            int attesaMin=(10*60+30)+sh/60;
            int mnm=mm.hour*60+mm.min;
            giorni++;
            if(mnm==attesaMin) ok++;
            if(MathAbs(mnm-attesaMin)<=5) ok1++;
           }
         maxv=-1; tmax=0; gcur=g;
        }
      if(i<c && g>0)
        {
         MqlDateTime m2; TimeToStruct(r[i].time,m2);
         int mn=m2.hour*60+m2.min;
         if(m2.day_of_week==3 && mn>=14*60 && mn<18*60 && r[i].tick_volume>maxv) { maxv=r[i].tick_volume; tmax=r[i].time; }
        }
     }
   Riga("  controllo EIA "+dst+" "+IntegerToString(anno)+"-"+StringFormat("%02d",mese)+": minuto di massima escursione dei mercoledi 14:00-18:00 BCM = 10:30 NY esatto in "+IntegerToString(ok)+" mercoledi su "+IntegerToString(giorni)+" (entro 5 minuti: "+IntegerToString(ok1)+"); atteso 16:30 BCM con ora solare USA, 15:30 con ora legale");
  }

void OnStart()
  {
   ArrayResize(g_righe,0);
   Riga("IMPORT M1 v1.03 (ora New York -> BCM) - "+TimeToString(TimeLocal(),TIME_DATE|TIME_SECONDS)+" ora locale");
   int problemi=0, ok=0;
   string jobs[];
   int nj=StringSplit(InpJobs,';',jobs);
   string anni[];
   int na=StringSplit(InpYears,',',anni);
   for(int j=0;j<nj;j++)
     {
      string p[];
      if(StringSplit(jobs[j],'|',p)<3) { Riga("PROBLEMI;lavoro non valido: "+jobs[j]); problemi++; continue; }
      string prefisso=p[0], tpl=p[1], dst=p[2];
      int spJob=0; g_spPct=0.0; g_mult=1.0; g_duka=false; g_sess=false; g_noswap=false; g_usa=false;
      string anniJob[]; int naJob=0;
      for(int q=3;q<ArraySize(p);q++)
        {
         string c0=StringSubstr(p[q],0,1);
         if(c0=="p") g_spPct=StringToDouble(StringSubstr(p[q],1));
         else if(c0=="x") g_mult=StringToDouble(StringSubstr(p[q],1));
         else if(p[q]=="d") g_duka=true;
         else if(p[q]=="s") g_sess=true;
         else if(p[q]=="w") g_noswap=true;
         else if(p[q]=="u") g_usa=true;
         else if(c0=="y")
           {
            string yr=StringSubstr(p[q],1); string ab[];
            int nab=StringSplit(yr,'-',ab);
            int y0=(int)StringToInteger(ab[0]); int y1=(nab>=2 ? (int)StringToInteger(ab[1]) : y0);
            ArrayResize(anniJob,0);
            for(int y=y0;y<=y1;y++) { ArrayResize(anniJob,ArraySize(anniJob)+1); anniJob[ArraySize(anniJob)-1]=IntegerToString(y); }
            naJob=ArraySize(anniJob);
           }
         else spJob=(int)StringToInteger(p[q]);
        }
      if(g_mult<=0.0) g_mult=1.0;
      if(g_mult!=1.0) Riga("PROVA DI SCALA: i prezzi dei CSV sono moltiplicati per "+DoubleToString(g_mult,2)+" (barre sintetiche, NON prezzi reali); spread in punti NON scalato");
      Riga("=== "+dst+" (template "+tpl+", file "+prefisso+"<anno>.csv)");
      bool custom=false;
      if(!SymbolExist(tpl,custom)) { Riga("PROBLEMI;template "+tpl+" NON ESISTE"); problemi++; continue; }
      bool cd=false;
      if(SymbolExist(dst,cd))
        {
         if(!cd) { Riga("PROBLEMI;"+dst+" esiste ed e un simbolo del broker: non lo tocco"); problemi++; continue; }
         Riga("il simbolo "+dst+" esiste gia: lo aggiorno (barre cancellate e reimportate)");
        }
      else
        {
         if(!CustomSymbolCreate(dst,"",tpl)) { Riga("PROBLEMI;CustomSymbolCreate err="+IntegerToString(GetLastError())); problemi++; continue; }
        }
      SymbolSelect(tpl,true);
      SymbolSelect(dst,true);
      CustomSymbolSetString(dst,SYMBOL_DESCRIPTION,"ABTG "+prefisso+" importato dai CSV M1 (ora NY -> BCM), solo tester");
      if(g_sess)
        {
         for(int dw=0; dw<=5; dw++)
           {
            bool a1=CustomSymbolSetSessionQuote(dst,(ENUM_DAY_OF_WEEK)dw,0,0,86400);
            bool a2=CustomSymbolSetSessionTrade(dst,(ENUM_DAY_OF_WEEK)dw,0,0,86400);
            if(!a1 || !a2) { Riga("PROBLEMI;sessioni giorno "+IntegerToString(dw)+" err="+IntegerToString(GetLastError())); problemi++; }
           }
         Riga("sessioni: quote e trade piene da domenica a venerdi (00:00-24:00)");
        }
      if(g_noswap)
        {
         if(!CustomSymbolSetInteger(dst,SYMBOL_SWAP_MODE,SYMBOL_SWAP_MODE_DISABLED)) { Riga("PROBLEMI;swap mode err="+IntegerToString(GetLastError())); problemi++; }
         else Riga("swap DISATTIVATO sul simbolo creato (da stimare a parte dalle durate)");
        }
      int dg=(int)SymbolInfoInteger(dst,SYMBOL_DIGITS);
      double pt=SymbolInfoDouble(dst,SYMBOL_POINT);
      Riga("proprieta: digits="+IntegerToString(dg)+" point="+DoubleToString(pt,8)+" tick_size="+DoubleToString(SymbolInfoDouble(dst,SYMBOL_TRADE_TICK_SIZE),8)+" tick_value="+DoubleToString(SymbolInfoDouble(dst,SYMBOL_TRADE_TICK_VALUE),8)+" contract="+DoubleToString(SymbolInfoDouble(dst,SYMBOL_TRADE_CONTRACT_SIZE),2)+" stops_level="+IntegerToString((int)SymbolInfoInteger(dst,SYMBOL_TRADE_STOPS_LEVEL)));
      if(InpVolMax>0.0 && !CustomSymbolSetDouble(dst,SYMBOL_VOLUME_MAX,InpVolMax)) { Riga("PROBLEMI;volume max err="+IntegerToString(GetLastError())); problemi++; }
      Riga("volume min/step/max = "+DoubleToString(SymbolInfoDouble(dst,SYMBOL_VOLUME_MIN),2)+" / "+DoubleToString(SymbolInfoDouble(dst,SYMBOL_VOLUME_STEP),2)+" / "+DoubleToString(SymbolInfoDouble(dst,SYMBOL_VOLUME_MAX),2));
      int sp=(spJob>0?spJob:InpSpreadFill);
      if(g_spPct>0.0) { sp=1; Riga("spread: PROPORZIONALE al prezzo = "+DoubleToString(g_spPct,4)+"% della chiusura di ogni barra (punti = chiusura*pct/100/point)"); }
      if(sp<=0)
        {
         sp=SpreadAuto(tpl);
         if(sp<=0) { sp=InpSpreadFallback; Riga("spread: template senza dati leggibili, uso il valore di ripiego "+IntegerToString(sp)+" punti"); }
         else Riga("spread: mediana del template = "+IntegerToString(sp)+" punti ("+DoubleToString(sp*pt,2)+" unita di prezzo)");
        }
      else if(g_spPct<=0.0) Riga("spread: valore fisso da input = "+IntegerToString(sp)+" punti");
      CustomRatesDelete(dst,D'2000.01.01',D'2035.01.01');
      int okj=0;
      int nAnniUsati=(naJob>0 ? naJob : na);
      for(int i=0;i<nAnniUsati;i++)
        {
         string file=prefisso+(naJob>0 ? anniJob[i] : anni[i])+".csv";
         long b,sa; datetime pr,u;
         Riga("--- "+file);
         bool e=LeggiAnno(file,dst,sp,pt,dg,b,pr,u,sa);
         if(e) { okj++; Riga("  OK;"+file+";barre="+IntegerToString((int)b)+";prima="+TimeToString(pr,TIME_DATE|TIME_MINUTES)+";ultima="+TimeToString(u,TIME_DATE|TIME_MINUTES)+";saltate="+IntegerToString((int)sa)); }
         else { problemi++; Riga("  PROBLEMI;"+file); }
        }
      ok+=okj;
      if(okj>0 && g_duka && g_usa)
        {
         int yu=(naJob>0 ? (int)StringToInteger(anniJob[naJob-1]) : 2025);
         ControlloOrologio(dst,yu,1,15,30);
         ControlloOrologio(dst,yu,7,14,30);
         ControlloOrologio(dst,yu-1,10,14,30);
         ControlloOrologio(dst,yu-1,12,15,30);
        }
      else if(okj>0 && g_duka)
        {
         int ya2=(naJob>0 ? (int)StringToInteger(anniJob[naJob-1]) : 2025);
         ControlloEIA(dst,ya2-1,1);
         ControlloEIA(dst,ya2-1,7);
         ControlloEIA(dst,ya2,1);
         ControlloEIA(dst,ya2,7);
        }
      else if(okj>0)
        {
         if(naJob>0)
           {
            int ya=(int)StringToInteger(anniJob[naJob-1]);
            ControlloOrologio(dst,ya,1,15,30);
            ControlloOrologio(dst,ya,7,14,30);
           }
         else
           {
            ControlloOrologio(dst,2016,1,15,30);
            ControlloOrologio(dst,2016,7,14,30);
            ControlloOrologio(dst,2019,1,15,30);
            ControlloOrologio(dst,2019,7,14,30);
            ControlloOrologio(dst,2025,1,15,30);
            ControlloOrologio(dst,2025,7,14,30);
           }
        }
     }
   Riga("RIEPILOGO: anni_ok="+IntegerToString(ok)+" problemi="+IntegerToString(problemi));
   int hf=FileOpen(F_FINE,FILE_WRITE|FILE_TXT|FILE_ANSI|FILE_COMMON);
   if(hf!=INVALID_HANDLE)
     {
      for(int i=0;i<ArraySize(g_righe);i++) FileWriteString(hf,g_righe[i]+"\r\n");
      FileClose(hf);
     }
   Chiudi();
  }
//+------------------------------------------------------------------+
