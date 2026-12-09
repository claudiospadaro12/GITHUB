# MARCATORE_CONTROLLA_FTMO_INPUTS_v2
# SOLA LETTURA. Legge i modelli .tpl scritti dallo script ABTG_DumpCharts (un file per grafico, con EA e input attuali) e confronta ogni EA con il suo preset in MQL5\Presets: Zoe, Artu, ClauBigben, GoldichiClau, Guardian, GoldenEmily (motore UBS su XAUUSD), YenZoe (USDJPY), DowCla (US30.cash). Non tocca ordini, grafici ne file del terminale.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI) -ForegroundColor Red; return }
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
function Uguale($a,$b){ $x=0.0; $y=0.0; $ci=[Globalization.CultureInfo]::InvariantCulture; if([double]::TryParse($a,[Globalization.NumberStyles]::Float,$ci,[ref]$x) -and [double]::TryParse($b,[Globalization.NumberStyles]::Float,$ci,[ref]$y)){ return ([Math]::Abs($x-$y) -lt 0.000000001) }; return ($a.Trim() -ieq $b.Trim()) }
function LeggiSet($p){ $h=@{}; foreach($l in ((Leggi $p) -split "`r?`n")){ $l=$l.Trim(); if($l.Length -eq 0 -or $l.StartsWith(';')){ continue }; $i=$l.IndexOf('='); if($i -gt 0){ $h[$l.Substring(0,$i)]=$l.Substring($i+1).Split('|')[0] } }; return $h }
Dire ('CONTROLLO INPUT DEGLI EA  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$idx=Join-Path $DATI 'MQL5\Files\ABTG_DUMP_INDEX.csv'
if(-not (Test-Path -LiteralPath $idx)){ Dire 'MI FERMO: manca MQL5\Files\ABTG_DUMP_INDEX.csv. Prima compila e lancia lo script ABTG_DumpCharts (riga INSTALLA_DUMPCHARTS, poi trascinalo su un grafico).' Red; return }
$righe=@((Leggi $idx) -split "`r?`n" | Where-Object { $_.Trim().Length -gt 0 })
$dirT=@((Join-Path $DATI 'MQL5\Profiles\Templates'),(Join-Path $DATI 'Profiles\Templates'))
$MAP=@(
 @{ea='GoldenZoe_H4';set='1_GoldenZoe_FTMO_rischio0.5.set'},
 @{ea='GoldenArtu';set='2_GoldenArtu_FTMO_rischio0.9.set'},
 @{ea='ClauBigben';set='3_ClauBigben_FTMO_rischio0.5.set'},
 @{ea='GoldichiClau';set='4_GoldichiClau_FTMO_rischio0.15.set'},
 @{ea='ABTG_Guardian_v118';set='5_Guardian_v118_FTMO.set'},
 @{ea='Ultimate_Breakout';sim='XAUUSD';set='6_GoldenEmily_MEDIO_FTMO.set'},
 @{ea='Ultimate_Breakout';sim='USDJPY';set='7_YenZoe_MEDIO_FTMO.set'},
 @{ea='Ultimate_Breakout';sim='US30.cash';set='8_DowCla_MEDIO_FTMO.set'})
$trovati=@(); $ch=@()
foreach($riga in ($righe | Select-Object -Skip 1)){ $f=$riga -split ';'; if($f.Count -lt 6){ continue }
  $tp=$null; foreach($d in $dirT){ $c=Join-Path $d $f[4]; if(Test-Path -LiteralPath $c){ $tp=$c; break } }
  if(-not $tp){ Dire ('  grafico ' + $f[2] + ' ' + $f[3] + ': file ' + $f[4] + ' NON trovato (esito script ' + $f[5] + ')') Yellow; continue }
  $tx=Leggi $tp; $inE=$false; $inI=$false; $nm=''; $inp=@{}
  foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim()
    if($l -eq '<expert>'){ $inE=$true; continue }; if($l -eq '</expert>'){ $inE=$false; continue }
    if($inE){ if($l -eq '<inputs>'){ $inI=$true; continue }; if($l -eq '</inputs>'){ $inI=$false; continue }
      if($inI){ $i=$l.IndexOf('='); if($i -gt 0){ $inp[$l.Substring(0,$i)]=$l.Substring($i+1) } } elseif($l.StartsWith('name=') -and $nm -eq ''){ $nm=$l.Substring(5) } } }
  $ch += [pscustomobject]@{Sim=$f[2];Tf=$f[3];Ea=$nm;Inp=$inp;N=$inp.Count} }
Dire '' White
Dire ('GRAFICI LETTI: ' + $ch.Count) Cyan
foreach($c in $ch){ if($c.Ea -eq ''){ Dire ('  ' + $c.Sim.PadRight(10) + $c.Tf.PadRight(12) + ' nessun EA attaccato') Gray } else { Dire ('  ' + $c.Sim.PadRight(10) + $c.Tf.PadRight(12) + $c.Ea + '  (' + $c.N + ' input letti)') Gray } }
Dire '' White
$nOk=0
foreach($m in $MAP){
  $cand=@($ch | Where-Object { $_.Ea -like ($m.ea + '*') -and ((-not $m.sim) -or $_.Sim -like ($m.sim + '*')) })
  $et=$m.set; Dire ('--- ' + $et) Cyan
  if($cand.Count -eq 0){ Dire ('  NON TROVATO sui grafici: ' + $m.ea + $(if($m.sim){' su ' + $m.sim}else{''})) Yellow; continue }
  if($cand.Count -gt 1){ Dire ('  ATTENZIONE: ' + $cand.Count + ' grafici con questo EA/simbolo') Red }
  $c=$cand[0]; $pS=Join-Path $DATI ('MQL5\Presets\' + $m.set)
  if(-not (Test-Path -LiteralPath $pS)){ Dire ('  preset ' + $m.set + ' non trovato in MQL5\Presets') Yellow; continue }
  $S=LeggiSet $pS; $uguali=0; $diversi=@(); $assenti=0
  foreach($k in $S.Keys){ if(-not $c.Inp.ContainsKey($k)){ $assenti++ } elseif(Uguale $c.Inp[$k] $S[$k]){ $uguali++ } else { $diversi += ('    DIVERSO  ' + $k + ' = ' + $c.Inp[$k] + '   (preset ' + $S[$k] + ')') } }
  Dire ('  ' + $c.Ea + ' su ' + $c.Sim + ' ' + $c.Tf + ': input uguali al preset ' + $uguali + ' / diversi ' + $diversi.Count + ' / non presenti nel grafico ' + $assenti) $(if($diversi.Count -eq 0){'Green'}else{'Red'})
  foreach($d in ($diversi | Select-Object -First 15)){ Dire $d Red }
  if($diversi.Count -gt 15){ Dire ('    ... altri ' + ($diversi.Count - 15) + ' diversi') Red }
  $chiavi=@($c.Inp.Keys | Where-Object { $_ -match '(?i)magic|comment|startlots|InpRisk|InpShInit|InpShRisk|StartBalance|DailyLoss|TotalDD|FridayE|FridayClose' } | Sort-Object | Select-Object -First 12)
  foreach($k in $chiavi){ Dire ('    ' + $k + ' = ' + $c.Inp[$k]) Gray }
  if($diversi.Count -eq 0){ $nOk++ } }
Dire '' White
Dire ('RIEPILOGO: ' + $nOk + ' EA su 8 con tutti gli input uguali al preset') Cyan
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_INPUTS_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
