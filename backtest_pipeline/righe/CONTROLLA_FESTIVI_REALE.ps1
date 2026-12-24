# MARCATORE_CONTROLLA_FESTIVI_REALE_v1
# SOLA LETTURA, PER IL VPS (terminale del conto REALE BCM 10105439). Controlla FestiviGuard: file installati (SHA), EA compilato, grafico con gli Input giusti (calendario del reale, magic coperti), giornale (avvio, giorni nel calendario, errori). NON tocca ordini, EA, grafici o file del terminale.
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

function InLista($lista,$m){ foreach($p in ($lista -split '[,; ]+')){ if($p -match '^(\d+)-(\d+)$'){ if($m -ge [int64]$Matches[1] -and $m -le [int64]$Matches[2]){ return $true } } elseif($p -match '^\d+$'){ if($m -eq [int64]$p){ return $true } } }; return $false }
$ko=0; $att=0
Dire ('CONTROLLO FESTIVIGUARD SUL REALE ' + $CONTO + '  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
# 1) file
Dire '' White; Dire '1) FILE INSTALLATI' Cyan
$ex5=Join-Path $DATI 'MQL5\Experts\ABTG\ABTG_FestiviGuard.ex5'; $mq5=Join-Path $DATI 'MQL5\Experts\ABTG\ABTG_FestiviGuard.mq5'
if(Test-Path -LiteralPath $ex5){ Dire ('  [OK] ABTG_FestiviGuard.ex5 compilato il ' + (Get-Item -LiteralPath $ex5).LastWriteTime.ToString('yyyy-MM-dd HH:mm')) Green } else { Dire '  [KO] ABTG_FestiviGuard.ex5 NON trovato in MQL5\Experts\ABTG: rilancia la riga INSTALLA_FESTIVI_REALE' Red; $ko++ }
$cal=Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files\abtg_festivi_reale.csv'
if(Test-Path -LiteralPath $cal){ $hc=(Get-FileHash -LiteralPath $cal -Algorithm SHA256).Hash.ToUpperInvariant()
  if($hc -eq '74265DA66E9EA9D95F53262E40E2A577D071A62DC54EB8338F034282DA5DE88A'){ Dire '  [OK] abtg_festivi_reale.csv in Common\Files identico a quello preparato (SHA256 uguale)' Green } else { Dire ('  [!!] abtg_festivi_reale.csv diverso da quello preparato (' + $hc.Substring(0,8) + '...): modificato a mano?') Yellow; $att++ }
  $righe=@((Leggi $cal) -split "`r?`n" | Where-Object { $_.Trim() -ne '' -and -not $_.StartsWith('#') }); Dire ('       giorni nel calendario: ' + $righe.Count + ' (attesi 12); primo: ' + $righe[0]) Gray
} else { Dire '  [KO] abtg_festivi_reale.csv NON trovato in Common\Files' Red; $ko++ }
$pre=Join-Path $DATI 'MQL5\Presets\FestiviGuard_REALE.set'
if(Test-Path -LiteralPath $pre){ if((Get-FileHash -LiteralPath $pre -Algorithm SHA256).Hash.ToUpperInvariant() -eq '1F513EBD653DE481DE90EE900897CB4602DA931A4FBB3834EA8A05A5D3BFD065'){ Dire '  [OK] FestiviGuard_REALE.set presente e identico (SHA256 uguale)' Green } else { Dire '  [!!] FestiviGuard_REALE.set presente ma diverso' Yellow; $att++ } } else { Dire '  [KO] FestiviGuard_REALE.set non trovato in MQL5\Presets' Red; $ko++ }
$cf=Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files\abtg_festivi_calendario.csv'; if(Test-Path -LiteralPath $cf){ Dire '  Nota: nella stessa cartella c e anche abtg_festivi_calendario.csv (calendario FTMO, ora FTMO): il reale NON deve usarlo.' Gray }
# 2) grafico
Dire '' White; Dire '2) GRAFICO CON FESTIVIGUARD' Cyan
$ch=@(); $fonte=''
$idx=Join-Path $DATI 'MQL5\Files\ABTG_DUMP_INDEX.csv'
if(Test-Path -LiteralPath $idx){ $eta=[int]((Get-Date)-(Get-Item -LiteralPath $idx).LastWriteTime).TotalMinutes
  if($eta -le 20){ $fonte='fotografia ABTG_DumpCharts di ' + $eta + ' minuti fa (affidabile)'
    $dirT=@((Join-Path $DATI 'MQL5\Profiles\Templates'),(Join-Path $DATI 'Profiles\Templates'))
    foreach($riga in ((Leggi $idx) -split "`r?`n" | Select-Object -Skip 1)){ $f=$riga -split ';'; if($f.Count -lt 6){ continue }
      $tp=$null; foreach($d in $dirT){ $cc=Join-Path $d $f[4]; if(Test-Path -LiteralPath $cc){ $tp=$cc; break } }; if(-not $tp){ continue }
      $e=ParseEA (Leggi $tp); if($e.Ea -ne ''){ $ch += [pscustomobject]@{Sim=$f[2];Tf=($f[3] -replace '^PERIOD_','');Ea=$e.Ea;Inp=$e.Inp} } } } }
if($fonte -eq ''){ $fonte='profili salvati (.chr): un grafico appena attaccato puo non comparire finche MT5 non salva il profilo (chiudere il terminale lo salva)'
  $pfl=''; foreach($pci in (Join-Path $DATI 'config\common.ini'),(Join-Path $DATI 'Config\common.ini')){ if(Test-Path -LiteralPath $pci){ $pm=[regex]::Match((Leggi $pci),'(?im)^\s*ProfileLast\s*=\s*(.+?)\s*$'); if($pm.Success){ $pfl=$pm.Groups[1].Value } } }
  $dirsC=@((Join-Path $DATI 'MQL5\Profiles\Charts'),(Join-Path $DATI 'Profiles\Charts')) | Where-Object { Test-Path -LiteralPath $_ }
  if($pfl -ne ''){ $dirsC=@($dirsC | ForEach-Object { Join-Path $_ $pfl } | Where-Object { Test-Path -LiteralPath $_ }); $fonte=$fonte + ' - profilo corrente: ' + $pfl }
  foreach($fl in @(Get-ChildItem -LiteralPath $dirsC -Recurse -Filter '*.chr' -ErrorAction SilentlyContinue)){ $tx=Leggi $fl.FullName
    $sym=''; foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim(); if($l.StartsWith('symbol=') -and $sym -eq ''){ $sym=$l.Substring(7) } }
    $e=ParseEA $tx; if($e.Ea -ne ''){ $ch += [pscustomobject]@{Sim=$sym;Tf='';Ea=$e.Ea;Inp=$e.Inp} } } }
Dire ('  Fonte: ' + $fonte) Gray
$fg=@($ch | Where-Object { $_.Ea -like '*FestiviGuard*' })
if($fg.Count -eq 0){ Dire '  [?] nessun grafico con FestiviGuard letto dalla fonte: non significa che non sia attaccato (vedi il giornale qui sotto). Per la certezza esegui ABTG_DumpCharts nel terminale del reale e rilancia questa riga entro 20 minuti.' Yellow; $att++ }
elseif($fg.Count -gt 1){ Dire ('  [KO] ' + $fg.Count + ' grafici con FestiviGuard: ne basta UNO') Red; $ko++ }
else { $g=$fg[0]; Dire ('  [OK] trovato su ' + $g.Sim + ' ' + $g.Tf) Green
  $ic=[string]$g.Inp['InpCalendario']; if($ic -eq 'abtg_festivi_reale.csv'){ Dire '  [OK] InpCalendario = abtg_festivi_reale.csv (calendario del reale, ora BCM)' Green } else { Dire ('  [KO] InpCalendario = "' + $ic + '": deve essere abtg_festivi_reale.csv (altrimenti usa l orario FTMO). Input > Carica > FestiviGuard_REALE.set') Red; $ko++ }
  if([string]$g.Inp['InpSoloLog'] -eq 'false'){ Dire '  [OK] InpSoloLog = false (agisce davvero)' Green } else { Dire ('  [!!] InpSoloLog = ' + $g.Inp['InpSoloLog'] + ': se true NON chiude nulla, scrive solo nel giornale') Yellow; $att++ }
  if([string]$g.Inp['InpTocca_Manuali'] -eq 'false'){ Dire '  [OK] InpTocca_Manuali = false (le operazioni manuali non vengono toccate)' Green } else { Dire ('  [!!] InpTocca_Manuali = ' + $g.Inp['InpTocca_Manuali']) Yellow; $att++ }
  $lo=[string]$g.Inp['InpMagicOro']; $lt=[string]$g.Inp['InpMagicTutti']
  $mg=@(982012,982022,982032,982042,982052,982062,992012,992022,992032,992042,992052,992062,984012,989012,987012,988012); $man=@(); foreach($m in $mg){ if(-not (InLista $lo $m)){ $man += $m } }
  if($man.Count -eq 0){ Dire '  [OK] InpMagicOro copre i 16 magic oro/indice del reale (Golden, ArtuGolden e altri set oro, DowCla, GinoLeoPro, Reaper, MaxBotOro)' Green } else { Dire ('  [KO] InpMagicOro NON copre: ' + ($man -join ', ') + ' (queste posizioni e pendenti NON verrebbero toccati)') Red; $ko++ }
  if(InLista $lt 983012){ Dire '  [OK] InpMagicTutti copre 983012 (YenZoe)' Green } else { Dire '  [KO] InpMagicTutti NON contiene 983012 (YenZoe): non verrebbe toccato' Red; $ko++ } }
# 3) giornale
Dire '' White; Dire '3) GIORNALE ESPERTI (ultimi 3 file)' Cyan
$lgs=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object Name | Select-Object -Last 3)
$av=''; $nc=''; $er=New-Object System.Collections.Generic.List[string]; $az=New-Object System.Collections.Generic.List[string]
foreach($lf in $lgs){ foreach($l in ((Leggi $lf.FullName) -split "`r?`n")){
    if($l -match 'FESTIVI: avviato (v[\d\.]+)'){ $av=$Matches[1] + '  (' + $lf.BaseName + ')' }
    if($l -match 'FESTIVI: (\d+) giorni nel calendario'){ $nc=$Matches[1] }
    if($l -match 'FESTIVI: calendario NON trovato'){ $er.Add($lf.BaseName + ' ' + $l.Trim()) }
    if($l -match 'FESTIVI: (AZIONE|chiusa|cancellato|chiusura FALLITA|\(solo log\))'){ $az.Add($lf.BaseName + ' ' + $l.Trim()) } } }
if($av){ Dire ('  [OK] FestiviGuard avviato: ' + $av) Green } else { Dire '  [?] nessuna riga "FESTIVI: avviato" negli ultimi 3 giornali (controlla che sia attaccato e che Algo Trading sia acceso)' Yellow; $att++ }
if($nc -eq '12'){ Dire '  [OK] FESTIVI: 12 giorni nel calendario' Green } elseif($nc){ Dire ('  [!!] FESTIVI: ' + $nc + ' giorni nel calendario (attesi 12)') Yellow; $att++ } else { Dire '  [?] nessuna riga "N giorni nel calendario"' Yellow; $att++ }
if($er.Count -gt 0){ Dire '  [KO] calendario NON trovato dal EA:' Red; foreach($x in ($er | Select-Object -Last 3)){ Dire ('    ' + $x) Red }; $ko++ }
if($az.Count -gt 0){ Dire '  Azioni di FestiviGuard nel giornale (ultime 8):' Yellow; foreach($x in ($az | Select-Object -Last 8)){ Dire ('    ' + $x) Yellow } } else { Dire '  Nessuna azione di chiusura/cancellazione (normale: il primo giorno in calendario e 31/12/2026 alle 20:30 ora BCM).' Gray }
Dire '' White; Dire '4) DA GUARDARE A MANO: Algo Trading acceso, sorriso sul grafico di FestiviGuard, scritta "prossimo giorno 2026.12.31".' Gray
Dire '' White
if($ko -gt 0){ Dire ('RIEPILOGO: NON OK - ' + $ko + ' problemi seri (righe [KO]). ' + $att + ' avvisi.') Red }
elseif($att -gt 0){ Dire ('RIEPILOGO: PROBABILMENTE OK ma con ' + $att + ' avvisi (righe [!!] o [?]): leggili.') Yellow }
else { Dire 'RIEPILOGO: FESTIVIGUARD SUL REALE OK (file, grafico, Input, giornale).' Green }
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('REALE_FESTIVI_CONTROLLO_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (controllo FestiviGuard reale)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
