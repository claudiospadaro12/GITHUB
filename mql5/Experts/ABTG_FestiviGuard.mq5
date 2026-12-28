//+------------------------------------------------------------------+
//| ABTG_FestiviGuard v1.09  (28/12/2026)                             |
//| Chiude posizioni e cancella ordini pendenti dei magic indicati    |
//| nei giorni di festivita in cui il mercato dell'oro chiude in      |
//| anticipo o per piu di 2 ore (regola FTMO Standard: nessuna        |
//| posizione oltre le pause di mercato > 2 h).                       |
//| NON apre mai ordini. Legge Common\Files\abtg_festivi_calendario.csv|
//| riga: data(aaaa.mm.gg);ora_server(hh:mm);ambito(ORO|TUTTI);nota   |
//| NON compilato ne collaudato dall'autore.                           |
//+------------------------------------------------------------------+
#property copyright "ABTG"
#property version   "1.09"
#property strict
#include <Trade\Trade.mqh>

input string InpCalendario    = "abtg_festivi_calendario.csv"; // file in Common\Files
input string InpMagicOro      = "972321-972323,974311,979101,982011-982063,984011-984013,985011-985013,992011-992083,993011-993013,993021-993023,994011-994013,995011-995013,995021-995023,995031-995033,996011-996013,997011-997013"; // magic dell'ambito ORO (liste e intervalli)
input string InpMagicTutti    = "976302,983011-983013,998011-998013";         // magic aggiuntivi dell'ambito TUTTI (forex/indici europei): ClauBigben, YenZoe, DaxZoe
input bool   InpTocca_Manuali = false;                          // true = chiude anche le posizioni senza magic (manuali)
input int    InpSecondi       = 5;                              // controllo ogni N secondi
input bool   InpSoloLog       = false;                          // true = non chiude nulla, scrive solo nel giornale

CTrade   trade;
datetime g_cal_d[]; int g_cal_m[]; string g_cal_s[]; string g_cal_n[]; int g_nCal = 0;
long     g_oroLo[], g_oroHi[], g_tuLo[], g_tuHi[];
datetime g_ultimoGiorno = 0; datetime g_ultimaAzione = 0; int g_chiuse = 0;

void ParseMagic(const string s, long &lo[], long &hi[])
{
   ArrayResize(lo, 0); ArrayResize(hi, 0);
   string parts[]; int n = StringSplit(s, ',', parts);
   for(int i = 0; i < n; i++)
   {
      string p = parts[i]; StringTrimLeft(p); StringTrimRight(p); if(p == "") continue;
      int k = StringFind(p, "-");
      long a, b;
      if(k > 0) { a = StringToInteger(StringSubstr(p, 0, k)); b = StringToInteger(StringSubstr(p, k + 1)); }
      else { a = StringToInteger(p); b = a; }
      int m = ArraySize(lo); ArrayResize(lo, m + 1); ArrayResize(hi, m + 1); lo[m] = a; hi[m] = b;
   }
}
bool InList(const long magic, const long &lo[], const long &hi[])
{
   for(int i = 0; i < ArraySize(lo); i++) if(magic >= lo[i] && magic <= hi[i]) return true;
   return false;
}
bool LoadCalendar()
{
   g_nCal = 0;
   int h = FileOpen(InpCalendario, FILE_READ | FILE_TXT | FILE_ANSI | FILE_COMMON);
   if(h == INVALID_HANDLE) { Print("FESTIVI: calendario NON trovato in Common\\Files: ", InpCalendario); return false; }
   while(!FileIsEnding(h))
   {
      string line = FileReadString(h); StringTrimLeft(line); StringTrimRight(line);
      if(line == "" || StringGetCharacter(line, 0) == '#') continue;
      string f[]; if(StringSplit(line, ';', f) < 3) continue;
      string dd = f[0]; StringReplace(dd, "-", ".");
      datetime d = StringToTime(dd + " 00:00"); if(d == 0) continue;
      string hm[]; if(StringSplit(f[1], ':', hm) < 2) continue;
      int mins = (int)StringToInteger(hm[0]) * 60 + (int)StringToInteger(hm[1]);
      ArrayResize(g_cal_d, g_nCal + 1); ArrayResize(g_cal_m, g_nCal + 1); ArrayResize(g_cal_s, g_nCal + 1); ArrayResize(g_cal_n, g_nCal + 1);
      g_cal_d[g_nCal] = d; g_cal_m[g_nCal] = mins; g_cal_s[g_nCal] = f[2]; g_cal_n[g_nCal] = (ArraySize(f) > 3 ? f[3] : "");
      g_nCal++;
   }
   FileClose(h);
   PrintFormat("FESTIVI: %d giorni nel calendario", g_nCal);
   return g_nCal > 0;
}
bool Ambito(const long magic, const string scope)
{
   if(magic == 0) return InpTocca_Manuali;
   if(InList(magic, g_oroLo, g_oroHi)) return true;                       // l'oro e' sempre incluso
   if(scope == "TUTTI" && InList(magic, g_tuLo, g_tuHi)) return true;     // forex solo nei giorni TUTTI
   return false;
}
void Appiattisci(const string scope, const string nota)
{
   int n = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong t = PositionGetTicket(i); if(t == 0 || !PositionSelectByTicket(t)) continue;
      long mg = PositionGetInteger(POSITION_MAGIC); if(!Ambito(mg, scope)) continue;
      string sy = PositionGetString(POSITION_SYMBOL);
      if(InpSoloLog) { PrintFormat("FESTIVI (solo log): chiuderei #%I64u %s magic %I64d (%s)", t, sy, mg, nota); n++; continue; }
      if(trade.PositionClose(t)) { n++; PrintFormat("FESTIVI: chiusa #%I64u %s magic %I64d (%s)", t, sy, mg, nota); }
      else PrintFormat("FESTIVI: chiusura FALLITA #%I64u %s err %d %s", t, sy, GetLastError(), trade.ResultRetcodeDescription());
   }
   for(int i = OrdersTotal() - 1; i >= 0; i--)
   {
      ulong t = OrderGetTicket(i); if(t == 0) continue;
      long mg = OrderGetInteger(ORDER_MAGIC); if(!Ambito(mg, scope)) continue;
      if(InpSoloLog) { PrintFormat("FESTIVI (solo log): cancellerei ordine #%I64u magic %I64d", t, mg); n++; continue; }
      if(trade.OrderDelete(t)) { n++; PrintFormat("FESTIVI: cancellato ordine #%I64u magic %I64d (%s)", t, mg, nota); }
   }
   g_chiuse += n;
}
void Controlla()
{
   datetime now = TimeTradeServer(); MqlDateTime s; TimeToStruct(now, s);
   datetime oggi = now - (s.hour * 3600 + s.min * 60 + s.sec);
   int mins = s.hour * 60 + s.min;
   for(int i = 0; i < g_nCal; i++)
   {
      if(g_cal_d[i] != oggi) continue;
      if(mins < g_cal_m[i]) { Comment("FestiviGuard: oggi festivo (", g_cal_n[i], "): chiusura alle ", StringFormat("%02d:%02d", g_cal_m[i] / 60, g_cal_m[i] % 60), " ora server"); return; }
      if(g_ultimoGiorno != oggi) { g_ultimoGiorno = oggi; PrintFormat("FESTIVI: AZIONE %s ambito %s ore %02d:%02d (%s)", TimeToString(oggi, TIME_DATE), g_cal_s[i], s.hour, s.min, g_cal_n[i]); }
      if(now - g_ultimaAzione >= InpSecondi) { g_ultimaAzione = now; Appiattisci(g_cal_s[i], g_cal_n[i]); }
      Comment("FestiviGuard: ATTIVO (", g_cal_n[i], "), tutto chiuso e nessun ordine pendente fino a fine giornata");
      return;
   }
   // prossimo giorno in calendario
   for(int i = 0; i < g_nCal; i++) if(g_cal_d[i] >= oggi) { Comment("FestiviGuard: prossimo giorno ", TimeToString(g_cal_d[i], TIME_DATE), " ", g_cal_n[i]); return; }
   Comment("FestiviGuard: nessun festivo in calendario: AGGIORNARE il file ", InpCalendario);
}
int OnInit()
{
   ParseMagic(InpMagicOro, g_oroLo, g_oroHi); ParseMagic(InpMagicTutti, g_tuLo, g_tuHi);
   trade.SetDeviationInPoints(50);
   LoadCalendar();
   EventSetTimer(MathMax(1, InpSecondi));
   Print("FESTIVI: avviato v1.09. SoloLog=", InpSoloLog, " ToccaManuali=", InpTocca_Manuali);
   return INIT_SUCCEEDED;
}
void OnDeinit(const int r) { EventKillTimer(); Comment(""); }
void OnTimer() { if(g_nCal == 0 && !LoadCalendar()) return; Controlla(); }
void OnTick() {}
