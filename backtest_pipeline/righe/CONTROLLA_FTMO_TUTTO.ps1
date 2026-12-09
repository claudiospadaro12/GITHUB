# MARCATORE_CONTROLLA_FTMO_TUTTO_v2
# SOLA LETTURA. CONTROLLO COMPLETO: input di tutti gli EA contro i preset, FestiviGuard (liste magic che coprono la flotta, calendario), Guardian vivo nel giornale, licenze UBS, opzioni del terminale. Legge i modelli .tpl scritti dallo script ABTG_DumpCharts (un file per grafico, con EA e input attuali) e confronta ogni EA con il suo preset in MQL5\Presets: Zoe, Artu, ClauBigben, GoldichiClau, Guardian, GoldenEmily (motore UBS su XAUUSD), YenZoe (USDJPY), DowCla (US30.cash). Non tocca ordini, grafici ne file del terminale.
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
$etaF=[int]((Get-Date)-(Get-Item -LiteralPath $idx).LastWriteTime).TotalMinutes
Dire ('Fotografia dei grafici (ABTG_DumpCharts): ' + (Get-Item -LiteralPath $idx).LastWriteTime.ToString('HH:mm') + ' = ' + $etaF + ' minuti fa' + $(if($etaF -gt 15){'  <-- VECCHIA: rilancia ABTG_DumpCharts prima'}else{''})) $(if($etaF -gt 15){'Yellow'}else{'Gray'})
$righe=@((Leggi $idx) -split "`r?`n" | Where-Object { $_.Trim().Length -gt 0 })
$dirT=@((Join-Path $DATI 'MQL5\Profiles\Templates'),(Join-Path $DATI 'Profiles\Templates'))
$MAP=@(
 @{ea='GoldenZoe_H4';set='1_GoldenZoe_FTMO_rischio0.5.set'},
 @{ea='GoldenArtu';set='2_GoldenArtu_FTMO_rischio0.9.set'},
 @{ea='ClauBigben';set='3_ClauBigben_FTMO_rischio0.5.set'},
 @{ea='GoldichiClau';set='4_GoldichiClau_FTMO_rischio0.15.set'},
 @{ea='ABTG_Guardian_v118';set='5_Guardian_v118_FTMO.set'},
 @{ea='Ultimate_Breakout';sim='XAUUSD';mg='982062';set='6_GoldenEmily_MEDIO_FTMO.set'},
 @{ea='Ultimate_Breakout';sim='USDJPY';mg='983012';set='7_YenZoe_MEDIO_FTMO.set'},
 @{ea='Ultimate_Breakout';sim='US30.cash';mg='984012';set='8_DowCla_MEDIO_FTMO.set'},
 @{ea='Ultimate_Breakout';sim='XAUUSD';mg='992031';set='9_StefyGold_PROP_FTMO.set'},
 @{ea='Ultimate_Breakout';sim='XAUUSD';mg='992032';set='10_StefyGold_MEDIO_FTMO.set'},
 @{ea='Ultimate_Breakout';sim='US100.cash';mg='985011';set='11_NasLory_PROP_FTMO.set'},
 @{ea='Ultimate_Breakout';sim='US100.cash';mg='985012';set='12_NasLory_MEDIO_FTMO.set'})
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
$nOk=0; $nTrov=0
foreach($m in $MAP){
  $cand=@($ch | Where-Object { $_.Ea -like ($m.ea + '*') -and ((-not $m.sim) -or $_.Sim -like ($m.sim + '*')) -and ((-not $m.mg) -or ([string]$_.Inp['EA_MagicNumber'] -eq $m.mg)) })
  $et=$m.set; Dire ('--- ' + $et) Cyan
  if($cand.Count -eq 0){ Dire ('  NON TROVATO sui grafici: ' + $m.ea + $(if($m.sim){' su ' + $m.sim}else{''}) + $(if($m.mg){' magic ' + $m.mg}else{''}) + '  (normale se non lo hai caricato)') Yellow; continue }
  $nTrov++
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
Dire '=== FESTIVIGUARD ===' Cyan
function Espandi($txt){ $o=New-Object System.Collections.Generic.List[long]; foreach($p in ($txt -split ',')){ $p=$p.Trim(); if($p -match '^(\d+)-(\d+)$'){ for($q=[long]$matches[1];$q -le [long]$matches[2];$q++){ $o.Add($q) } } elseif($p -match '^\d+$'){ $o.Add([long]$p) } }; return ,$o }
$fg=@($ch | Where-Object { $_.Ea -like 'ABTG_FestiviGuard*' })
$flotta=@{972321='GoldenZoe';974311='GoldenArtu';976302='ClauBigben';979101='GoldichiClau';982062='GoldenEmily';983012='YenZoe';984012='DowCla';985011='NasLory PROP';985012='NasLory MEDIO';992031='StefyGold PROP';992032='StefyGold MEDIO'}
if($fg.Count -eq 0){ Dire '  NON TROVATO sui grafici (FestiviGuard non attaccato, o fotografia vecchia)' Yellow }
else { $f0=$fg[0]; Dire ('  FestiviGuard su ' + $f0.Sim + ' ' + $f0.Tf + '  (' + $f0.N + ' input)') Green
  if($fg.Count -gt 1){ Dire ('  ATTENZIONE: ' + $fg.Count + ' grafici con FestiviGuard') Red }
  $oro=Espandi $f0.Inp['InpMagicOro']; $tut=Espandi $f0.Inp['InpMagicTutti']; $cop=New-Object System.Collections.Generic.HashSet[long]; foreach($z in $oro){ [void]$cop.Add($z) }; foreach($z in $tut){ [void]$cop.Add($z) }
  foreach($k in ($flotta.Keys | Sort-Object)){ if($cop.Contains([long]$k)){ Dire ('  magic ' + $k + ' ' + $flotta[$k] + ': coperto') Green } else { Dire ('  magic ' + $k + ' ' + $flotta[$k] + ': NON coperto dalle liste di FestiviGuard') Red } }
  Dire ('  InpMagicOro   = ' + $f0.Inp['InpMagicOro']) Gray; Dire ('  InpMagicTutti = ' + $f0.Inp['InpMagicTutti']) Gray
  Dire ('  InpTocca_Manuali = ' + $f0.Inp['InpTocca_Manuali'] + '   InpSoloLog = ' + $f0.Inp['InpSoloLog'] + '   InpCalendario = ' + $f0.Inp['InpCalendario']) Gray
  if($f0.Inp['InpSoloLog'] -eq 'true'){ Dire '  NOTA: InpSoloLog = true: NON chiude nulla. Rimettilo a false entro il 22/12.' Yellow } else { Dire '  InpSoloLog = false: il 24/12 chiude davvero.' Green } }
$cal=Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files\abtg_festivi_calendario.csv'
if(Test-Path -LiteralPath $cal){ $cr=@((Leggi $cal) -split "`r?`n" | Where-Object { $_.Trim().Length -gt 0 -and -not $_.StartsWith('#') }); $oggi=(Get-Date).ToString('yyyy.MM.dd'); $prox=@($cr | Where-Object { ($_ -split ';')[0] -ge $oggi } | Select-Object -First 2)
  Dire ('  calendario: ' + $cr.Count + ' giorni in Common\Files; prossimi: ' + ($prox -join '  |  ')) Green } else { Dire '  calendario abtg_festivi_calendario.csv NON trovato in Common\Files' Red }
Dire '' White
Dire '=== GIORNALE ESPERTI DI OGGI: Guardian vivo, FestiviGuard, licenze ===' Cyan
$lgf=Join-Path $DATI ('MQL5\Logs\' + (Get-Date).ToString('yyyyMMdd') + '.log')
if(Test-Path -LiteralPath $lgf){ $rg=@((Leggi $lgf) -split "`r?`n"); $ultG=$null; $nG=0; $fest=@(); $lic=@(); $ultLic=@{}
  foreach($ln in $rg){ $ff=$ln -split "`t"; if($ff.Count -ge 5){ $sr=$ff[3]
    if($sr -like 'ABTG_Guardian_v118*'){ $nG++; $ultG=$ff[2] }
    if($sr -like 'ABTG_FestiviGuard*' -or $ff[4] -match 'FESTIVI'){ $fest += ($ff[2] + ' ' + $ff[4]) }
    if($ff[4] -match 'License found|License not found'){ $ultLic[$sr]=($ff[2] + ' ' + $ff[4].Trim()) } } }
  if($ultG){ $tg=[datetime]::ParseExact($ultG.Substring(0,8),'HH:mm:ss',$null); $mg=[int]((Get-Date)-(Get-Date -Hour $tg.Hour -Minute $tg.Minute -Second $tg.Second)).TotalMinutes; Dire ('  Guardian: ' + $nG + ' righe oggi, ultima alle ' + $ultG.Substring(0,8) + ' (' + $mg + ' minuti fa)' + $(if($mg -le 10){'  VIVO'}else{'  <-- FERMO?'})) $(if($mg -le 10){'Green'}else{'Red'}) } else { Dire '  Guardian: nessuna riga oggi' Red }
  if($fest.Count -gt 0){ foreach($z in ($fest | Select-Object -Last 4)){ Dire ('  FestiviGuard: ' + $z) Green } } else { Dire '  FestiviGuard: nessuna riga oggi (cerca FESTIVI: avviato al momento dell attacco)' Yellow }
  foreach($k in ($ultLic.Keys | Sort-Object)){ Dire ('  ' + $k + ': ' + $ultLic[$k]) $(if($ultLic[$k] -match 'not found'){'Red'}else{'Green'}) } }
else { Dire '  nessun file di log di oggi' Yellow }
Dire '' White
Dire '=== OPZIONI DEL TERMINALE ===' Cyan
$ini2=Join-Path $DATI 'config\common.ini'
if(Test-Path -LiteralPath $ini2){ $sz=''; foreach($ln in ((Leggi $ini2) -split "`r?`n")){ $tt=$ln.Trim(); if($tt.StartsWith('[')){ $sz=$tt; continue }; if(($sz -eq '[Charts]' -and $tt -like 'MaxBars=*') -or ($sz -eq '[Experts]' -and ($tt -like 'Enabled=*' -or $tt -like 'WebRequest=*'))){ Dire ('  ' + $sz + ' ' + $tt) Gray } } }
Dire '' White
Dire ('RIEPILOGO: ' + $nOk + ' EA su ' + $nTrov + ' trovati sui grafici con tutti gli input uguali al preset (i set non caricati sono saltati)') Cyan
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_TUTTO_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
