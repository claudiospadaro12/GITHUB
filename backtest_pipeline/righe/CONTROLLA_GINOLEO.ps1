# MARCATORE_CONTROLLA_GINOLEO_v1
# SOLA LETTURA, per il VPS dove gira il terminale del conto REALE BCM 10105439. Non tocca ordini, EA, grafici, password. Trova il grafico di GinoLeoPro (magic 989012), confronta TUTTI i suoi Input con il set del repo (GinoLeoPro_REALE.set, KillPending true), mette in evidenza i parametri del venerdi/fusi orari e legge nel giornale Esperti cosa e successo il venerdi sera e nel weekend sui grafici XAUUSD D1. Scrive un referto in Desktop\ABTG_RISULTATI.
$ErrorActionPreference='Continue'
$CONTO='10105439'
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ try { $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() } } catch { return '' }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'') }
function ParseEA($tx){ $inE=$false; $inI=$false; $nm=''; $inp=@{}
  foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim()
    if($l -eq '<expert>'){ $inE=$true; continue }; if($l -eq '</expert>'){ $inE=$false; continue }
    if($inE){ if($l -eq '<inputs>'){ $inI=$true; continue }; if($l -eq '</inputs>'){ $inI=$false; continue }
      if($inI){ $i=$l.IndexOf('='); if($i -gt 0){ $inp[$l.Substring(0,$i)]=$l.Substring($i+1) } } elseif($l.StartsWith('name=') -and $nm -eq ''){ $nm=$l.Substring(5) } } }
  return [pscustomobject]@{Ea=$nm;Inp=$inp} }
function Num($s){ $v=0.0; if([double]::TryParse(([string]$s).Trim(),[Globalization.NumberStyles]::Float,[Globalization.CultureInfo]::InvariantCulture,[ref]$v)){ return $v } else { return [double]::NaN } }
$DATI=$env:BCM_DATI
if(-not $DATI){
  $cand=New-Object System.Collections.Generic.List[object]
  $base=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
  if(Test-Path -LiteralPath $base){ foreach($dd in Get-ChildItem -LiteralPath $base -Directory -ErrorAction SilentlyContinue){ if(Test-Path -LiteralPath (Join-Path $dd.FullName 'config')){ $inst=''; $of=Join-Path $dd.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $inst=((Leggi $of) -replace "[\r\n]",'').Trim().TrimEnd('\') }; $cand.Add([pscustomobject]@{Dati=$dd.FullName;Inst=$inst;Portabile=$false}) } } }
  foreach($exe in Get-ChildItem -Path 'C:\' -Filter 'terminal64.exe' -Recurse -Depth 3 -ErrorAction SilentlyContinue){ $dr=$exe.DirectoryName; if($dr -like '*\Program Files*'){ continue }; if(Test-Path -LiteralPath (Join-Path $dr 'config')){ $cand.Add([pscustomobject]@{Dati=$dr;Inst=$dr;Portabile=$true}) } }
  $ok=@(); foreach($c in $cand){ $hit=$false
    foreach($ci in (Join-Path $c.Dati 'config\common.ini'),(Join-Path $c.Dati 'Config\common.ini')){ if(Test-Path -LiteralPath $ci){ if((Leggi $ci) -match ('Login\s*=\s*' + $CONTO)){ $hit=$true } } }
    if(-not $hit){ foreach($lg in (Get-ChildItem -LiteralPath (Join-Path $c.Dati 'logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 6)){ if((Leggi $lg.FullName) -match ("'" + $CONTO + "'")){ $hit=$true; break } } }
    if($hit -and (Test-Path -LiteralPath (Join-Path $c.Dati 'MQL5'))){ $ok += $c } }
  if($ok.Count -eq 0){ Write-Host ('MI FERMO: nessun terminale con il conto ' + $CONTO + ' e cartella MQL5 su questo PC. Se sei sul PC sbagliato, lancia la riga sul VPS; oppure imposta $env:BCM_DATI con la cartella dati del terminale reale.') -ForegroundColor Red; return }
  $DATI=$ok[0].Dati }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + '\MQL5') -ForegroundColor Red; return }
Dire ('CONTROLLO GINOLEOPRO SUL CONTO REALE ' + $CONTO + '  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
# --- grafici: fonte 1 fotografia ABTG_DumpCharts (< 20 min), fonte 2 profili .chr
$ch=@(); $fonte=''
$idx=Join-Path $DATI 'MQL5\Files\ABTG_DUMP_INDEX.csv'
if(Test-Path -LiteralPath $idx){ $eta=[int]((Get-Date)-(Get-Item -LiteralPath $idx).LastWriteTime).TotalMinutes
  if($eta -le 20){ $fonte='fotografia ABTG_DumpCharts di ' + $eta + ' minuti fa (affidabile)'
    $dirT=@((Join-Path $DATI 'MQL5\Profiles\Templates'),(Join-Path $DATI 'Profiles\Templates'))
    foreach($riga in ((Leggi $idx) -split "`r?`n" | Select-Object -Skip 1)){ $f=$riga -split ';'; if($f.Count -lt 6){ continue }
      $tp=$null; foreach($d in $dirT){ $cc=Join-Path $d $f[4]; if(Test-Path -LiteralPath $cc){ $tp=$cc; break } }; if(-not $tp){ continue }
      $e=ParseEA (Leggi $tp); if($e.Ea -ne ''){ $ch += [pscustomobject]@{Sim=$f[2];Tf=($f[3] -replace '^PERIOD_','');Ea=$e.Ea;Inp=$e.Inp} } } } }
if($fonte -eq ''){ $fonte='profili salvati (.chr): un grafico appena cambiato puo comparire vecchio finche MT5 non salva il profilo (chiudere il terminale lo salva)'
  $pfl=''; foreach($pci in (Join-Path $DATI 'config\common.ini'),(Join-Path $DATI 'Config\common.ini')){ if(Test-Path -LiteralPath $pci){ $pm=[regex]::Match((Leggi $pci),'(?im)^\s*ProfileLast\s*=\s*(.+?)\s*$'); if($pm.Success){ $pfl=$pm.Groups[1].Value } } }
  $dirsC=@((Join-Path $DATI 'MQL5\Profiles\Charts'),(Join-Path $DATI 'Profiles\Charts')) | Where-Object { Test-Path -LiteralPath $_ }
  if($pfl -ne ''){ $dirsC=@($dirsC | ForEach-Object { Join-Path $_ $pfl } | Where-Object { Test-Path -LiteralPath $_ }); $fonte=$fonte + ' - profilo corrente: ' + $pfl } else { $fonte=$fonte + ' - profilo corrente NON noto: leggo tutti i profili (possibili doppioni)' }
  foreach($fl in @(Get-ChildItem -LiteralPath $dirsC -Recurse -Filter '*.chr' -ErrorAction SilentlyContinue)){ $tx=Leggi $fl.FullName
    $sym=''; $pt=-1; $ps=0
    foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim(); if($l.StartsWith('symbol=') -and $sym -eq ''){ $sym=$l.Substring(7) }; if($l.StartsWith('period_type=') -and $pt -lt 0){ $pt=[int]$l.Substring(12) }; if($l.StartsWith('period_size=') -and $ps -eq 0){ $ps=[int]$l.Substring(12) } }
    $tfl=''; if($pt -ge 0){ $tfl=@('M','H','D','W','MN')[[Math]::Min($pt,4)] + $ps }
    $e=ParseEA $tx; if($e.Ea -ne ''){ $ch += [pscustomobject]@{Sim=$sym;Tf=$tfl;Ea=$e.Ea;Inp=$e.Inp} } } }
Dire ('Fonte grafici: ' + $fonte) Gray
Dire ('Grafici con un EA: ' + $ch.Count) Gray
function Magic($inp){ $m=$inp['EA_MagicNumber']; if(-not $m){ $m=$inp['ST1_MagicNumber'] }; if(-not $m){ $m=$inp['InpMagic'] }; return [string]$m }
foreach($g in $ch){ Dire ('  ' + $g.Sim.PadRight(10) + $g.Tf.PadRight(5) + $g.Ea.PadRight(34) + ' magic ' + (Magic $g.Inp)) Gray }
$MG='989012'
$PINSET='9493f4c70916c28becab6a16f7669fed72755083'; $SHAS='A03004543C18F5FF2165F0C4CFF43F0E019E0CDA781A5C49A5FD44ACEEC274C9'
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
Dire '' White
$gl=@($ch | Where-Object { (Magic $_.Inp) -eq $MG })
if($gl.Count -eq 0){
  Dire ('GRAFICO NON TROVATO: nessun EA con magic ' + $MG + ' nella fonte letta. Magic presenti: ' + (($ch | ForEach-Object { Magic $_.Inp }) -join ', ')) Red
  Dire 'Se il grafico c e, chiudi e riapri il terminale (salva il profilo) oppure lancia ABTG_DumpCharts e rilancia la riga entro 20 minuti.' Yellow }
else {
  if($gl.Count -gt 1){ Dire ('ATTENZIONE: ' + $gl.Count + ' grafici con magic ' + $MG + ' (ordini doppi!)') Red }
  $gc=$gl[0]
  Dire ('Grafico trovato: ' + $gc.Sim + ' ' + $gc.Tf + '   EA ' + $gc.Ea + '   (atteso XAUUSD D1, Ultimate_Breakout_EA_FES)') Cyan
  # --- set di riferimento dal repo
  $tmpSet=Join-Path $env:TEMP 'GinoLeoPro_REALE.set'; Remove-Item -LiteralPath $tmpSet -Force -ErrorAction SilentlyContinue
  $setOk=$false
  try { irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PINSET + '/forward_demo/CONTO_REALE_P3/GinoLeoPro_REALE.set?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmpSet
        $hSet=(Get-FileHash -LiteralPath $tmpSet -Algorithm SHA256).Hash.ToUpperInvariant()
        if($hSet -eq $SHAS){ $setOk=$true } else { Dire ('SET DI RIFERIMENTO CON SHA256 DIVERSO (' + $hSet + '): non lo uso.') Red } } catch { Dire ('Non riesco a scaricare il set di riferimento: ' + $_.Exception.Message) Red }
  $setKV=[ordered]@{}
  if($setOk){ $txSet=[Text.Encoding]::Unicode.GetString([IO.File]::ReadAllBytes($tmpSet)).TrimStart([char]0xFEFF)
    foreach($ln in ($txSet -split "`r?`n")){ $ln=$ln.Trim(); $ix=$ln.IndexOf('='); if($ix -le 0){ continue }; $kk=$ln.Substring(0,$ix); if($kk -like 'breaker*'){ continue }
      $vv=$ln.Substring($ix+1); $jx=$vv.IndexOf('||'); if($jx -ge 0){ $vv=$vv.Substring(0,$jx) }; $setKV[$kk]=$vv.Trim() } }
  $chiave=@('EA_MagicNumber','EA_Comment','ForceSymbol','Risk','StartLots','AdjustLotsizeToVariableValues','VirtualSL_Safety_Hardstop_dist','UseTradingTimeZones','KillPending','KillOpen','Time_Source','RNG_TimeZone','MondayStart','MondayEnd','FridayStart','FridayEnd','SaturdayStart','SaturdayEnd','SundayStart','SundayEnd')
  foreach($kk2 in @($setKV.Keys)){ if(($kk2 -match '(?i)gmt|offset') -and ($chiave -notcontains $kk2)){ $chiave += $kk2 } }
  Dire '' White; Dire 'PARAMETRI CHIAVE (valore nel grafico  |  valore nel set di riferimento)' Cyan
  $nChiaveDiv=0
  foreach($kk3 in $chiave){
    $liveV=$null; if($gc.Inp.ContainsKey($kk3)){ $liveV=[string]$gc.Inp[$kk3] }
    $setV=$null; if($setKV.Contains($kk3)){ $setV=[string]$setKV[$kk3] }
    $uguale=$false
    if($liveV -ne $null -and $setV -ne $null){ $n1=Num $liveV; $n2=Num $setV
      if((-not [double]::IsNaN($n1)) -and (-not [double]::IsNaN($n2))){ $uguale=([Math]::Abs($n1-$n2) -lt 0.000000001) } else { $uguale=($liveV.Trim() -ieq $setV.Trim()) } }
    $liveT=$(if($liveV -eq $null){'(assente nel grafico)'}else{$liveV}); $setT=$(if($setV -eq $null){'(assente nel set)'}else{$setV})
    if($uguale){ Dire ('  [OK]      ' + $kk3.PadRight(32) + $liveT + '   |   ' + $setT) Green }
    elseif($setV -eq $null){ Dire ('  [solo grafico] ' + $kk3.PadRight(28) + $liveT) Gray }
    else { $nChiaveDiv++; Dire ('  [DIVERSO] ' + $kk3.PadRight(32) + $liveT + '   |   ' + $setT) Yellow } }
  # --- tutti gli altri parametri diversi
  if($setOk){
    $divAltri=@(); $nUguali=0
    foreach($kk4 in @($setKV.Keys)){
      if($gc.Inp.ContainsKey($kk4)){ $lv=[string]$gc.Inp[$kk4]; $sv=[string]$setKV[$kk4]; $m1=Num $lv; $m2=Num $sv
        if((-not [double]::IsNaN($m1)) -and (-not [double]::IsNaN($m2))){ $eq=([Math]::Abs($m1-$m2) -lt 0.000000001) } else { $eq=($lv.Trim() -ieq $sv.Trim()) }
        if($eq){ $nUguali++ } else { if($chiave -notcontains $kk4){ $divAltri += ($kk4 + ': grafico ' + $lv + ' | set ' + $sv) } } }
      else { if($chiave -notcontains $kk4){ $divAltri += ($kk4 + ': assente nel grafico | set ' + $setKV[$kk4]) } } }
    Dire '' White
    Dire ('Confronto completo: ' + $nUguali + ' parametri uguali al set, ' + $divAltri.Count + ' altri diversi (oltre ai chiave).') Gray
    foreach($dl in ($divAltri | Select-Object -First 60)){ Dire ('  ' + $dl) Yellow }
    if($divAltri.Count -gt 60){ Dire ('  ... altri ' + ($divAltri.Count-60) + ' non mostrati') Gray } }
  Dire '' White
  if($setOk){ if($nChiaveDiv -eq 0 -and $divAltri.Count -eq 0){ Dire 'ESITO PARAMETRI: il grafico ha gli STESSI Input del set di riferimento.' Green }
    elseif($nChiaveDiv -eq 0){ Dire 'ESITO PARAMETRI: parametri chiave uguali al set, altri diversi (vedi elenco).' Yellow }
    else { Dire ('ESITO PARAMETRI: ' + $nChiaveDiv + ' parametri CHIAVE diversi dal set (vedi sopra).') Yellow } }
}
# --- giornale Esperti: venerdi sera e weekend sui grafici XAUUSD D1 (tutti i set D1 oro: ArtuGolden, ZoeGoldie, GoldHarbor, ClauOro, GinoLeoPro e MaxBotOro)
Dire '' White; Dire 'GIORNALE ESPERTI (ultimi 7 file): venerdi dopo le 19:00 e sabato/domenica, sorgenti XAUUSD,D1' Cyan
Dire '  (gli orari del giornale sono quelli del PC/VPS, non quelli del server BCM; i set D1 oro sono piu di uno: cerca le righe con 989012 o GinoLeoPro)' Gray
$lgs2=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object Name | Select-Object -Last 7)
$nRighe=0
foreach($lf in $lgs2){ $dm=[regex]::Match($lf.BaseName,'^(\d{4})(\d{2})(\d{2})$'); if(-not $dm.Success){ continue }
  $dtf=Get-Date -Year ([int]$dm.Groups[1].Value) -Month ([int]$dm.Groups[2].Value) -Day ([int]$dm.Groups[3].Value) -Hour 0 -Minute 0 -Second 0
  $dow=[int]$dtf.DayOfWeek; if(($dow -ne 5) -and ($dow -ne 6) -and ($dow -ne 0)){ continue }
  Dire ('  --- ' + $lf.Name + ' (' + $dtf.ToString('dddd') + ')') Gray
  foreach($ln2 in ((Leggi $lf.FullName) -split "`r?`n")){
    $pp=$ln2 -split "`t"; if($pp.Count -lt 5){ continue }; $src2=$pp[3]; $msg2=($pp[4..($pp.Count-1)] -join ' '); $ora=$pp[2]
    $mio=(($msg2 -match '989012') -or ($msg2 -match 'GinoLeoPro') -or ($src2 -match 'GinoLeoPro'))
    $d1=($src2 -like '*XAUUSD,D1*')
    if(-not ($mio -or $d1)){ continue }
    if(($dow -eq 5) -and ($ora -lt '19:00:00') -and (-not $mio)){ continue }
    $nRighe++; if($nRighe -le 120){ Dire ('    ' + $ora + '  ' + $src2 + '  ' + $msg2) $(if($mio){'Yellow'}else{'Gray'}) } } }
if($nRighe -eq 0){ Dire '  nessuna riga trovata (normale se nel giornale non c e traccia del venerdi sera: guarda Operazioni > Storico del conto).' Yellow }
elseif($nRighe -gt 120){ Dire ('  ... altre ' + ($nRighe-120) + ' righe non mostrate') Gray }
Dire '' White
Dire 'Controlla a mano: scheda Operazioni (pendenti ancora presenti? commento GinoLeoPro MEDIO, magic 989012), pulsante Algo Trading acceso, sorriso sul grafico.' Gray
Dire 'Se KillPending e gli altri parametri chiave sono uguali al set ma i pendenti restano nel weekend, il problema NON e un Input: mandami questo referto.' Gray
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('GINOLEO_CONTROLLO_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (controllo GinoLeoPro)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
