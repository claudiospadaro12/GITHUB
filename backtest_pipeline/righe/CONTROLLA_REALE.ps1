# MARCATORE_CONTROLLA_REALE_v2
# SOLA LETTURA, per il VPS o il PC dove gira il terminale del conto REALE BCM 10105439. Non tocca ordini, EA, grafici, password. Controlla: terminale giusto, EA attaccati (magic, simbolo, periodo), Input contro i 17 set _REALE (lotto, Risk, Adjust, venerdi), doppioni, EA non previsti, volumi degli ordini nel giornale Esperti, rifiuti.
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
Dire ('CONTROLLO CONTO REALE ' + $CONTO + '  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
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
Dire '' White
# --- attesi: i 17 set _REALE (forward_demo/CONTO_REALE_P3). kind U = motore UBS (lotto fisso da StartLots), W = EA di Wim a lotto proprio
$ATT=@(
 @{lab='GoldenCla';   k='U'; mg='982012'; tf='H1';  lot=0.01; sim='XAUUSD'},
 @{lab='GoldenTommy'; k='U'; mg='982032'; tf='H4';  lot=0.01; sim='XAUUSD'},
 @{lab='GoldenLory';  k='U'; mg='982042'; tf='H1';  lot=0.01; sim='XAUUSD'},
 @{lab='GoldenNiky';  k='U'; mg='982052'; tf='H4';  lot=0.01; sim='XAUUSD'},
 @{lab='GoldenMax';   k='U'; mg='982022'; tf='H1';  lot=0.02; sim='XAUUSD'},
 @{lab='GoldenEmily'; k='U'; mg='982062'; tf='H1';  lot=0.02; sim='XAUUSD'},
 @{lab='ArtuGolden';  k='U'; mg='992012'; tf='D1';  lot=0.01; sim='XAUUSD'},
 @{lab='ZoeGoldie';   k='U'; mg='992022'; tf='D1';  lot=0.01; sim='XAUUSD'},
 @{lab='StefyGold';   k='U'; mg='992032'; tf='H1';  lot=0.01; sim='XAUUSD'},
 @{lab='GoldHarbor';  k='U'; mg='992042'; tf='D1';  lot=0.01; sim='XAUUSD'},
 @{lab='MaxGold';     k='U'; mg='992052'; tf='H1';  lot=0.01; sim='XAUUSD'},
 @{lab='ClauOro';     k='U'; mg='992062'; tf='D1';  lot=0.01; sim='XAUUSD'},
 @{lab='YenZoe';      k='U'; mg='983012'; tf='D1';  lot=0.14; sim='USDJPY'},
 @{lab='DowCla';      k='U'; mg='984012'; tf='M15'; lot=0.20; sim='U30USD'},
 @{lab='GinoLeoPro';  k='U'; mg='989012'; tf='D1';  lot=0.02; sim='XAUUSD'},
 @{lab='ReapKiraGold';k='W'; mg='987012'; tf='H1';  lot=0.02; sim='XAUUSD'},
 @{lab='MaxBotOro';   k='W'; mg='988012'; tf='D1';  lot=0.01; sim='XAUUSD'})
$usati=New-Object System.Collections.Generic.List[object]; $nOk=0; $nAtt=0; $mancanti=@(); $lotti=@{}
foreach($a in $ATT){
  $cand=@($ch | Where-Object { (Magic $_.Inp) -eq $a.mg })
  foreach($cc in $cand){ $usati.Add($cc) }
  if($cand.Count -eq 0){ Dire ('  [MANCA]    ' + $a.lab + '  (magic ' + $a.mg + ', atteso ' + $a.sim + ' ' + $a.tf + ' lotto ' + $a.lot + ')') Red; $mancanti += $a.lab; continue }
  $g=$cand[0]; $pb=@()
  if($cand.Count -gt 1){ $pb += ('DOPPIO: ' + $cand.Count + ' grafici con lo stesso magic (ordini doppi!)') }
  if($g.Sim -notlike ($a.sim + '*')){ $pb += ('simbolo ' + $g.Sim + ' (atteso ' + $a.sim + ')') }
  if($g.Tf -ne $a.tf){ $pb += ('periodo ' + $g.Tf + ' (atteso ' + $a.tf + ')') }
  if($a.k -eq 'U'){
    $sl=Num $g.Inp['StartLots']; if([double]::IsNaN($sl) -or [Math]::Abs($sl-$a.lot) -gt 0.0000001){ $pb += ('StartLots ' + $g.Inp['StartLots'] + ' (atteso ' + $a.lot + ')') }
    $rk=Num $g.Inp['Risk']; if([double]::IsNaN($rk) -or $rk -ne 0){ $pb += ('Risk ' + $g.Inp['Risk'] + ' (atteso 0: con Risk diverso da 0 il lotto NON e fisso)') }
    $aj=[string]$g.Inp['AdjustLotsizeToVariableValues']; if($aj -ne 'false'){ $pb += ('AdjustLotsizeToVariableValues=' + $aj + ' (atteso false)') }
    $fe=[string]$g.Inp['FridayEnd']; if($fe -ne '20:30'){ $pb += ('FridayEnd=' + $fe + ' (atteso 20:30)') }
    if([string]$g.Inp['KillOpen'] -ne 'true'){ $pb += ('KillOpen=' + $g.Inp['KillOpen'] + ' (atteso true)') }
    if($g.Inp['ForceSymbol'] -and ([string]$g.Inp['ForceSymbol'] -notlike ($a.sim + '*'))){ $pb += ('ForceSymbol=' + $g.Inp['ForceSymbol'] + ' (atteso ' + $a.sim + ')') } }
  else { $fh=[string]$g.Inp['FridayStopHour']; if($fh -ne '19'){ $pb += ('FridayStopHour=' + $fh + ' (atteso 19)') } }
  if($pb.Count -eq 0){ Dire ('  [OK]       ' + $a.lab.PadRight(13) + ' ' + $g.Sim + ' ' + $g.Tf + '  magic ' + $a.mg + '  lotto ' + $a.lot + $(if($a.k -eq 'W'){'  (lotto DINAMICO: controllare i volumi sotto)'}else{''})) Green; $nOk++ }
  else { Dire ('  [ATTENZIONE] ' + $a.lab + ': ' + ($pb -join '; ')) Yellow; $nAtt++ } }
$extra=@($ch | Where-Object { $e2=$_; -not ($usati | Where-Object { [object]::ReferenceEquals($_,$e2) }) })
Dire '' White
if($extra.Count -gt 0){ Dire 'EA PRESENTI NON PREVISTI (verifica che siano voluti, non devono avere magic uguali ai set):' Yellow; foreach($g in $extra){ Dire ('  ' + $g.Sim.PadRight(10) + $g.Tf.PadRight(5) + $g.Ea + '  magic ' + (Magic $g.Inp)) Yellow } } else { Dire 'Nessun EA non previsto.' Gray }
# --- giornale Esperti: ultimi 7 file. Ordini con volume, rifiuti, caricamenti
Dire '' White; Dire 'GIORNALE ESPERTI (ultimi 7 file)' Cyan
$vol=@{}; $rif=@{}; $nOrd=0
$lgs=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object Name | Select-Object -Last 7)
foreach($lf in $lgs){ foreach($l in ((Leggi $lf.FullName) -split "`r?`n")){
  $p=$l -split "`t"; if($p.Count -lt 5){ continue }; $src=$p[3]; $msg=($p[4..($p.Count-1)] -join ' ')
  if($msg -match '(?i)(buy|sell)( stop limit| stop| limit)?\s+([0-9]+\.[0-9]+)\s+([A-Za-z0-9\._]+)\s+at'){ $nOrd++; $kk=$src + ' | vol ' + $Matches[3]; if($vol.ContainsKey($kk)){ $vol[$kk]++ } else { $vol[$kk]=1 } }
  foreach($kw in 'not enough money','invalid volume','invalid stops','invalid price','market closed','trade disabled','no money','requote','off quotes'){ if($msg -like ('*' + $kw + '*')){ $kk2=$src + ' | ' + $kw; if($rif.ContainsKey($kk2)){ $rif[$kk2]++ } else { $rif[$kk2]=1 } } } } }
Dire ('  file letti: ' + $lgs.Count + ' (' + (($lgs | ForEach-Object { $_.Name }) -join ', ') + ')') Gray
if($nOrd -eq 0){ Dire '  nessuna riga di ordine con volume nel giornale: i set UBS potrebbero non stamparle; per il volume vero guarda Operazioni (colonna Volume) del primo ordine di ogni set.' Yellow }
else { Dire ('  righe di ordine con volume: ' + $nOrd + '   (sorgente | volume : quante)') Gray; foreach($k in ($vol.Keys | Sort-Object)){ Dire ('    ' + $k + ' : ' + $vol[$k]) Gray } }
if($rif.Count -gt 0){ Dire '  RIFIUTI / PROBLEMI nel giornale (sorgente | testo : quante):' Yellow; foreach($k in ($rif.Keys | Sort-Object)){ Dire ('    ' + $k + ' : ' + $rif[$k]) Yellow } } else { Dire '  nessun rifiuto per margine/volume/stop/prezzo nel giornale.' Green }
Dire '' White
if($ch.Count -eq 0){ Dire 'RIEPILOGO: INCONCLUSIVO - nessun grafico letto (profili non salvati). Non significa che manchino: chiudi il terminale reale una volta (salva i profili) oppure installa ABTG_DumpCharts e rilancia entro 20 minuti.' Yellow }
elseif($mancanti.Count -eq 0 -and $nAtt -eq 0){ Dire ('RIEPILOGO: tutti i 17 set sono attaccati e coerenti con i file _REALE (' + $nOk + ' ok).') Green }
else { Dire ('RIEPILOGO: ' + $nOk + ' ok, ' + $nAtt + ' con ATTENZIONE, ' + $mancanti.Count + ' mancanti' + $(if($mancanti.Count){' (' + ($mancanti -join ', ') + ')'}else{''}) + '.') Yellow }
Dire 'Controlla ancora a mano: pulsante Algo Trading acceso, sorriso sul grafico di ogni EA, URL consentiti per l EA UBS, nessun altro EA sul conto con gli stessi magic. Sul primo ordine di ogni set confronta il Volume con il lotto atteso.' Gray
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('REALE_CONTROLLO_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (controllo conto reale)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
