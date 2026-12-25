# MARCATORE_CONTROLLA_DOWCLA_L3_v1
# SOLA LETTURA, PER IL VPS (terminale FTMO della challenge). Controlla DowCla MEDIO con StartLots 3: preset in MQL5\Presets (SHA), motore UBS 9.99, UN SOLO grafico US30.cash M15 con magic 984012 e Input uguali al preset (StartLots 3), FestiviGuard con 984011-984013, giornale (avvio, errori, ordini). NON tocca ordini, EA, grafici o file del terminale.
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
Dire ('CONTROLLO DOWCLA MEDIO L3  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
# 1) preset
Dire '' White; Dire '1) PRESET IN MQL5\PRESETS' Cyan
$setP=Join-Path $DATI 'MQL5\Presets\8_DowCla_MEDIO_FTMO_L3.set'; $SETD=@{}
if(Test-Path -LiteralPath $setP){ $H=(Get-FileHash -LiteralPath $setP -Algorithm SHA256).Hash.ToUpperInvariant()
  if($H -eq 'A08178AA022A36BF17B9F4D8909AC92D19AE51C1A40F3293697445EF7B1C96A8'){ Dire '  [OK] 8_DowCla_MEDIO_FTMO_L3.set presente e identico al set provato (SHA256 uguale)' Green } else { Dire ('  [KO] 8_DowCla_MEDIO_FTMO_L3.set presente ma SHA256 DIVERSO (' + $H.Substring(0,8) + '...): rilancia la riga PREPARA_FTMO_DOWCLA_L3') Red; $ko++ }
  $SETD=ParseSet (Leggi $setP) } else { Dire '  [KO] 8_DowCla_MEDIO_FTMO_L3.set NON trovato in MQL5\Presets: rilancia la riga PREPARA_FTMO_DOWCLA_L3' Red; $ko++ }
# 2) motore UBS
Dire '' White; Dire '2) MOTORE UBS' Cyan
$mot=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Experts') -Recurse -Filter 'Ultimate_Breakout_EA_FES_V9.99.ex5' -ErrorAction SilentlyContinue | Select-Object -First 1)
if($mot.Count -gt 0){ Dire ('  [OK] ' + $mot[0].FullName.Substring($DATI.Length) + ' (' + $mot[0].LastWriteTime.ToString('yyyy-MM-dd') + ')') Green } else { Dire '  [KO] Ultimate_Breakout_EA_FES_V9.99.ex5 NON trovato in MQL5\Experts' Red; $ko++ }
# 3) grafici
Dire '' White; Dire '3) GRAFICO US30.cash M15 CON DOWCLA (UNO SOLO)' Cyan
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
$mio=@($ch | Where-Object { [string]$_.Inp['EA_MagicNumber'] -eq '984012' })
if($ch.Count -eq 0){ Dire '  [?] nessun grafico letto ne da fotografia ne da profili: non significa che DowCla non sia attaccato. Per la certezza lancia ABTG_DumpCharts e rilancia questa riga entro 20 minuti; intanto guarda il giornale qui sotto.' Yellow; $att++ }
else { Dire ('  Fonte: ' + $fonte) Gray
  if($mio.Count -eq 0){ Dire '  [KO] nessun grafico con EA_MagicNumber 984012: DowCla MEDIO non risulta attaccato (o la fonte e vecchia)' Red; $ko++ }
  elseif($mio.Count -gt 1){ Dire ('  [KO] ' + $mio.Count + ' grafici con magic 984012: DOPPIONE (il vecchio DowCla con StartLots 4 e ancora attaccato?), tieni un solo grafico') Red; $ko++ }
  else { $g=$mio[0]; Dire ('  [OK] trovato: ' + $g.Ea + ' su ' + $g.Sim + ' ' + $g.Tf) Green
    if($g.Sim -ne 'US30.cash'){ Dire ('  [KO] simbolo del grafico ' + $g.Sim + ' invece di US30.cash') Red; $ko++ }
    if($g.Tf -ne '' -and $g.Tf -notmatch '^(M15|15)$'){ Dire ('  [!!] periodo letto "' + $g.Tf + '": deve essere M15') Yellow; $att++ }
    if($g.Ea -notlike '*Ultimate_Breakout*'){ Dire ('  [KO] EA sul grafico: ' + $g.Ea + ' (atteso Ultimate_Breakout_EA_FES_V9.99)') Red; $ko++ }
    $crit=@('EA_MagicNumber','StartLots','Risk','ForceSymbol','ST1_Timeframe','FridayEnd','KillPending','KillOpen','UseTradingTimeZones'); $diff=@(); $conf=0
    foreach($k in $crit){ if($SETD.ContainsKey($k)){ if($g.Inp.ContainsKey($k)){ if(Uguali $g.Inp[$k] $SETD[$k]){ $conf++ } else { $diff += ($k + ': grafico=' + $g.Inp[$k] + '  preset=' + $SETD[$k]) } } else { $diff += ($k + ': non letto nel grafico') } } }
    if($diff.Count -eq 0){ Dire ('  [OK] Input critici uguali al preset (' + $conf + '/' + $crit.Count + '): magic 984012, StartLots 3, Risk 0, ForceSymbol US30.cash, venerdi 21:30, KillPending/KillOpen') Green } else { foreach($x in $diff){ Dire ('  [KO] ' + $x) Red }; $ko++ }
    $cm=[string]$g.Inp['EA_Comment']; if($cm -eq 'DowCla MEDIO'){ Dire ('  [OK] commento del grafico: "DowCla MEDIO"') Green } else { Dire ('  [KO] commento del grafico diverso da DowCla MEDIO: ' + $cm) Red; $ko++ }
    $tot=0; $dd=0; foreach($k in $g.Inp.Keys){ if($SETD.ContainsKey($k)){ $tot++; if(-not (Uguali $g.Inp[$k] $SETD[$k])){ $dd++ } } }
    Dire ('  Confronto completo: ' + $tot + ' parametri in comune, ' + $dd + ' diversi dal preset (ignora il commento: ' + $(if($cm -eq 'DowCla MEDIO'){'ok'}else{'diverso'}) + ')') $(if($dd -le 1){'Gray'}else{'Yellow'}); if($dd -gt 1){ $att++ } }
  $nl=@($ch | Where-Object { [string]$_.Inp['EA_MagicNumber'] -eq '994012' })
  if($nl.Count -ge 1){ Dire ('  ScalpTommy MEDIO (994012): ' + $nl[0].Sim + ' ' + $nl[0].Tf + ' - stesso simbolo di DowCla ma altro periodo e altro grafico (normale)') Gray }
  $altri=@($ch | Where-Object { [string]$_.Inp['EA_MagicNumber'] -match '^98401(1|3)$' }); if($altri.Count -gt 0){ Dire ('  [!!] ci sono grafici con magic 984011 o 984013 (profili PROP/ALTO di DowCla): ne serve UNO solo') Yellow; $att++ } }
# 4) FestiviGuard
Dire '' White; Dire '4) FESTIVIGUARD COPRE DOWCLA' Cyan
$fg=@($ch | Where-Object { $_.Ea -like '*ABTG_FestiviGuard*' } | Select-Object -First 1)
if($fg.Count -gt 0){ $lo=[string]$fg[0].Inp['InpMagicOro']; if(InLista $lo 984012){ Dire '  [OK] InpMagicOro di FestiviGuard contiene 984012' Green } else { Dire '  [KO] InpMagicOro di FestiviGuard NON contiene 984012: F7 sul suo grafico e aggiungi ,984011-984013' Red; $ko++ } }
else { Dire '  [?] FestiviGuard non letto (fonte): controlla a mano F7 > Input > InpMagicOro con 984011-984013' Yellow; $att++ }
# 5) giornale
Dire '' White; Dire '5) GIORNALE ESPERTI (ultimi 3 file)' Cyan
$lgs=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object Name | Select-Object -Last 3)
$caric=''; $ord=New-Object System.Collections.Generic.List[string]; $err=New-Object System.Collections.Generic.List[string]
foreach($lf in $lgs){ foreach($l in ((Leggi $lf.FullName) -split "`r?`n")){ $hh=''; if($l -match '(\d\d:\d\d:\d\d)'){ $hh=$Matches[1] }
    if($l -match '(?i)expert\s+Ultimate_Breakout\S*\s+\(US30\.cash,M15\)\s+(loaded successfully|removed)'){ $caric=$Matches[1] + '  (' + $lf.BaseName + ' ' + $hh + ')' }
    $tsla = ($l -match 'US30') -or ($l -match '984012') -or ($l -match 'DowCla')
    if($tsla -and $l -match '(?i)(invalid|failed|rejected|error|not enough|no money|market closed|off quotes|trade is disabled)'){ $err.Add(($lf.BaseName + ' ' + $l.Trim())) }
    elseif($tsla -and $l -match '(?i)(order|deal|position|buy|sell|stop|limit)'){ if($l -match '984012|\(US30\.cash,M15\)'){ $ord.Add(($lf.BaseName + ' ' + $l.Trim())) } } } }
if($caric){ Dire ('  Ultimo evento EA su US30.cash,M15: ' + $caric) $(if($caric -match '^removed'){'Yellow'}else{'Green'}); if($caric -match '^removed'){ Dire '  [!!] l ultimo evento e una RIMOZIONE: e normale se hai appena tolto il vecchio DowCla; conta che la sezione 3 trovi il grafico con magic 984012 e StartLots 3 (da fotografia recente).' Yellow; $att++ } } else { Dire '  Nessun evento loaded/removed su US30.cash,M15 negli ultimi 3 giornali (normale se caricato prima; se e appena stato attaccato dovrebbe esserci).' Yellow; $att++ }
if($err.Count -gt 0){ Dire ('  [!!] ' + $err.Count + ' righe con errori su US30.cash/984012 (possono essere di ScalpTommy o DowMax, stesso simbolo) (ultime 8):') Yellow; foreach($x in ($err | Select-Object -Last 8)){ Dire ('    ' + $x) Yellow }; $att++ } else { Dire '  Nessun errore (invalid/failed/rejected...) su US30.cash o 984012 negli ultimi 3 giornali.' Green }
if($ord.Count -gt 0){ Dire ('  Righe di ordini di DowCla (ultime 8):') Gray; foreach($x in ($ord | Select-Object -Last 8)){ Dire ('    ' + $x) Gray } } else { Dire '  Nessun ordine di DowCla nel giornale (normale se non ha ancora avuto segnali: US30.cash lun-ven).' Gray }
# 6) terminale
Dire '' White; Dire '6) TERMINALE E ALGO TRADING' Cyan
$pr=@(Get-Process -Name terminal64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -and $_.Path -like '*FTMO_P4*' }); if($pr.Count -gt 0){ Dire '  [OK] terminale FTMO_P4 in esecuzione' Green } else { Dire '  [?] terminale FTMO_P4 non risulta in esecuzione (se il VPS ha un altro percorso ignora)' Yellow }
Dire '  Da guardare a mano: Algo Trading acceso e sorriso sul grafico US30.cash M15. Al primo ordine pendente il volume atteso e circa 0,72-0,75 x quello di prima, cioe ~1,8 lotti invece di ~2,4 (se molto diverso: stacca l EA e mandami lo screenshot). Cancella a mano eventuali pendenti 984012 da 2,4 lotti rimasti del vecchio EA.' Gray
Dire '' White
if($ko -gt 0){ Dire ('RIEPILOGO: NON OK - ' + $ko + ' problemi seri (righe [KO]). ' + $att + ' avvisi.') Red }
elseif($att -gt 0){ Dire ('RIEPILOGO: PROBABILMENTE OK ma con ' + $att + ' avvisi (righe [!!] o [?]): leggili.') Yellow }
else { Dire 'RIEPILOGO: DOWCLA MEDIO L3 OK (preset, motore, grafico, Input, FestiviGuard, giornale).' Green }
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('DOWCLA_L3_CONTROLLO_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (controllo DowCla L3)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
