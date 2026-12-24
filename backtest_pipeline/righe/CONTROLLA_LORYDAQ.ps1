# MARCATORE_CONTROLLA_LORYDAQ_v1
# SOLA LETTURA, PER IL VPS (terminale FTMO della challenge). Controlla LoryDaq MEDIO: preset in MQL5\Presets (SHA), motore UBS 9.99, grafico US100.cash H1 con magic 997012 e Input uguali al preset, nessun doppione, FestiviGuard con 997011-997013, giornale (avvio, errori, ordini). NON tocca ordini, EA, grafici o file del terminale.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' (imposta $env:FTMO_DATI con la cartella dati del terminale FTMO)') -ForegroundColor Red; return }
$R=New-Object System.Collections.Generic.List[string]; $ko=0; $att=0
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ try { $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() } } catch { return '' }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'') }
function ParseEA($tx){ $inE=$false; $inI=$false; $nm=''; $inp=@{}
  foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim()
    if($l -eq '<expert>'){ $inE=$true; continue }; if($l -eq '</expert>'){ $inE=$false; continue }
    if($inE){ if($l -eq '<inputs>'){ $inI=$true; continue }; if($l -eq '</inputs>'){ $inI=$false; continue }
      if($inI){ $i=$l.IndexOf('='); if($i -gt 0){ $inp[$l.Substring(0,$i)]=$l.Substring($i+1) } } elseif($l.StartsWith('name=') -and $nm -eq ''){ $nm=$l.Substring(5) } } }
  return [pscustomobject]@{Ea=$nm;Inp=$inp} }
function InLista($lista,$m){ foreach($p in ($lista -split '[,; ]+')){ if($p -match '^(\d+)-(\d+)$'){ if($m -ge [int64]$Matches[1] -and $m -le [int64]$Matches[2]){ return $true } } elseif($p -match '^\d+$'){ if($m -eq [int64]$p){ return $true } } }; return $false }
function ParseSet($tx){ $d=@{}; foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim(); if($l -eq '' -or $l.StartsWith(';')){ continue }; $i=$l.IndexOf('='); if($i -gt 0){ $v=$l.Substring($i+1); $j=$v.IndexOf('||'); if($j -ge 0){ $v=$v.Substring(0,$j) }; $d[$l.Substring(0,$i)]=$v } }; return $d }
function SoloNum($v){ $x=0.0; if([double]::TryParse(([string]$v).Replace(',','.'),[Globalization.NumberStyles]::Float,[Globalization.CultureInfo]::InvariantCulture,[ref]$x)){ return $x }; return $null }
function Uguali($a,$b){ $a=[string]$a; $b=[string]$b; if($a -eq $b){ return $true }; if($a.ToLowerInvariant() -eq $b.ToLowerInvariant()){ return $true }; $na=SoloNum $a; $nb=SoloNum $b; if($na -ne $null -and $nb -ne $null -and [math]::Abs($na-$nb) -lt 0.0000001){ return $true }; return $false }
Dire ('CONTROLLO LORYDAQ MEDIO  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
# 1) preset
Dire '' White; Dire '1) PRESET IN MQL5\PRESETS' Cyan
$setP=Join-Path $DATI 'MQL5\Presets\20_LoryDaq_MEDIO_FTMO.set'; $SETD=@{}
if(Test-Path -LiteralPath $setP){ $H=(Get-FileHash -LiteralPath $setP -Algorithm SHA256).Hash.ToUpperInvariant()
  if($H -eq '77FDFBF581196FB4F8D6E8611C059A1340FC533FC57E79B5D9CA8AAD168CDBD1'){ Dire '  [OK] 20_LoryDaq_MEDIO_FTMO.set presente e identico al set provato (SHA256 uguale)' Green } else { Dire ('  [KO] 20_LoryDaq_MEDIO_FTMO.set presente ma SHA256 DIVERSO (' + $H.Substring(0,8) + '...): rilancia la riga PREPARA_FTMO_LORYDAQ') Red; $ko++ }
  $SETD=ParseSet (Leggi $setP) } else { Dire '  [KO] 20_LoryDaq_MEDIO_FTMO.set NON trovato in MQL5\Presets: rilancia la riga PREPARA_FTMO_LORYDAQ' Red; $ko++ }
# 2) motore UBS
Dire '' White; Dire '2) MOTORE UBS' Cyan
$mot=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Experts') -Recurse -Filter 'Ultimate_Breakout_EA_FES_V9.99.ex5' -ErrorAction SilentlyContinue | Select-Object -First 1)
if($mot.Count -gt 0){ Dire ('  [OK] ' + $mot[0].FullName.Substring($DATI.Length) + ' (' + $mot[0].LastWriteTime.ToString('yyyy-MM-dd') + ')') Green } else { Dire '  [KO] Ultimate_Breakout_EA_FES_V9.99.ex5 NON trovato in MQL5\Experts' Red; $ko++ }
# 3) grafici
Dire '' White; Dire '3) GRAFICO US100.cash H1 CON LORYDAQ' Cyan
$ch=New-Object System.Collections.Generic.List[object]; $fonte=''
$idx=Join-Path $DATI 'MQL5\Files\ABTG_DUMP_INDEX.csv'
if(Test-Path -LiteralPath $idx){ $eta=[int]((Get-Date)-(Get-Item -LiteralPath $idx).LastWriteTime).TotalMinutes
  if($eta -le 20){ $dirT=@((Join-Path $DATI 'MQL5\Profiles\Templates'),(Join-Path $DATI 'Profiles\Templates'))
    foreach($riga in ((Leggi $idx) -split "`r?`n" | Select-Object -Skip 1)){ $f=$riga -split ';'; if($f.Count -lt 6){ continue }
      $tp=$null; foreach($d in $dirT){ $c=Join-Path $d $f[4]; if(Test-Path -LiteralPath $c){ $tp=$c; break } }; if(-not $tp){ continue }
      $e=ParseEA (Leggi $tp); $ch.Add([pscustomobject]@{Ea=$e.Ea;Sim=$f[2];Tf=($f[3] -replace '^PERIOD_','');Inp=$e.Inp}) }
    $fonte='fotografia ABTG_DumpCharts di ' + $eta + ' minuti fa (affidabile)' } }
if($ch.Count -eq 0){ foreach($f in @(Get-ChildItem -LiteralPath (Join-Path $DATI 'Profiles\Charts') -Recurse -Filter '*.chr' -ErrorAction SilentlyContinue)){ $tx=Leggi $f.FullName; $e=ParseEA $tx; $sym=''; $per=''
    foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim(); if($l.StartsWith('symbol=') -and $sym -eq ''){ $sym=$l.Substring(7) }; if($l.StartsWith('period_type=') -and $per -eq ''){ $per=$l.Substring(12) } }
    if($e.Ea -ne ''){ $ch.Add([pscustomobject]@{Ea=$e.Ea;Sim=$sym;Tf=$per;Inp=$e.Inp}) } }
  if($ch.Count -gt 0){ $fonte='profili salvati .chr (possono essere vecchi finche MT5 non salva il profilo)' } }
$mio=@($ch | Where-Object { [string]$_.Inp['EA_MagicNumber'] -eq '997012' })
if($ch.Count -eq 0){ Dire '  [?] nessun grafico letto ne da fotografia ne da profili: non significa che LoryDaq non sia attaccato. Per la certezza lancia ABTG_DumpCharts e rilancia questa riga entro 20 minuti; intanto guarda il giornale qui sotto.' Yellow; $att++ }
else { Dire ('  Fonte: ' + $fonte) Gray
  if($mio.Count -eq 0){ Dire '  [KO] nessun grafico con EA_MagicNumber 997012: LoryDaq MEDIO non risulta attaccato (o la fonte e vecchia)' Red; $ko++ }
  elseif($mio.Count -gt 1){ Dire ('  [KO] ' + $mio.Count + ' grafici con magic 997012: DOPPIONE, tieni un solo grafico') Red; $ko++ }
  else { $g=$mio[0]; Dire ('  [OK] trovato: ' + $g.Ea + ' su ' + $g.Sim + ' ' + $g.Tf) Green
    if($g.Sim -ne 'US100.cash'){ Dire ('  [KO] simbolo del grafico ' + $g.Sim + ' invece di US100.cash') Red; $ko++ }
    if($g.Tf -ne '' -and $g.Tf -notmatch '^(H1|1|60|16385)$'){ Dire ('  [!!] periodo letto "' + $g.Tf + '": deve essere H1 (come NasLory)') Yellow; $att++ }
    if($g.Ea -notlike '*Ultimate_Breakout*'){ Dire ('  [KO] EA sul grafico: ' + $g.Ea + ' (atteso Ultimate_Breakout_EA_FES_V9.99)') Red; $ko++ }
    $crit=@('EA_MagicNumber','StartLots','Risk','ForceSymbol','ST1_Timeframe','FridayEnd','KillPending','KillOpen','UseTradingTimeZones'); $diff=@(); $conf=0
    foreach($k in $crit){ if($SETD.ContainsKey($k)){ if($g.Inp.ContainsKey($k)){ if(Uguali $g.Inp[$k] $SETD[$k]){ $conf++ } else { $diff += ($k + ': grafico=' + $g.Inp[$k] + '  preset=' + $SETD[$k]) } } else { $diff += ($k + ': non letto nel grafico') } } }
    if($diff.Count -eq 0){ Dire ('  [OK] Input critici uguali al preset (' + $conf + '/' + $crit.Count + '): magic 997012, StartLots 3,2, Risk 0, ForceSymbol US100.cash, H1, venerdi 21:30, KillPending/KillOpen') Green } else { foreach($x in $diff){ Dire ('  [KO] ' + $x) Red }; $ko++ }
    $cm=[string]$g.Inp['EA_Comment']; if($cm -eq 'LoryDaq MEDIO'){ Dire ('  [OK] commento del grafico: ' + $cm.Length + ' caratteri, "LoryDaq MEDIO"') Green } else { Dire ('  [KO] commento del grafico diverso da LoryDaq MEDIO: ' + $cm) Red; $ko++ }
    $tot=0; $dd=0; foreach($k in $g.Inp.Keys){ if($SETD.ContainsKey($k)){ $tot++; if(-not (Uguali $g.Inp[$k] $SETD[$k])){ $dd++ } } }
    Dire ('  Confronto completo: ' + $tot + ' parametri in comune, ' + $dd + ' diversi dal preset (ignora il commento: ' + $(if($cm -eq 'LoryDaq MEDIO'){'ok'}else{'diverso'}) + ')') $(if($dd -le 1){'Gray'}else{'Yellow'}); if($dd -gt 1){ $att++ } }
  $nl=@($ch | Where-Object { [string]$_.Inp['EA_MagicNumber'] -eq '985012' })
  if($nl.Count -ge 1){ Dire ('  NasLory MEDIO (985012): ' + $nl[0].Sim + ' ' + $nl[0].Tf + ' - stesso simbolo e periodo di LoryDaq ma deve essere un ALTRO grafico (un solo EA per grafico)') Gray }
  $altri=@($ch | Where-Object { [string]$_.Inp['EA_MagicNumber'] -match '^99701(1|3)$' }); if($altri.Count -gt 0){ Dire ('  [!!] ci sono grafici con magic 997011 o 997013 (profili PROP/ALTO di LoryDaq): ne serve UNO solo') Yellow; $att++ } }
# 4) FestiviGuard
Dire '' White; Dire '4) FESTIVIGUARD COPRE LORYDAQ' Cyan
$fg=@($ch | Where-Object { $_.Ea -like '*ABTG_FestiviGuard*' } | Select-Object -First 1)
if($fg.Count -gt 0){ $lo=[string]$fg[0].Inp['InpMagicOro']; if(InLista $lo 997012){ Dire '  [OK] InpMagicOro di FestiviGuard contiene 997012' Green } else { Dire '  [KO] InpMagicOro di FestiviGuard NON contiene 997012: F7 sul suo grafico e aggiungi ,997011-997013' Red; $ko++ } }
else { Dire '  [?] FestiviGuard non letto (fonte): controlla a mano F7 > Input > InpMagicOro con 997011-997013' Yellow; $att++ }
# 5) giornale
Dire '' White; Dire '5) GIORNALE ESPERTI (ultimi 3 file)' Cyan
$lgs=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object Name | Select-Object -Last 3)
$caric=''; $ord=New-Object System.Collections.Generic.List[string]; $err=New-Object System.Collections.Generic.List[string]
foreach($lf in $lgs){ foreach($l in ((Leggi $lf.FullName) -split "`r?`n")){ $hh=''; if($l -match '(\d\d:\d\d:\d\d)'){ $hh=$Matches[1] }
    if($l -match '(?i)expert\s+Ultimate_Breakout\S*\s+\(US100\.cash,H1\)\s+(loaded successfully|removed)'){ $caric=$Matches[1] + '  (' + $lf.BaseName + ' ' + $hh + ')' }
    $tsla = ($l -match 'US100') -or ($l -match '997012') -or ($l -match 'LoryDaq')
    if($tsla -and $l -match '(?i)(invalid|failed|rejected|error|not enough|no money|market closed|off quotes|trade is disabled)'){ $err.Add(($lf.BaseName + ' ' + $l.Trim())) }
    elseif($tsla -and $l -match '(?i)(order|deal|position|buy|sell|stop|limit)'){ if($l -match '997012|\(US100\.cash,H1\)'){ $ord.Add(($lf.BaseName + ' ' + $l.Trim())) } } } }
if($caric){ Dire ('  Ultimo evento EA su US100.cash,H1: ' + $caric) $(if($caric -match '^removed'){'Red'}else{'Green'}); if($caric -match '^removed'){ $ko++ } } else { Dire '  Nessun evento loaded/removed su US100.cash,H1 negli ultimi 3 giornali (normale se caricato prima; se e appena stato attaccato dovrebbe esserci).' Yellow; $att++ }
if($err.Count -gt 0){ Dire ('  [!!] ' + $err.Count + ' righe con errori su US100.cash/997012 (possono essere di NasLory, stesso simbolo) (ultime 8):') Yellow; foreach($x in ($err | Select-Object -Last 8)){ Dire ('    ' + $x) Yellow }; $att++ } else { Dire '  Nessun errore (invalid/failed/rejected...) su US100.cash o 997012 negli ultimi 3 giornali.' Green }
if($ord.Count -gt 0){ Dire ('  Righe di ordini di LoryDaq (ultime 8):') Gray; foreach($x in ($ord | Select-Object -Last 8)){ Dire ('    ' + $x) Gray } } else { Dire '  Nessun ordine di LoryDaq nel giornale (normale se non ha ancora avuto segnali: US100.cash 01:05-23:50 server, lun-ven).' Gray }
# 6) terminale
Dire '' White; Dire '6) TERMINALE E ALGO TRADING' Cyan
$pr=@(Get-Process -Name terminal64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -and $_.Path -like '*FTMO_P4*' }); if($pr.Count -gt 0){ Dire '  [OK] terminale FTMO_P4 in esecuzione' Green } else { Dire '  [?] terminale FTMO_P4 non risulta in esecuzione (se il VPS ha un altro percorso ignora)' Yellow }
Dire '  Da guardare a mano: Algo Trading acceso e sorriso sul grafico US100.cash H1. Al primo ordine pendente il volume atteso e circa 1,2x StartLots, cioe ~3,9 lotti (se molto diverso o 0,01: stacca l EA).' Gray
Dire '' White
if($ko -gt 0){ Dire ('RIEPILOGO: NON OK - ' + $ko + ' problemi seri (righe [KO]). ' + $att + ' avvisi.') Red }
elseif($att -gt 0){ Dire ('RIEPILOGO: PROBABILMENTE OK ma con ' + $att + ' avvisi (righe [!!] o [?]): leggili.') Yellow }
else { Dire 'RIEPILOGO: LORYDAQ MEDIO OK (preset, motore, grafico, Input, FestiviGuard, giornale).' Green }
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('LORYDAQ_CONTROLLO_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (controllo LoryDaq)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
