//+------------------------------------------------------------------+
//|                                       ABTG_ImportM1Custom.mq5    |
//|  v1.00 (02/12/2026) -- NESSUN ORDINE. NON COMPILATA da agenti.   |
//|  Importa i CSV M1 esportati dal terminale FTMO (formato          |
//|  time;open;high;low;close;tickvol;spread, ora del server FTMO)   |
//|  in un simbolo PERSONALIZZATO del terminale BCM, clonato da un   |
//|  simbolo gia esistente (U30USD_T: tick size 0,01). L'orario viene|
//|  convertito dal server FTMO (= ora di New York + 7 ore, misurato |
//|  sui dati: apertura Dow 16:30 tutto l'anno da ott. 2019) al      |
//|  server BCM (GMT+1 fisso): -1 ora con l'ora solare USA, -2 ore   |
//|  con l'ora legale USA (da seconda domenica di marzo alla prima   |
//|  di novembre; confine alla domenica ore 12:00 dell'etichetta).   |
//|  Spread a 0 nel CSV (2020-21) = valore fisso InpSpreadFill.      |
//|  I CSV stanno in Common\Files (FILE_COMMON). Output:             |
//|  ABTG_IMPORT_PROGRESSO.txt e ABTG_IMPORT_FINE.txt (Common).      |
//+------------------------------------------------------------------+
#property script_show_inputs
#property version "1.00"

input string InpPrefix   = "ABTG_M1_US30.cash_"; // nome file = prefisso + anno + .csv
input string InpYears    = "2020,2021,2022,2023,2024,2025,2026";
input string InpTemplate = "U30USD_T";          // simbolo da cui copiare le proprieta
input string InpDst      = "US30F_T";           // simbolo personalizzato da creare/aggiornare
input int    InpSpreadFill = 180;               // spread (punti da 0,01) dove il CSV ha 0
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

bool LeggiAnno(const string file,const string dst,long &barre,datetime &prima,datetime &ultima,long &saltate,long &riempite)
  {
   barre=0; prima=0; ultima=0; saltate=0; riempite=0;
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
      t-=Shift(t);
      if(t<=ult) { saltate++; continue; }
      ult=t;
      r[n].time=t;
      r[n].open=StringToDouble(f[1]);
      r[n].high=StringToDouble(f[2]);
      r[n].low=StringToDouble(f[3]);
      r[n].close=StringToDouble(f[4]);
      r[n].tick_volume=StringToInteger(f[5]);
      int sp=(int)StringToInteger(f[6]);
      if(sp<=0) { sp=InpSpreadFill; riempite++; }
      r[n].spread=sp;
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

// controllo orologio: giorni in cui il minuto di massimo volume (12:00-19:00) e quello atteso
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
   Riga("  controllo orologio "+IntegerToString(anno)+"-"+StringFormat("%02d",mese)+": minuto di massimo volume = "+StringFormat("%02d:%02d",ora,minuto)+" in "+IntegerToString(ok)+" giorni su "+IntegerToString(giorni)+" (atteso: apertura Dow nell'orario del server BCM)");
  }

void OnStart()
  {
   ArrayResize(g_righe,0);
   Riga("IMPORT M1 -> "+InpDst+" (template "+InpTemplate+") - "+TimeToString(TimeLocal(),TIME_DATE|TIME_SECONDS)+" ora locale");
   int problemi=0, ok=0;
   bool custom=false;
   if(!SymbolExist(InpTemplate,custom)) { Riga("PROBLEMI;template "+InpTemplate+" NON ESISTE"); problemi++; }
   else
     {
      bool cd=false;
      if(SymbolExist(InpDst,cd))
        {
         if(!cd) { Riga("PROBLEMI;"+InpDst+" esiste ed e un simbolo del broker: non lo tocco"); problemi++; }
         else Riga("il simbolo "+InpDst+" esiste gia: lo aggiorno (barre cancellate e reimportate)");
        }
      else
        {
         if(!CustomSymbolCreate(InpDst,"",InpTemplate)) { Riga("PROBLEMI;CustomSymbolCreate err="+IntegerToString(GetLastError())); problemi++; }
        }
     }
   if(problemi==0)
     {
      SymbolSelect(InpDst,true);
      int dg=(int)SymbolInfoInteger(InpDst,SYMBOL_DIGITS);
      if(dg!=2) { CustomSymbolSetInteger(InpDst,SYMBOL_DIGITS,2); }
      CustomSymbolSetString(InpDst,SYMBOL_DESCRIPTION,"ABTG US30.cash FTMO importato dai CSV M1, orario BCM (solo tester)");
      Riga("proprieta: digits="+IntegerToString((int)SymbolInfoInteger(InpDst,SYMBOL_DIGITS))+" (template "+IntegerToString(dg)+") tick_size="+DoubleToString(SymbolInfoDouble(InpDst,SYMBOL_TRADE_TICK_SIZE),8)+" tick_value="+DoubleToString(SymbolInfoDouble(InpDst,SYMBOL_TRADE_TICK_VALUE),8)+" contract="+DoubleToString(SymbolInfoDouble(InpDst,SYMBOL_TRADE_CONTRACT_SIZE),2)+" stops_level="+IntegerToString((int)SymbolInfoInteger(InpDst,SYMBOL_TRADE_STOPS_LEVEL)));
      CustomRatesDelete(InpDst,D'2000.01.01',D'2035.01.01');
      string anni[];
      int n=StringSplit(InpYears,',',anni);
      for(int i=0;i<n;i++)
        {
         string file=InpPrefix+anni[i]+".csv";
         long b,sa,ri; datetime p,u;
         Riga("--- "+file);
         bool e=LeggiAnno(file,InpDst,b,p,u,sa,ri);
         if(e) { ok++; Riga("  OK;"+file+";barre="+IntegerToString((int)b)+";prima="+TimeToString(p,TIME_DATE|TIME_MINUTES)+";ultima="+TimeToString(u,TIME_DATE|TIME_MINUTES)+";saltate="+IntegerToString((int)sa)+";spread_riempiti="+IntegerToString((int)ri)); }
         else { problemi++; Riga("  PROBLEMI;"+file); }
        }
      if(ok>0)
        {
         ControlloOrologio(InpDst,2024,1,15,30);
         ControlloOrologio(InpDst,2024,7,14,30);
         ControlloOrologio(InpDst,2025,1,15,30);
         ControlloOrologio(InpDst,2025,7,14,30);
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
