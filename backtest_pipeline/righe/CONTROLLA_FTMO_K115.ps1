# MARCATORE_CONTROLLA_FTMO_K115_v1
# SOLA LETTURA. Controlla se gli input dei grafici FTMO corrispondono ai preset del RISCHIO K1,15 (e della ritirata R76 e della riga 4 a rischio x1,00). Legge i modelli scritti da ABTG_DumpCharts (lancialo PRIMA, deve essere di meno di 15 minuti fa). Per ogni EA dice quale livello e caricato: K115 / RIT (ritirata) / BASE (riga 4 x1,00) / NESSUNO, e mostra il valore di rischio letto contro quello atteso. Non chiude il terminale, non tocca ordini, non attacca ne stacca EA.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI) -ForegroundColor Red; return }
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
function Uguale($a,$b){ $x=0.0; $y=0.0; $ci=[Globalization.CultureInfo]::InvariantCulture; if([double]::TryParse($a,[Globalization.NumberStyles]::Float,$ci,[ref]$x) -and [double]::TryParse($b,[Globalization.NumberStyles]::Float,$ci,[ref]$y)){ return ([Math]::Abs($x-$y) -lt 0.000000001) }; return ($a.Trim() -ieq $b.Trim()) }
function LeggiSet($p){ $h=@{}; foreach($l in ((Leggi $p) -split "`r?`n")){ $l=$l.Trim(); if($l.Length -eq 0 -or $l.StartsWith(';')){ continue }; $i=$l.IndexOf('='); if($i -gt 0){ $h[$l.Substring(0,$i)]=$l.Substring($i+1).Split('|')[0] } }; return $h }
Dire ('CONTROLLO RISCHIO K1,15  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$idx=Join-Path $DATI 'MQL5\Files\ABTG_DUMP_INDEX.csv'
if(-not (Test-Path -LiteralPath $idx)){ Dire 'MI FERMO: manca MQL5\Files\ABTG_DUMP_INDEX.csv. Prima compila e lancia lo script ABTG_DumpCharts (riga INSTALLA_DUMPCHARTS, poi trascinalo su un grafico).' Red; return }
$etaF=[int]((Get-Date)-(Get-Item -LiteralPath $idx).LastWriteTime).TotalMinutes
Dire ('Fotografia dei grafici (ABTG_DumpCharts): ' + (Get-Item -LiteralPath $idx).LastWriteTime.ToString('HH:mm') + ' = ' + $etaF + ' minuti fa' + $(if($etaF -gt 15){'  <-- VECCHIA: rilancia ABTG_DumpCharts prima'}else{''})) $(if($etaF -gt 15){'Yellow'}else{'Gray'})
$righe=@((Leggi $idx) -split "`r?`n" | Where-Object { $_.Trim().Length -gt 0 })
$dirT=@((Join-Path $DATI 'MQL5\Profiles\Templates'),(Join-Path $DATI 'Profiles\Templates'))
$MAP=@(
 @{ea='GoldenZoe_H4';k='1_GoldenZoe_FTMO_K115.set';r='1_GoldenZoe_FTMO_K115_RIT.set';b='1_GoldenZoe_FTMO_rischio0.5.set';key='InpRiskPercent';exp='0.575'}
 @{ea='GoldenArtu';k='2_GoldenArtu_FTMO_K115.set';r='2_GoldenArtu_FTMO_K115_RIT.set';b='2_GoldenArtu_FTMO_rischio0.9.set';key='InpRiskPercent';exp='1.035'}
 @{ea='ClauBigben';k='3_ClauBigben_FTMO_K115.set';r='3_ClauBigben_FTMO_K115_RIT.set';b='3_ClauBigben_FTMO_rischio0.5.set';key='InpShRiskPct';exp='0.575'}
 @{ea='GoldichiClau';k='4_GoldichiClau_FTMO_K115.set';r='4_GoldichiClau_FTMO_K115_RIT.set';b='4_GoldichiClau_FTMO_rischio0.15.set';key='InpRiskPercent';exp='0.1725'}
 @{ea='Ultimate_Breakout';sim='XAUUSD';mg='982062';k='6_GoldenEmily_MEDIO_FTMO_K115.set';r='6_GoldenEmily_MEDIO_FTMO_K115_RIT.set';b='6_GoldenEmily_MEDIO_FTMO.set';key='StartLots';exp='0.47'}
 @{ea='Ultimate_Breakout';sim='USDJPY';mg='983012';k='7_YenZoe_MEDIO_FTMO_K115.set';r='7_YenZoe_MEDIO_FTMO_K115_RIT.set';b='7_YenZoe_MEDIO_FTMO.set';key='StartLots';exp='0.1'}
 @{ea='Ultimate_Breakout';sim='US30.cash';mg='984012';k='8_DowCla_MEDIO_FTMO_K115.set';r='8_DowCla_MEDIO_FTMO_K115_RIT.set';b='8_DowCla_MEDIO_FTMO.set';key='StartLots';exp='4.6'}
 @{ea='Ultimate_Breakout';sim='XAUUSD';mg='992031';k='9_StefyGold_PROP_FTMO_K115.set';r='9_StefyGold_PROP_FTMO_K115_RIT.set';b='9_StefyGold_PROP_FTMO.set';key='StartLots';exp='0.26'}
 @{ea='Ultimate_Breakout';sim='US100.cash';mg='985012';k='12_NasLory_MEDIO_FTMO_K115.set';r='12_NasLory_MEDIO_FTMO_K115_RIT.set';b='12_NasLory_MEDIO_FTMO.set';key='StartLots';exp='4.83'}
 @{ea='ABTG_Guardian_v118';k='5_Guardian_v118_FTMO.set';r='';b='5_Guardian_v118_FTMO.set';key='';exp=''}
)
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
$nK=0; $nR=0; $nB=0; $nN=0; $nTrov=0
foreach($m in $MAP){
  $cand=@($ch | Where-Object { $_.Ea -like ($m.ea + '*') -and ((-not $m.sim) -or $_.Sim -like ($m.sim + '*')) -and ((-not $m.mg) -or ([string]$_.Inp['EA_MagicNumber'] -eq $m.mg)) })
  Dire ('--- ' + $m.ea + $(if($m.sim){' ' + $m.sim}else{''}) + $(if($m.mg){' magic ' + $m.mg}else{''})) Cyan
  if($cand.Count -eq 0){ Dire '  NON TROVATO sui grafici (normale se non lo hai caricato)' Yellow; continue }
  $nTrov++
  if($cand.Count -gt 1){ Dire ('  ATTENZIONE: ' + $cand.Count + ' grafici con questo EA/simbolo') Red }
  $c=$cand[0]; $res=@()
  foreach($v in @(@('K115',$m.k),@('RIT',$m.r),@('BASE',$m.b))){
    if($v[1] -eq ''){ continue }
    $pS=Join-Path $DATI ('MQL5\Presets\' + $v[1])
    if(-not (Test-Path -LiteralPath $pS)){ $res += [pscustomobject]@{L=$v[0];F=$v[1];Ok=$false;Dif=999;Mis=$true;D=@()}; continue }
    $S=LeggiSet $pS; $dif=@(); foreach($k in $S.Keys){ if($c.Inp.ContainsKey($k) -and -not (Uguale $c.Inp[$k] $S[$k])){ $dif += ('    DIVERSO  ' + $k + ' = ' + $c.Inp[$k] + '   (preset ' + $v[0] + ': ' + $S[$k] + ')') } }
    $res += [pscustomobject]@{L=$v[0];F=$v[1];Ok=($dif.Count -eq 0);Dif=$dif.Count;Mis=$false;D=$dif} }
  $rk=''; if($m.key -ne ''){ $rk=[string]$c.Inp[$m.key] }
  $trov=@($res | Where-Object { $_.Ok })
  $lv=$(if($trov.Count -gt 0){ ($trov | Select-Object -First 1).L } else { 'NESSUNO' })
  if($m.ea -like 'ABTG_Guardian*'){ if($trov.Count -gt 0){ Dire ('  Guardian: input uguali al preset 5_Guardian_v118_FTMO (rischio invariato dal K115)') Green; $nK++ } else { Dire '  Guardian: input DIVERSI dal preset 5_Guardian_v118_FTMO' Red; $nN++; foreach($d in ($res[0].D | Select-Object -First 10)){ Dire $d Red } }; continue }
  if($lv -eq 'K115'){ Dire ('  LIVELLO CARICATO: K1,15  OK   (' + $m.key + ' = ' + $rk + ', atteso ' + $m.exp + ')') Green; $nK++ }
  elseif($lv -eq 'RIT'){ Dire ('  LIVELLO CARICATO: RITIRATA (meta del K1,15)   (' + $m.key + ' = ' + $rk + ')') Yellow; $nR++ }
  elseif($lv -eq 'BASE'){ Dire ('  LIVELLO CARICATO: ancora RIGA 4 x1,00 (NON K1,15)   (' + $m.key + ' = ' + $rk + ', K1,15 atteso ' + $m.exp + ')') Yellow; $nB++ }
  else { Dire ('  LIVELLO CARICATO: NESSUNO dei tre (input diversi da tutti i preset)   (' + $m.key + ' = ' + $rk + ', K1,15 atteso ' + $m.exp + ')') Red; $nN++
    $miglior=($res | Where-Object { -not $_.Mis } | Sort-Object Dif | Select-Object -First 1); if($miglior){ Dire ('  il piu vicino e ' + $miglior.L + ' (' + $miglior.Dif + ' differenze):') Red; foreach($d in ($miglior.D | Select-Object -First 12)){ Dire $d Red } } }
  $manc=@($res | Where-Object { $_.Mis } | ForEach-Object { $_.F }); if($manc.Count -gt 0){ Dire ('  preset non trovato in MQL5\Presets: ' + ($manc -join ', ')) Yellow }
  $chiavi=@($c.Inp.Keys | Where-Object { $_ -match '(?i)magic|comment|FridayE|FridayClose|Risk=' } | Sort-Object | Select-Object -First 6)
  foreach($k in $chiavi){ Dire ('    ' + $k + ' = ' + $c.Inp[$k]) Gray } }
Dire '' White
Dire ('RIEPILOGO: trovati sui grafici ' + $nTrov + ' EA su 10  |  K1,15: ' + $nK + '  |  ritirata: ' + $nR + '  |  ancora riga 4 x1,00: ' + $nB + '  |  nessuno dei tre: ' + $nN) Cyan
if($nTrov -gt 0 -and $nB -gt 0 -and $nK -gt 0){ Dire 'ATTENZIONE: livelli MISTI (alcuni K1,15 e altri x1,00): coerente solo se e voluto.' Yellow }
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_K115_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
