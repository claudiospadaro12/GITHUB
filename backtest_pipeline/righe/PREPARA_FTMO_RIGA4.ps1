# MARCATORE_PREPARA_FTMO_RIGA4_v2
# PER IL VPS (terminale FTMO della challenge, di solito C:\FTMO_P4). Fa DUE cose:
#  A) copia in MQL5\Presets gli 8 set della "riga 4" (SHA256 verificati sul commit inchiodato; copia .bak se esiste un file diverso con lo stesso nome);
#  B) CONTROLLA (sola lettura): motore UBS presente, simboli, EA attaccati (input contro il preset), Guardian, FestiviGuard, giornale Esperti.
# NON chiude il terminale, NON tocca ordini/posizioni/conto, NON attacca ne stacca EA, NON compila nulla. Uso: incollare la riga corta nel PowerShell del VPS.
$ErrorActionPreference='Continue'
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ try { $fs=New-Object IO.FileStream($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try { $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() } } catch { return '' }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; if($null -eq $t){ return '' }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
function Uguale($a,$b){ $x=0.0; $y=0.0; $ci=[Globalization.CultureInfo]::InvariantCulture; if([double]::TryParse($a,[Globalization.NumberStyles]::Float,$ci,[ref]$x) -and [double]::TryParse($b,[Globalization.NumberStyles]::Float,$ci,[ref]$y)){ return ([Math]::Abs($x-$y) -lt 0.000000001) }; return ($a.Trim().Trim('"') -ieq $b.Trim().Trim('"')) }
function LeggiSet($p){ $h=@{}; foreach($l in ((Leggi $p) -split "`r?`n")){ $l=$l.Trim(); if($l.Length -eq 0 -or $l.StartsWith(';')){ continue }; $i=$l.IndexOf('='); if($i -gt 0){ $h[$l.Substring(0,$i)]=$l.Substring($i+1).Split('|')[0] } }; return $h }
function InLista($lista,$m){ foreach($p in ($lista -split ',')){ $p=$p.Trim().Trim('"'); if($p -match '^(\d+)-(\d+)$'){ if($m -ge [int64]$Matches[1] -and $m -le [int64]$Matches[2]){ return $true } } elseif($p -match '^\d+$'){ if([int64]$p -eq $m){ return $true } } }; return $false }

# ---------- terminale FTMO ----------
$DATI=$env:FTMO_DATI
if(-not $DATI){ $def=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756'; if(Test-Path -LiteralPath (Join-Path $def 'MQL5')){ $DATI=$def } }
if(-not $DATI){ $baseT=Join-Path $env:APPDATA 'MetaQuotes\Terminal'; $c=New-Object System.Collections.Generic.List[object]
  foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $ip=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim(); if($ip -match 'FTMO'){ $c.Add([pscustomobject]@{Inst=$ip;Dati=$o.FullName}) } } }
  if($c.Count -eq 1){ $DATI=$c[0].Dati } elseif($c.Count -gt 1){ for($i=0;$i -lt $c.Count;$i++){ Write-Host (' [' + $i + '] ' + $c[$i].Inst) }; $s=Read-Host 'Numero del terminale della CHALLENGE'; if($s -match '^\d+$' -and [int]$s -lt $c.Count){ $DATI=$c[[int]$s].Dati } } }
if(-not $DATI -or -not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host 'MI FERMO: non trovo il terminale FTMO su questo computer. Imposta $env:FTMO_DATI con la sua cartella dati (dammi il percorso e ti preparo la riga).' -ForegroundColor Red; return }
Dire ('RIGA 4 FTMO  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$of=Join-Path $DATI 'origin.txt'; if(Test-Path -LiteralPath $of){ Dire ('terminale: ' + (((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim())) Gray }

# ---------- A) copia dei set ----------
Dire '' White
Dire 'A) COPIA DEI SET in MQL5\Presets' Cyan
$PIN='f0549cd547632e1cddcbf2695907a547fc422b09'
$SET=@(
 @('1_GoldenZoe_FTMO_rischio0.5.set','2C11B52F98CD023A6FC266D8EDA9A2DA69B89AE20EF71FAAF2B244E2485D259A'),
 @('2_GoldenArtu_FTMO_rischio0.9.set','42E5E544B96F172CF3D26BDE407C6350E2903D648F793B4AA828A5FCFF1A756E'),
 @('3_ClauBigben_FTMO_rischio0.5.set','BF6F49DDA0844D28AD5C0ABF206222B7BE9AFD2D4632E75363A648BC9654F7C1'),
 @('4_GoldichiClau_FTMO_rischio0.15.set','53C723E71A67DAAF10F2F391D687B7AA80C25714C65B94A8105893F6855EF3E7'),
 @('5_Guardian_v118_FTMO.set','915B75EEF47362C17167D17D9B4954BA15D86A711FE89B468DEE0EDEB232E812'),
 @('6_GoldenEmily_MEDIO_FTMO.set','B74F190A77C76210DAAEEC75B4410B95B13D23725BA5A9CE219308439616A814'),
 @('7_YenZoe_MEDIO_FTMO.set','160375ED3EB3B0C8B74387DF496E8C66D2271D5BFD6E700DE55E00B4DA7C5D5C'),
 @('8_DowCla_MEDIO_FTMO.set','04953ABB3405AF978E019246BA1850260856FBAA022368F1BE5F0D7704F168EF'))
$W=Join-Path $env:TEMP 'ftmo_riga4'; New-Item -ItemType Directory -Force -Path $W | Out-Null; $okDl=$true
foreach($f in $SET){ $tmp=Join-Path $W $f[0]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  try { irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/forward_demo/FTMO_COMBO_7EA_RIGA4/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp } catch { Dire ('  ERRORE scaricando ' + $f[0] + ': ' + $_.Exception.Message) Red; $okDl=$false; continue }
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $f[1]){ Dire ('  SHA256 DIVERSO ' + $f[0] + ': ' + $H) Red; $okDl=$false } }
if(-not $okDl){ Dire 'MI FERMO: download o SHA256 non validi, non ho copiato nulla.' Red }
else { $pd=Join-Path $DATI 'MQL5\Presets'; New-Item -ItemType Directory -Force -Path $pd | Out-Null
  foreach($f in $SET){ $dst=Join-Path $pd $f[0]; $tmp=Join-Path $W $f[0]
    if((Test-Path -LiteralPath $dst) -and ((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $f[1])){ Dire ('  gia presente e identico  ' + $f[0]) Gray; continue }
    if(Test-Path -LiteralPath $dst){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss')) -Force; Dire ('  (copia .bak del file preesistente diverso) ' + $f[0]) Yellow }
    Copy-Item -LiteralPath $tmp -Destination $dst -Force; Dire ('  COPIATO  ' + $f[0]) Green } }

# ---------- B) controlli (sola lettura) ----------
Dire '' White
Dire 'B1) EA E MOTORE UBS NEL TERMINALE (MQL5\Experts)' Cyan
$ex=Join-Path $DATI 'MQL5\Experts'
foreach($n in @('GoldenZoe_H4','GoldenArtu','ClauBigben','GoldichiClau')){ $p=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter ($n + '.ex5') -ErrorAction SilentlyContinue | Select-Object -First 1); if($p.Count -gt 0){ Dire ('  OK     ' + $n + '.ex5   (' + $p[0].FullName.Substring($DATI.Length) + ')') Green } else { Dire ('  MANCA  ' + $n + '.ex5') Red } }
$ubs=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter 'Ultimate_Breakout*.ex5' -ErrorAction SilentlyContinue)
if($ubs.Count -eq 0){ Dire '  MANCA  il motore UBS (Ultimate_Breakout_EA*.ex5): senza non partono GoldenEmily, YenZoe e DowCla. Non e nel repo (e di Wim): va messo da te in MQL5\Experts (area clienti / MQL5 Market).' Red }
else { foreach($u in $ubs){ Dire ('  UBS    ' + $u.FullName.Substring($DATI.Length) + '   ' + [Math]::Round($u.Length/1024) + ' KB  SHA256 ' + (Get-FileHash -LiteralPath $u.FullName -Algorithm SHA256).Hash.Substring(0,12) + '  (' + $u.LastWriteTime.ToString('yyyy-MM-dd') + ')') Green } }
foreach($n in @('ABTG_Guardian_v118','ABTG_FestiviGuard')){ $p=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter ($n + '.ex5') -ErrorAction SilentlyContinue | Select-Object -First 1); if($p.Count -gt 0){ Dire ('  OK     ' + $n + '.ex5') Green } else { Dire ('  MANCA  ' + $n + '.ex5  (riga INSTALLA_FTMO_GUARDIAN / INSTALLA_FESTIVI_GUARD)') Yellow } }

Dire '' White
Dire 'B2) SIMBOLI (cartelle storico del terminale: indizio, NON prova del tick size)' Cyan
foreach($s in @('XAUUSD','GBPUSD','USDJPY','US30.cash')){ $f=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'bases') -Directory -Recurse -Filter $s -ErrorAction SilentlyContinue | Where-Object { $_.FullName -match '\\history\\' } | Select-Object -First 1)
  if($f.Count -gt 0){ Dire ('  vista cartella storico  ' + $s) Green } else { Dire ('  NON vista cartella storico  ' + $s + '  (apri una volta il grafico; poi controlla in Specifiche del simbolo tick size e stop level)') Yellow } }

Dire '' White
Dire 'B3) EA ATTACCATI AI GRAFICI (dai profili salvati: un grafico nuovo puo comparire solo dopo qualche minuto o alla chiusura del terminale)' Cyan
$ch=@(); $dirP=Join-Path $DATI 'Profiles\Charts'
foreach($f in @(Get-ChildItem -LiteralPath $dirP -Recurse -Filter '*.chr' -ErrorAction SilentlyContinue)){ $tx=Leggi $f.FullName
  $sym=''; $pt=-1; $ps=0; $inE=$false; $inI=$false; $nm=''; $inp=@{}
  foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim()
    if($l -eq '<expert>'){ $inE=$true; continue }; if($l -eq '</expert>'){ $inE=$false; continue }
    if($inE){ if($l -eq '<inputs>'){ $inI=$true; continue }; if($l -eq '</inputs>'){ $inI=$false; continue }
      if($inI){ $i=$l.IndexOf('='); if($i -gt 0){ $inp[$l.Substring(0,$i)]=$l.Substring($i+1) } } elseif($l.StartsWith('name=') -and $nm -eq ''){ $nm=$l.Substring(5) } }
    else { if($l.StartsWith('symbol=') -and $sym -eq ''){ $sym=$l.Substring(7) }; if($l.StartsWith('period_type=') -and $pt -lt 0){ $pt=[int]$l.Substring(12) }; if($l.StartsWith('period_size=') -and $ps -eq 0){ $ps=[int]$l.Substring(12) } } }
  $tfl=''; if($pt -ge 0){ $tfl=@('M','H','D','W','MN')[[Math]::Min($pt,4)] + $ps }
  if($nm -ne ''){ $ch += [pscustomobject]@{Sim=$sym; Tf=$tfl; Ea=$nm; Inp=$inp} } }
if($ch.Count -eq 0){ Dire '  Nessun EA trovato nei profili salvati (normale se li hai attaccati da poco: ricontrolla tra qualche minuto o dopo aver chiuso il terminale).' Yellow }
foreach($c in $ch){ $mg=$c.Inp['InpMagic']; if(-not $mg){ $mg=$c.Inp['EA_MagicNumber'] }; Dire ('  grafico ' + $c.Sim + ' ' + $c.Tf + '  ->  ' + $c.Ea + '   magic ' + $mg) Gray }
Dire '' White
$ATT=@(
 @{lab='GoldenZoe';     ea='GoldenZoe_H4'; mg='';       set='1_GoldenZoe_FTMO_rischio0.5.set';     sim='XAUUSD';    tf='H4'},
 @{lab='GoldenArtu';    ea='GoldenArtu';   mg='';       set='2_GoldenArtu_FTMO_rischio0.9.set';    sim='XAUUSD';    tf='H1'},
 @{lab='ClauBigben';    ea='ClauBigben';   mg='';       set='3_ClauBigben_FTMO_rischio0.5.set';    sim='GBPUSD';    tf='H4'},
 @{lab='GoldichiClau';  ea='GoldichiClau'; mg='';       set='4_GoldichiClau_FTMO_rischio0.15.set'; sim='XAUUSD';    tf='H1'},
 @{lab='Guardian';      ea='ABTG_Guardian_v118'; mg=''; set='5_Guardian_v118_FTMO.set';            sim='';          tf=''},
 @{lab='GoldenEmily';   ea='';             mg='982062'; set='6_GoldenEmily_MEDIO_FTMO.set';        sim='XAUUSD';    tf='H1'},
 @{lab='YenZoe';        ea='';             mg='983012'; set='7_YenZoe_MEDIO_FTMO.set';             sim='USDJPY';    tf='D1'},
 @{lab='DowCla';        ea='';             mg='984012'; set='8_DowCla_MEDIO_FTMO.set';             sim='US30.cash'; tf='M15'})
$nOk=0
foreach($a in $ATT){
  if($a.mg -ne ''){ $m=@($ch | Where-Object { $_.Inp['EA_MagicNumber'] -and ($_.Inp['EA_MagicNumber'].Split('|')[0] -eq $a.mg) }) } else { $m=@($ch | Where-Object { $_.Ea -like ('*' + $a.ea + '*') }) }
  if($m.Count -eq 0){ Dire ('  NON ATTACCATO  ' + $a.lab + $(if($a.sim){'  (atteso su ' + $a.sim + ' ' + $a.tf + ')'}else{''})) Yellow; continue }
  if($m.Count -gt 1){ Dire ('  DOPPIO  ' + $a.lab + ' su ' + $m.Count + ' grafici: ne deve restare UNO solo') Red }
  $c=$m[0]; $ok=$true
  if($a.sim -and $c.Sim -ne $a.sim){ Dire ('  SIMBOLO SBAGLIATO  ' + $a.lab + ' su ' + $c.Sim + ' (atteso ' + $a.sim + ')') Red; $ok=$false }
  if($a.tf -and $a.lab -ne 'GoldenZoe' -and $c.Tf -ne $a.tf){ Dire ('  TIMEFRAME  ' + $a.lab + ' su ' + $c.Tf + ' (atteso ' + $a.tf + ')') Red; $ok=$false }
  $pS=Join-Path $DATI ('MQL5\Presets\' + $a.set); $nd=0
  if(Test-Path -LiteralPath $pS){ $S=LeggiSet $pS
    foreach($k in $S.Keys){ if($S[$k].StartsWith('-')){ continue }
      if(-not $c.Inp.ContainsKey($k)){ $nd++; if($nd -le 6){ Dire ('  INPUT MANCANTE  ' + $a.lab + ': ' + $k + ' (preset ' + $S[$k] + ')') Yellow }; $ok=$false }
      elseif(-not (Uguale $c.Inp[$k].Split('|')[0] $S[$k])){ $nd++; if($nd -le 6){ Dire ('  INPUT DIVERSO   ' + $a.lab + ': ' + $k + ' = ' + $c.Inp[$k].Split('|')[0] + '  (preset ' + $S[$k] + ')') Red }; $ok=$false } }
    if($nd -gt 6){ Dire ('  ... altri ' + ($nd-6) + ' input diversi/mancanti per ' + $a.lab) Red } }
  else { Dire ('  preset non trovato in Presets: ' + $a.set) Red; $ok=$false }
  if($ok){ Dire ('  OK  ' + $a.lab + ' su ' + $c.Sim + ' ' + $c.Tf + ': tutti gli input uguali al preset ' + $a.set) Green; $nOk++ } }
foreach($c in $ch){ if(@('Gold_Ichimoku_TK_ATR_EA','EAF_RSIPB_GBPUSD_H') -contains $c.Ea){ Dire ('  VECCHIO NOME ancora attaccato: ' + $c.Ea + ' su ' + $c.Sim + ' ' + $c.Tf) Red } }
# FestiviGuard: i magic della riga 4 sono coperti?
$fg=@($ch | Where-Object { $_.Ea -like '*FestiviGuard*' })
Dire '' White
if($fg.Count -eq 0){ Dire '  FestiviGuard NON attaccato (serve prima del 24/12: giorni festivi). Magic da coprire: 976302, 982062, 983012, 984012 + 972321, 974311, 979101.' Yellow }
else { $mo=$fg[0].Inp['InpMagicOro']; $mt=$fg[0].Inp['InpMagicTutti']; if(-not $mo){ $mo='' }; if(-not $mt){ $mt='' }; Dire ('  FestiviGuard attaccato: InpMagicOro=' + $mo + ' | InpMagicTutti=' + $mt + ' | InpSoloLog=' + $fg[0].Inp['InpSoloLog']) Gray
  foreach($m in @(972321,974311,976302,979101,982062,983012,984012)){ if((InLista $mo $m) -or (InLista $mt $m)){ Dire ('    coperto  ' + $m) Green } else { Dire ('    NON coperto  ' + $m + '  -> aggiungilo agli input di FestiviGuard') Red } } }

Dire '' White
Dire 'B4) GIORNALE ESPERTI (ultimo file in MQL5\Logs)' Cyan
$lg=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1)
if($lg.Count -eq 0){ Dire '  Nessun file di log trovato.' Yellow } else { $righe=@((Leggi $lg[0].FullName) -split "`r?`n"); Dire ('  file ' + $lg[0].Name + ' (' + $righe.Count + ' righe)') Gray
  $ev=@($righe | Where-Object { $_ -match 'loaded successfully|ClauBigben|GoldichiClau|GoldenZoe|GoldenArtu|Guardian|Festivi|Ultimate|Emily|YenZoe|DowCla' } | Select-Object -Last 16); foreach($x in $ev){ Dire ('  ' + $x.Trim()) Gray }
  $er=@($righe | Where-Object { $_ -match 'error|failed|invalid|cannot|not allowed|disabled|stops|licen|rifiut' } | Select-Object -Last 8); if($er.Count -gt 0){ Dire '  --- righe con possibili errori (ultime 8) ---' Yellow; foreach($x in $er){ Dire ('  ' + $x.Trim()) Yellow } } else { Dire '  nessuna riga con errori evidenti' Green } }
Dire '' White
Dire ('RIEPILOGO: EA/Guardian a posto ' + $nOk + ' su 8 (quelli NON ATTACCATI sono normali finche non li carichi). Controlla ancora a mano: Algo Trading acceso, sorriso sul grafico, ora server = ora italiana + 1. Carica gli EA nuovi UNO ALLA VOLTA (Emily, poi YenZoe, poi DowCla) e rilancia questa riga dopo ognuno.') Cyan
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_RIGA4_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (report riga 4)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
