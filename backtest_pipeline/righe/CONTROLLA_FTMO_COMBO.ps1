# MARCATORE_CONTROLLA_FTMO_COMBO_v3
# SOLA LETTURA. Controlla sul terminale FTMO: EA compilati, preset (SHA256), EA attaccati ai grafici (nome, simbolo, TF, input contro il preset), doppioni, vecchi nomi, ultimi messaggi del giornale Esperti. Non tocca ordini, grafici ne file del terminale.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo la cartella dati ' + $DATI + ' . Imposta prima $env:FTMO_DATI con la cartella dati del terminale FTMO.') -ForegroundColor Red; return }
$R=New-Object System.Collections.Generic.List[string]; $nAtt=0
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
function Uguale($a,$b){ $x=0.0; $y=0.0; $ci=[Globalization.CultureInfo]::InvariantCulture; if([double]::TryParse($a,[Globalization.NumberStyles]::Float,$ci,[ref]$x) -and [double]::TryParse($b,[Globalization.NumberStyles]::Float,$ci,[ref]$y)){ return ([Math]::Abs($x-$y) -lt 0.000000001) }; return ($a -ieq $b) }
function LeggiSet($p){ $h=@{}; foreach($l in ((Leggi $p) -split "`r?`n")){ $l=$l.Trim(); if($l.Length -eq 0 -or $l.StartsWith(';')){ continue }; $i=$l.IndexOf('='); if($i -gt 0){ $h[$l.Substring(0,$i)]=$l.Substring($i+1).Split('|')[0] } }; return $h }
Dire ('CONTROLLO FTMO COMBO  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$ATT=@(
 @{ea='GoldenZoe_H4';  ex='GoldenZoe_H4.ex5'; set='1_GoldenZoe_FTMO_rischio0.5.set';        sha='2C11B52F98CD023A6FC266D8EDA9A2DA69B89AE20EF71FAAF2B244E2485D259A'; sim='XAUUSD'; tf='H4'},
 @{ea='GoldenArtu';    ex='GoldenArtu.ex5';   set='2_GoldenArtu_FTMO_rischio0.9.set';       sha='42E5E544B96F172CF3D26BDE407C6350E2903D648F793B4AA828A5FCFF1A756E'; sim='XAUUSD'; tf='H1'},
 @{ea='ClauBigben';    ex='ClauBigben.ex5';   set='3_ClauBigben_FTMO_rischio0.5.set';       sha='BF6F49DDA0844D28AD5C0ABF206222B7BE9AFD2D4632E75363A648BC9654F7C1'; sim='GBPUSD'; tf='H4'},
 @{ea='GoldichiClau';  ex='GoldichiClau.ex5'; set='4_GoldichiClau_FTMO_rischio0.15.set';    sha='53C723E71A67DAAF10F2F391D687B7AA80C25714C65B94A8105893F6855EF3E7'; sim='XAUUSD'; tf='H1'})
Dire '' White
Dire '1) EA COMPILATI (Experts\FTMO_COMBO)' Cyan
foreach($a in $ATT){ $p=Join-Path $DATI ('MQL5\Experts\FTMO_COMBO\' + $a.ex); if(Test-Path -LiteralPath $p){ Dire ('  OK       ' + $a.ex + '  (' + (Get-Item -LiteralPath $p).LastWriteTime.ToString('yyyy-MM-dd HH:mm') + ')') Green } else { Dire ('  MANCA    ' + $a.ex) Red } }
$g=Join-Path $DATI 'MQL5\Experts\FTMO_COMBO\ABTG_Guardian_v118.ex5'; if(Test-Path -LiteralPath $g){ Dire '  info     ABTG_Guardian_v118.ex5 presente (da attaccare DOPO le 01:00 server)' Gray } else { Dire '  info     Guardiano non ancora compilato (riga INSTALLA_FTMO_GUARDIAN)' Gray }
Dire '' White
Dire '2) PRESET in MQL5\Presets (SHA256 contro quello giusto)' Cyan
$setTutti=$ATT + @(@{set='5_Guardian_v118_FTMO.set'; sha='915B75EEF47362C17167D17D9B4954BA15D86A711FE89B468DEE0EDEB232E812'})
foreach($a in $setTutti){ $p=Join-Path $DATI ('MQL5\Presets\' + $a.set); if(-not (Test-Path -LiteralPath $p)){ Dire ('  MANCA    ' + $a.set) Red; continue }
  $h=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToUpperInvariant(); if($h -eq $a.sha){ Dire ('  OK       ' + $a.set) Green } else { Dire ('  DIVERSO  ' + $a.set + '  (file modificato o vecchia versione)') Yellow } }
Dire '' White
Dire '3) EA ATTACCATI AI GRAFICI (dai profili salvati dal terminale: se un grafico e nuovo puo comparire solo dopo qualche minuto o alla chiusura del terminale)' Cyan
$ch=@(); $dirP=Join-Path $DATI 'Profiles\Charts'
foreach($f in @(Get-ChildItem -LiteralPath $dirP -Recurse -Filter '*.chr' -ErrorAction SilentlyContinue)){ $tx=Leggi $f.FullName
  $sym=''; $pt=-1; $ps=0; $inE=$false; $inI=$false; $nm=''; $inp=@{}
  foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim()
    if($l -eq '<expert>'){ $inE=$true; continue }; if($l -eq '</expert>'){ $inE=$false; continue }
    if($inE){ if($l -eq '<inputs>'){ $inI=$true; continue }; if($l -eq '</inputs>'){ $inI=$false; continue }
      if($inI){ $i=$l.IndexOf('='); if($i -gt 0){ $inp[$l.Substring(0,$i)]=$l.Substring($i+1) } } elseif($l.StartsWith('name=') -and $nm -eq ''){ $nm=$l.Substring(5) } }
    else { if($l.StartsWith('symbol=') -and $sym -eq ''){ $sym=$l.Substring(7) }; if($l.StartsWith('period_type=') -and $pt -lt 0){ $pt=[int]$l.Substring(12) }; if($l.StartsWith('period_size=') -and $ps -eq 0){ $ps=[int]$l.Substring(12) } } }
  $tfl=''; if($pt -ge 0){ $tfl=@('M','H','D','W','MN')[[Math]::Min($pt,4)] + $ps }
  if($nm -ne ''){ $ch += [pscustomobject]@{File=$f.Name; Sim=$sym; Tf=$tfl; Ea=$nm; Inp=$inp} } }
if($ch.Count -eq 0){ Dire '  Nessun EA trovato nei profili salvati (normale se li hai attaccati da pochissimo: ricontrolla tra qualche minuto).' Yellow }
foreach($c in $ch){ Dire ('  grafico ' + $c.Sim + ' ' + $c.Tf + '  ->  ' + $c.Ea + '   magic ' + $c.Inp['InpMagic']) Gray }
Dire '' White
foreach($a in $ATT){ $m=@($ch | Where-Object { $_.Ea -eq $a.ea })
  if($m.Count -eq 0){ Dire ('  NON ATTACCATO  ' + $a.ea + '  (atteso su ' + $a.sim + ' ' + $a.tf + ')') Yellow; continue }
  if($m.Count -gt 1){ Dire ('  DOPPIO  ' + $a.ea + ' attaccato a ' + $m.Count + ' grafici: ne deve restare UNO solo') Red }
  $c=$m[0]; $ok=$true
  if($c.Sim -ne $a.sim){ Dire ('  SIMBOLO SBAGLIATO  ' + $a.ea + ' su ' + $c.Sim + ' (atteso ' + $a.sim + ')') Red; $ok=$false }
  if($a.ea -ne 'GoldenZoe_H4' -and $c.Tf -ne $a.tf){ Dire ('  TIMEFRAME  ' + $a.ea + ' su ' + $c.Tf + ' (atteso ' + $a.tf + ')') Red; $ok=$false }
  $pS=Join-Path $DATI ('MQL5\Presets\' + $a.set); if(-not (Test-Path -LiteralPath $pS)){ $pS=Join-Path $env:TEMP ('CTRL_' + $a.set); try{ irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/a90b6aa227720d1c773ce6cf2ab3e0890a953318/forward_demo/FTMO_COMBO_7EA_RIGA4/' + $a.set) -OutFile $pS; Dire ('  info     preset ' + $a.set + ' non in MQL5\Presets: confronto con la copia di GitHub') Gray }catch{ } }; if(Test-Path -LiteralPath $pS){ $S=LeggiSet $pS
    foreach($k in $S.Keys){ if(-not $c.Inp.ContainsKey($k)){ Dire ('  INPUT MANCANTE  ' + $a.ea + ': ' + $k + ' (preset ' + $S[$k] + ')') Yellow; $ok=$false } elseif(-not (Uguale $c.Inp[$k] $S[$k])){ Dire ('  INPUT DIVERSO   ' + $a.ea + ': ' + $k + ' = ' + $c.Inp[$k] + '  (preset ' + $S[$k] + ')') Red; $ok=$false } } }
  if($ok){ Dire ('  OK  ' + $a.ea + ' su ' + $c.Sim + ' ' + $c.Tf + ': tutti gli input uguali al preset ' + $a.set) Green; $script:nAtt++ } }
foreach($n in @('ABTG_Guardian_v118','ABTG_FestiviGuard')){ if(@($ch | Where-Object { $_.Ea -like ($n + '*') }).Count -gt 0){ Dire ('  OK  ' + $n + ' attaccato') Green } else { Dire ('  NON ATTACCATO  ' + $n) Yellow } }
foreach($c in $ch){ if(@('Gold_Ichimoku_TK_ATR_EA','EAF_RSIPB_GBPUSD_H') -contains $c.Ea){ Dire ('  VECCHIO NOME ancora attaccato: ' + $c.Ea + ' su ' + $c.Sim + ' ' + $c.Tf + ' -> toglilo (c e il nuovo al suo posto?)') Red } }
Dire '' White
Dire '4) GIORNALE ESPERTI (ultimo file in MQL5\Logs)' Cyan
$lg=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1)
if($lg.Count -eq 0){ Dire '  Nessun file di log trovato.' Yellow } else { $righe=@((Leggi $lg[0].FullName) -split "`r?`n"); Dire ('  file ' + $lg[0].Name + ' (' + $righe.Count + ' righe)') Gray
  $ev=@($righe | Where-Object { $_ -match 'loaded successfully|ClauBigben|GoldichiClau|GoldenZoe|GoldenArtu|Guardian|GUARDIAN' } | Select-Object -Last 14); foreach($x in $ev){ Dire ('  ' + $x.Trim()) Gray }
  $er=@($righe | Where-Object { $_ -match 'error|failed|invalid|cannot|not allowed|disabled|stops|rifiut' } | Select-Object -Last 8); if($er.Count -gt 0){ Dire '  --- righe con possibili errori (ultime 8) ---' Yellow; foreach($x in $er){ Dire ('  ' + $x.Trim()) Yellow } } else { Dire '  nessuna riga con errori evidenti' Green } }
Dire '' White
Dire ('RIEPILOGO: EA a posto ' + $nAtt + ' su 4. Controlla ancora a mano: pulsante Algo Trading acceso, sorriso sul grafico, ora server = ora italiana + 1.') Cyan
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_CONTROLLO_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (report del controllo)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
