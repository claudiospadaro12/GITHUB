# MARCATORE_TESTER_ICHIMOKUVEN_v1
# Installa e COMPILA Gold_Ichimoku_TK_ATR_EA.mq5 v3.10 (chiusura del venerdi) + preset Gold_Ichimoku_TK_Venerdi.set (chiusura 20:30 server, niente ingressi dopo le 19:30; resto = default dell'EA, rischio 0,5%) nel terminale PRINCIPALE BCM, poi lancia nel Strategy Tester XAUUSD H1: TICK reali 2024-07-10 -> 2026-11-01, 1 minuto stessa finestra, 1 minuto 2015-01 -> 2024-07, 1 minuto 2004-01 -> 2015-01. Zip sul Desktop. Non apre ordini sul conto.
$ErrorActionPreference='Continue'; $INV=[Globalization.CultureInfo]::InvariantCulture
function Fermo($m){ Write-Host ''; Write-Host ('FERMO: ' + $m) -ForegroundColor Red; Write-Host 'NIENTE E STATO AVVIATO.' -ForegroundColor Red; return }
if($env:COMPUTERNAME -ne 'DESKTOP-H4D7CAJ'){ Fermo ('questa riga e per il PC di backtest DESKTOP-H4D7CAJ. Qui: ' + $env:COMPUTERNAME); return }
$INST='C:\Program Files\BCM Markets MT5 Terminal'; $EXE=Join-Path $INST 'terminal64.exe'
if(-not (Test-Path -LiteralPath $EXE)){ Fermo ('manca ' + $EXE); return }
$vivi=@(Get-Process -Name terminal64 -ErrorAction SilentlyContinue | Where-Object { (-not $_.Path) -or $_.Path.StartsWith($INST + '\',[StringComparison]::OrdinalIgnoreCase) })
if($vivi.Count -gt 0){ Fermo 'MT5 BCM principale e APERTO: chiudilo (File > Esci) e rilancia.'; return }
$DATI=$null; $baseT=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $c0=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace '[\r\n\0]','').Trim(); if($c0 -ieq $INST){ $DATI=$o.FullName } } }
if(-not $DATI){ Fermo 'non trovo la cartella dati del terminale BCM principale.'; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$MEE=Join-Path $INST 'metaeditor64.exe'; if(-not (Test-Path -LiteralPath $MEE)){ Fermo ('manca ' + $MEE); return }
$PIN='e808e223bda8506d348334193f9dd6cd1ec3122b'; $stamp=(Get-Date).ToString('yyyyMMdd_HHmmss',$INV)
$FILES=@( @{ src='mql5/Experts/Gold_Ichimoku_TK_ATR_EA.mq5'; dst=(Join-Path $DATI 'MQL5\Experts\Gold_Ichimoku_TK_ATR_EA.mq5'); h='39C33EFF2AD9C938272EB29AF9D9BDB06358B53E7D686BF61B8B703A186F26EA'; solo=$false }, @{ src='mql5/Include/ABTG_PausaGuardian.mqh'; dst=(Join-Path $DATI 'MQL5\Include\ABTG_PausaGuardian.mqh'); h='3EC971152E85E0082488CC4243FF45AE09948C191D52AB96050B48F94641A737'; solo=$true }, @{ src='mql5/Presets/Gold_Ichimoku_TK_Venerdi.set'; dst=(Join-Path $DATI 'MQL5\Presets\Gold_Ichimoku_TK_Venerdi.set'); h='55556803F632019FCA85B77C81C3C3266E45D78B1487168B54B30E18B318268E'; solo=$false }, @{ src='mql5/Presets/Gold_Ichimoku_TK_Venerdi.set'; dst=(Join-Path $DATI 'MQL5\Profiles\Tester\Gold_Ichimoku_TK_Venerdi.set'); h='55556803F632019FCA85B77C81C3C3266E45D78B1487168B54B30E18B318268E'; solo=$false } )
$W0=Join-Path $env:TEMP 'ichimoku'; New-Item -ItemType Directory -Force -Path $W0 | Out-Null
foreach($x in $FILES){ $tmp=Join-Path $W0 ([IO.Path]::GetFileName($x.dst)); Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue; irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/' + $x.src + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp; $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $x.h){ Fermo ('SHA256 diverso per ' + $x.src + ': ' + $H); return } }
foreach($x in $FILES){ $tmp=Join-Path $W0 ([IO.Path]::GetFileName($x.dst)); New-Item -ItemType Directory -Force -Path (Split-Path $x.dst) | Out-Null; if($x.solo -and (Test-Path -LiteralPath $x.dst)){ Write-Host ('Gia presente (non toccato): ' + $x.dst) -ForegroundColor Green; continue }; if(Test-Path -LiteralPath $x.dst){ Copy-Item -LiteralPath $x.dst -Destination ($x.dst + '.bak_' + $stamp) -Force }; Copy-Item -LiteralPath $tmp -Destination $x.dst -Force; Write-Host ('Copiato: ' + $x.dst) -ForegroundColor Green }
$mq5=$FILES[0].dst; $ex5=[IO.Path]::ChangeExtension($mq5,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue
$desk=[Environment]::GetFolderPath('Desktop'); $od=Join-Path $desk 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$clog=Join-Path $od ('ICHIMOKUVEN_compilazione_' + $stamp + '.log')
[void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $mq5 + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $clog + '"') -PassThru -Wait)
$esito='NESSUN LOG'; if(Test-Path -LiteralPath $clog){ $b=[IO.File]::ReadAllBytes($clog); $tx=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }); $m=[regex]::Match($tx,'Result:\s*(\d+) errors?,\s*(\d+) warnings?'); if($m.Success){ $esito=('errori ' + $m.Groups[1].Value + ', avvisi ' + $m.Groups[2].Value) }; ($tx -split "`r?`n" | Where-Object { $_ -match 'error' } | Select-Object -First 25) | ForEach-Object { Write-Host $_ -ForegroundColor Red } }
if(-not ((Test-Path -LiteralPath $ex5) -and $esito -match 'errori 0')){ Write-Host ('COMPILAZIONE NON RIUSCITA (' + $esito + '): NIENTE TEST. Allega il log qui sotto.') -ForegroundColor Red; Write-Host $clog -ForegroundColor Black -BackgroundColor Yellow; try { if(Test-Path -LiteralPath $clog){ Start-Process explorer.exe -ArgumentList ('/select,"' + $clog + '"') } } catch { }; return }
Write-Host ('COMPILATO: ' + $esito) -ForegroundColor Green
# nessun EA attaccato ai grafici del profilo attivo
$profilo='Default'; $ini0=Join-Path $DATI 'config\common.ini'
if(Test-Path -LiteralPath $ini0){ $tx0=Get-Content -LiteralPath $ini0 -Raw -Encoding Unicode; if(-not $tx0 -or $tx0.Length -lt 5){ $tx0=Get-Content -LiteralPath $ini0 -Raw }; $m=[regex]::Match($tx0,'(?im)^\s*ProfileLast\s*=\s*(.+?)\s*$'); if($m.Success){ $profilo=$m.Groups[1].Value.Trim() } }
$dirChr=Join-Path $DATI ('MQL5\Profiles\Charts\' + $profilo); $sedie=@()
if(Test-Path -LiteralPath $dirChr){ foreach($c in @(Get-ChildItem -LiteralPath $dirChr -Filter *.chr -File -ErrorAction SilentlyContinue)){ $t=''; try { $b=[IO.File]::ReadAllBytes($c.FullName); $t=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }) } catch { Fermo ('non riesco a leggere ' + $c.FullName); return }; if($t -match '(?im)^\s*<expert>'){ $sedie += $c.Name } } }
if($sedie.Count -gt 0){ Fermo ('nel profilo "' + $profilo + '" ci sono EA attaccati ai grafici (' + ($sedie -join ', ') + '): lanciare il terminale li farebbe ripartire sul demo. Stacca le sedie o cambia profilo.'); return }
Write-Host ('Profilo "' + $profilo + '": nessun EA attaccato. Avvio il tester...') -ForegroundColor Green
$W=Join-Path $env:USERPROFILE 'abtg_sonde'; New-Item -ItemType Directory -Force -Path $W | Out-Null
$raccolta=Join-Path $od ('ICHIMOKUVEN_' + $stamp); New-Item -ItemType Directory -Force -Path $raccolta | Out-Null; Copy-Item -LiteralPath $clog -Destination $raccolta -Force -ErrorAction SilentlyContinue
$script:ok=$true
function Corsa($model,$tag,$minuti,$da,$a){
  $rep='ICHIMOKUVEN_' + $tag + '_' + $stamp; $iniRun=Join-Path $W ('ichimoku_' + $tag + '_' + $stamp + '.ini')
  $L=@('[Tester]','Expert=Gold_Ichimoku_TK_ATR_EA','ExpertParameters=Gold_Ichimoku_TK_Venerdi.set','Symbol=XAUUSD','Period=H1','Optimization=0',('Model=' + $model),('FromDate=' + $da),('ToDate=' + $a),'ForwardMode=0','Deposit=100000','Currency=EUR','Leverage=100','ExecutionMode=0','Visual=0',('Report=' + $rep),'ReplaceReport=1','ShutdownTerminal=1')
  Set-Content -LiteralPath $iniRun -Value ($L -join "`r`n") -Encoding Unicode
  Write-Host ('Avvio la corsa ' + $tag + ' (modello ' + $model + ')...') -ForegroundColor Cyan
  $t0=Get-Date; $p=Start-Process -FilePath $EXE -ArgumentList ('/config:"' + $iniRun + '"') -PassThru; $scad=(Get-Date).AddMinutes($minuti); $ult=Get-Date
  while(-not $p.HasExited -and (Get-Date) -lt $scad){ Start-Sleep -Seconds 10; if(((Get-Date) - $ult).TotalSeconds -ge 60){ Write-Host ('  ... ' + $tag + ' in corso da ' + [int]((Get-Date) - $t0).TotalMinutes + ' min'); $ult=Get-Date } }
  if(-not $p.HasExited){ Write-Host ('ATTENZIONE: la corsa ' + $tag + ' non e finita entro ' + $minuti + ' minuti. NON chiudo il terminale: guardalo a mano.') -ForegroundColor Yellow; $script:ok=$false }
  foreach($dir in @($DATI,$INST)){ foreach($f in @(Get-ChildItem -LiteralPath $dir -Filter ($rep + '*') -File -ErrorAction SilentlyContinue)){ Copy-Item -LiteralPath $f.FullName -Destination $raccolta -Force } }
  $logs=Join-Path $DATI 'Tester'; foreach($lg in @(Get-ChildItem -LiteralPath $logs -Recurse -Filter '*.log' -File -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -ge $t0 -and $_.Directory.Name -eq 'logs' })){ Copy-Item -LiteralPath $lg.FullName -Destination (Join-Path $raccolta ('journal_' + $tag + '_' + $lg.Directory.Parent.Name + '_' + $lg.Name)) -Force }
  Copy-Item -LiteralPath $iniRun -Destination $raccolta -Force
}
Corsa 4 'TICK' 240 '2024.07.10' '2026.11.01'
if($script:ok){ Corsa 1 'M1' 60 '2024.07.10' '2026.11.01' }
if($script:ok){ Corsa 1 'M1LUNGO' 150 '2015.01.01' '2024.07.01' }
if($script:ok){ Corsa 1 'M1ANNI' 150 '2004.01.01' '2015.01.01' }
$trov=@(Get-ChildItem -LiteralPath $raccolta -File).Count; if($trov -le 2){ Write-Host 'Nessun report trovato: il tester potrebbe non essere partito. Mandami lo screenshot di questa finestra.' -ForegroundColor Red }
$zip=Join-Path $od ('ICHIMOKUVEN_' + $stamp + '.zip'); Compress-Archive -Path (Join-Path $raccolta '*') -DestinationPath $zip -Force
Write-Host ''
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
Write-Host '###   >>>   QUESTO E LO ZIP DA MANDARE A CLAUDE   <<<   ###' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $zip -ForegroundColor Black -BackgroundColor Yellow
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $zip + '"') } catch { }
