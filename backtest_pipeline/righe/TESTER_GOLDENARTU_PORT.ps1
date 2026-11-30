# MARCATORE_TESTER_GOLDENARTU_PORT_v1
# Installa e COMPILA GoldenArtu.mq5 (+ preset) nel terminale PORTABLE (C:\MT5_BCM_Tester2, altrimenti C:\MT5_BCM_Opt; il principale puo restare aperto), poi lancia nel Strategy Tester XAUUSD 2024-07-10 -> 2026-11-01: A) tick reali, B) 1 minuto OHLC (calibrazione). Raccoglie report e journal in uno zip sul Desktop. Non apre ordini sul conto: gira SOLO nel tester. Si ferma se MT5 e aperto o se nel profilo ci sono EA attaccati ai grafici. Se la compilazione ha errori si ferma e ti mostra il log da allegare.
$ErrorActionPreference='Continue'; $INV=[Globalization.CultureInfo]::InvariantCulture
function Fermo($m){ Write-Host ''; Write-Host ('FERMO: ' + $m) -ForegroundColor Red; Write-Host 'NIENTE E STATO AVVIATO.' -ForegroundColor Red; return }
if($env:COMPUTERNAME -ne 'DESKTOP-H4D7CAJ'){ Fermo ('questa riga e per il PC di backtest DESKTOP-H4D7CAJ. Qui: ' + $env:COMPUTERNAME); return }
$cand=@('C:\MT5_BCM_Tester2','C:\MT5_BCM_Opt'); if($env:GA_INST){ $cand=@($env:GA_INST) + $cand }; $INST=$null; foreach($c in $cand){ if((-not $INST) -and (Test-Path -LiteralPath (Join-Path $c 'terminal64.exe'))){ $INST=$c } }
if(-not $INST){ Write-Host 'MT5 portable cercati e NON trovati: C:\MT5_BCM_Tester2, C:\MT5_BCM_Opt. Cartelle con terminal64.exe che vedo:' -ForegroundColor Yellow; foreach($r in @('C:\',[Environment]::GetFolderPath('Desktop'),(Join-Path $env:USERPROFILE 'Documents'),'D:\')){ if(Test-Path -LiteralPath $r){ foreach($d in @(Get-ChildItem -LiteralPath $r -Directory -ErrorAction SilentlyContinue)){ if(Test-Path -LiteralPath (Join-Path $d.FullName 'terminal64.exe')){ Write-Host ('   ' + $d.FullName) -ForegroundColor Yellow } } } }; Fermo 'nessun MT5 portable trovato: mandami lo screenshot di questa finestra.'; return }
Write-Host ('Uso il terminale portable: ' + $INST) -ForegroundColor Cyan; $EXE=Join-Path $INST 'terminal64.exe'
if(-not (Test-Path -LiteralPath $EXE)){ Fermo ('manca ' + $EXE); return }
$vivi=@(Get-Process -Name terminal64 -ErrorAction SilentlyContinue | Where-Object { (-not $_.Path) -or $_.Path.StartsWith($INST + '\',[StringComparison]::OrdinalIgnoreCase) })
if($vivi.Count -gt 0){ Fermo 'il terminale scelto (vedi riga sopra) e APERTO: chiudilo (File > Esci) e rilancia.'; return }
$PORT=Test-Path -LiteralPath (Join-Path $INST 'MQL5'); $PF=$(if($PORT){'/portable '}else{''}); $DATI=$null; $baseT=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
if($PORT){ $DATI=$INST } else { foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $c0=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace '[\r\n\0]','').Trim(); if($c0 -ieq $INST){ $DATI=$o.FullName } } } }
if(-not $DATI){ Fermo ('non trovo i dati di ' + $INST + ': ne cartella MQL5 dentro (portable) ne origin.txt in AppData (installazione normale). Mandami lo screenshot.'); return }
Write-Host ('Modo: ' + $(if($PORT){'portable'}else{'installazione normale'}) + '; cartella dati ' + $DATI) -ForegroundColor Cyan; $bs=Join-Path $DATI 'bases'; if(Test-Path -LiteralPath $bs){ Write-Host ('Server/storici presenti: ' + ((Get-ChildItem -LiteralPath $bs -Directory | ForEach-Object { $_.Name }) -join ', ')) -ForegroundColor Cyan } else { Write-Host 'ATTENZIONE: nessuna cartella bases: il terminale potrebbe non avere mai scaricato storici.' -ForegroundColor Yellow }
function LeggiCfg($d){ $r=@{}; $f=Join-Path $d 'config\common.ini'; if(Test-Path -LiteralPath $f){ $b=[IO.File]::ReadAllBytes($f); $tx=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }); foreach($kk in @('Login','Server')){ $m=[regex]::Match($tx,'(?im)^\s*' + $kk + '\s*=\s*(.+?)\s*$'); if($m.Success){ $r[$kk]=$m.Groups[1].Value.Trim() } } }; return $r }
$acc=LeggiCfg $DATI; $fonte='del terminale scelto'
if((-not $acc['Login']) -or (-not $acc['Server'])){ $MAIN='C:\Program Files\BCM Markets MT5 Terminal'; foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $c0=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace '[\r\n\0]','').Trim(); if($c0 -ieq $MAIN){ $acc=LeggiCfg $o.FullName; $fonte='copiato dal terminale principale' } } } }
if((-not $acc['Login']) -or (-not $acc['Server'])){ Fermo 'non trovo Login e Server in nessun config\common.ini: apri il terminale scelto, accedi al conto demo BCM con Salva password e rilancia.'; return }
Write-Host ('Conto per il tester: ' + $acc['Login'] + ' su ' + $acc['Server'] + ' (' + $fonte + ').') -ForegroundColor Cyan
$ss=Read-Host ('Password del conto demo ' + $acc['Login'] + ' (resta SOLO su questo PC: non viene scritta nello zip ne inviata; il file di configurazione temporaneo viene cancellato a fine corsa. Invio vuoto = provo con quella salvata nel terminale)') -AsSecureString; $pw=''; if($ss.Length -gt 0){ $pw=[Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($ss)) }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$MEE=Join-Path $INST 'metaeditor64.exe'; if(-not (Test-Path -LiteralPath $MEE)){ Fermo ('manca ' + $MEE); return }
$PIN='3444c618acee6e74c3d4245bf3d3c1e85f53d270'; $stamp=(Get-Date).ToString('yyyyMMdd_HHmmss',$INV)
$FILES=@( @{ src='mql5/Experts/GoldenArtu.mq5'; dst=(Join-Path $DATI 'MQL5\Experts\GoldenArtu.mq5'); h='2402DFA76D3E3B67A5D724FAAB57BE3F34234B611A31D052B1B21B003798FC13' }, @{ src='mql5/Presets/GoldenArtu_XAUUSD_ref.set'; dst=(Join-Path $DATI 'MQL5\Presets\GoldenArtu_XAUUSD_ref.set'); h='6B61733321FC3B1893671941C024C4017769708A5A6B3829D0664FF7FD4B3034' }, @{ src='mql5/Presets/GoldenArtu_XAUUSD_ref.set'; dst=(Join-Path $DATI 'MQL5\Profiles\Tester\GoldenArtu_XAUUSD_ref.set'); h='6B61733321FC3B1893671941C024C4017769708A5A6B3829D0664FF7FD4B3034' } )
$W0=Join-Path $env:TEMP 'goldenartu'; New-Item -ItemType Directory -Force -Path $W0 | Out-Null
foreach($x in $FILES){ $tmp=Join-Path $W0 ([IO.Path]::GetFileName($x.dst)); Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue; irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/' + $x.src + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp; $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $x.h){ Fermo ('SHA256 diverso per ' + $x.src + ': ' + $H); return } }
foreach($x in $FILES){ $tmp=Join-Path $W0 ([IO.Path]::GetFileName($x.dst)); New-Item -ItemType Directory -Force -Path (Split-Path $x.dst) | Out-Null; if(Test-Path -LiteralPath $x.dst){ Copy-Item -LiteralPath $x.dst -Destination ($x.dst + '.bak_' + $stamp) -Force }; Copy-Item -LiteralPath $tmp -Destination $x.dst -Force; Write-Host ('Copiato: ' + $x.dst) -ForegroundColor Green }
$SET='GoldenArtu_XAUUSD_ref.set'; $mq5=$FILES[0].dst; $ex5=[IO.Path]::ChangeExtension($mq5,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue
$desk=[Environment]::GetFolderPath('Desktop'); $od=Join-Path $desk 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$clog=Join-Path $od ('GOLDENARTU_compilazione_' + $stamp + '.log')
[void](Start-Process -FilePath $MEE -ArgumentList ($PF + '/compile:"' + $mq5 + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $clog + '"') -PassThru -Wait)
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
$raccolta=Join-Path $od ('GOLDENARTU_' + $stamp); New-Item -ItemType Directory -Force -Path $raccolta | Out-Null; Copy-Item -LiteralPath $clog -Destination $raccolta -Force -ErrorAction SilentlyContinue
$script:ok=$true
function Corsa($model,$tag,$minuti){
  $rep='GOLDENARTU_' + $tag + '_' + $stamp; $iniRun=Join-Path $W ('goldenartu_' + $tag + '_' + $stamp + '.ini')
  $L=@('[Common]',('Login=' + $acc['Login']),('Server=' + $acc['Server']),'[Tester]','Expert=GoldenArtu',('ExpertParameters=' + $SET),'Symbol=XAUUSD','Period=H1','Optimization=0',('Model=' + $model),'FromDate=2024.07.10','ToDate=2026.11.01','ForwardMode=0','Deposit=100000','Currency=EUR','Leverage=100','ExecutionMode=0','Visual=0',('Report=' + $rep),'ReplaceReport=1','ShutdownTerminal=1')
  if($pw){ $L=@($L[0..2]) + @('Password=' + $pw) + @($L[3..($L.Count-1)]) }
  Set-Content -LiteralPath $iniRun -Value ($L -join "`r`n") -Encoding Unicode
  Write-Host ('Avvio la corsa ' + $tag + ' (modello ' + $model + ')...') -ForegroundColor Cyan
  $t0=Get-Date; $p=Start-Process -FilePath $EXE -ArgumentList ($PF + '/config:"' + $iniRun + '"') -PassThru; $scad=(Get-Date).AddMinutes($minuti); $ult=Get-Date
  while(-not $p.HasExited -and (Get-Date) -lt $scad){ Start-Sleep -Seconds 10; if(((Get-Date) - $ult).TotalSeconds -ge 60){ Write-Host ('  ... ' + $tag + ' in corso da ' + [int]((Get-Date) - $t0).TotalMinutes + ' min'); $ult=Get-Date } }
  if(-not $p.HasExited){ Write-Host ('ATTENZIONE: la corsa ' + $tag + ' non e finita entro ' + $minuti + ' minuti. NON chiudo il terminale: guardalo a mano.') -ForegroundColor Yellow; $script:ok=$false }
  foreach($dir in @($DATI,$INST)){ foreach($f in @(Get-ChildItem -LiteralPath $dir -Filter ($rep + '*') -File -ErrorAction SilentlyContinue)){ Copy-Item -LiteralPath $f.FullName -Destination $raccolta -Force } }
  $logs=Join-Path $DATI 'Tester'; foreach($lg in @(Get-ChildItem -LiteralPath $logs -Recurse -Filter '*.log' -File -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -ge $t0 -and $_.Directory.Name -eq 'logs' })){ Copy-Item -LiteralPath $lg.FullName -Destination (Join-Path $raccolta ('journal_' + $tag + '_' + $lg.Directory.Parent.Name + '_' + $lg.Name)) -Force }
  ($L | Where-Object { $_ -notlike 'Password=*' }) | Set-Content -LiteralPath (Join-Path $raccolta (Split-Path $iniRun -Leaf)) -Encoding Unicode; Remove-Item -LiteralPath $iniRun -Force -ErrorAction SilentlyContinue
}
Corsa 4 'TICK' 420
if($script:ok){ Corsa 1 'M1' 60 }
$trov=@(Get-ChildItem -LiteralPath $raccolta -File).Count; if($trov -le 2){ Write-Host 'Nessun report trovato: il tester potrebbe non essere partito. Mandami lo screenshot di questa finestra.' -ForegroundColor Red }
$zip=Join-Path $od ('GOLDENARTU_' + $stamp + '.zip'); Compress-Archive -Path (Join-Path $raccolta '*') -DestinationPath $zip -Force
Write-Host ''
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
Write-Host '###   >>>   QUESTO E LO ZIP DA MANDARE A CLAUDE   <<<   ###' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $zip -ForegroundColor Black -BackgroundColor Yellow
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $zip + '"') } catch { }
