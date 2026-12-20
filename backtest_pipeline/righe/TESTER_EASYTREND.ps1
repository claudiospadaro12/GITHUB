# MARCATORE_TESTER_EASYTREND_v1
# Installa e COMPILA ABTG_EasyTrend v1.01 (EA nostro Easy Trend, EURUSD H1; sorgente dallo zip ABTG_EasyTrend_v101.zip sul Desktop, NON dal repo) come ABTG_EasyTrend_v101.mq5 nel terminale PRINCIPALE BCM (non tocca un eventuale ABTG_EasyTrend.mq5 gia presente), poi lancia nel Strategy Tester EURUSD H1, deposito 80000 EUR, 6 preset x (1 minuto IS 2005-2014, OOS 2015-2022, HO 2023-2026.11) + preset S0 a TICK 2025-01..2026-11 e 1 minuto stessa finestra = 20 corse. Zip sul Desktop. Non apre ordini sul conto.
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
$ATT=@{ 'ABTG_EasyTrend_v101.mq5'='433F8692B6067B1414A5D6A3B0CFF247B635322B68D5962D02785ADED2FD7026'; 'ET101_S0.set'='8B28E2D922F92CB0B2F8235E7A584DC920303B2A61CEF66238878027D9034189'; 'ET101_S1.set'='23956A5352A840E96C16880236EDD443AC97B9896CC4B7AFCC3302C7E69DEEE4'; 'ET101_S2.set'='5E3326CC2AE5E51F049D6A504536AB954A0E2AFE20B77F996A21796B9A8EE136'; 'ET101_S3.set'='3B667C257BD0D713AC479583548216A1FD63DB6108509B7D3CDDB3516489A620'; 'ET101_S4.set'='733D69EF9CE19E91CEE70355CD68EBA671D5A02F4ABBF9AEB6DAA42D242D0408'; 'ET101_S5.set'='E0C395DC16CE58C55861B80AC4365CDB68F68D84CBF780225549FA198C580179' }
$zipEA=$null; foreach($cartella in @([Environment]::GetFolderPath('Desktop'),(Join-Path $env:USERPROFILE 'Downloads'),[Environment]::GetFolderPath('MyDocuments'))){ if((-not $zipEA) -and (Test-Path -LiteralPath $cartella)){ $cand=@(Get-ChildItem -LiteralPath $cartella -Recurse -Depth 3 -Filter 'ABTG_EasyTrend_v101*.zip' -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending); if($cand.Count -gt 0){ $zipEA=$cand[0].FullName } } }
if(-not $zipEA){ Fermo 'non trovo ABTG_EasyTrend_v101.zip sul Desktop (ne in Download o Documenti). Mettilo sul Desktop e rilancia.'; return }
$X0=Join-Path $env:TEMP ('et101_' + $stamp); New-Item -ItemType Directory -Force -Path $X0 | Out-Null; Expand-Archive -LiteralPath $zipEA -DestinationPath $X0 -Force
foreach($nome in @($ATT.Keys)){ $pf=Join-Path $X0 $nome; if(-not (Test-Path -LiteralPath $pf)){ Fermo ('nello zip manca ' + $nome); return }; $hx=(Get-FileHash -LiteralPath $pf -Algorithm SHA256).Hash.ToUpperInvariant(); if($hx -ne $ATT[$nome]){ Fermo ('SHA256 diverso per ' + $nome + ': ' + $hx + ' (atteso ' + $ATT[$nome] + ')'); return } }
Write-Host ('Zip verificato: ' + $zipEA) -ForegroundColor Green
$GMQH=Join-Path $DATI 'MQL5\Include\ABTG_PausaGuardian.mqh'
if(-not (Test-Path -LiteralPath $GMQH)){ New-Item -ItemType Directory -Force -Path (Split-Path $GMQH) | Out-Null; $gtmp=Join-Path $env:TEMP ('ABTG_PausaGuardian_' + $stamp + '.mqh'); irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Include/ABTG_PausaGuardian.mqh?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $gtmp; $gh=(Get-FileHash -LiteralPath $gtmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($gh -ne '3EC971152E85E0082488CC4243FF45AE09948C191D52AB96050B48F94641A737'){ Fermo ('SHA256 diverso per ABTG_PausaGuardian.mqh: ' + $gh); return }; Copy-Item -LiteralPath $gtmp -Destination $GMQH -Force } else { Write-Host ('Gia presente (non toccato): ' + $GMQH) -ForegroundColor Green }
$mq5=Join-Path $DATI 'MQL5\Experts\ABTG_EasyTrend_v101.mq5'; New-Item -ItemType Directory -Force -Path (Split-Path $mq5) | Out-Null; if(Test-Path -LiteralPath $mq5){ Copy-Item -LiteralPath $mq5 -Destination ($mq5 + '.bak_' + $stamp) -Force }; Copy-Item -LiteralPath (Join-Path $X0 'ABTG_EasyTrend_v101.mq5') -Destination $mq5 -Force
foreach($nome in @($ATT.Keys)){ if($nome -like '*.set'){ foreach($sub in @('MQL5\Presets','MQL5\Profiles\Tester')){ $dd=Join-Path $DATI $sub; New-Item -ItemType Directory -Force -Path $dd | Out-Null; Copy-Item -LiteralPath (Join-Path $X0 $nome) -Destination (Join-Path $dd $nome) -Force } } }
$ex5=[IO.Path]::ChangeExtension($mq5,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue
$desk=[Environment]::GetFolderPath('Desktop'); $od=Join-Path $desk 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$clog=Join-Path $od ('EASYTREND_compilazione_' + $stamp + '.log')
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
$raccolta=Join-Path $od ('EASYTREND_' + $stamp); New-Item -ItemType Directory -Force -Path $raccolta | Out-Null; Copy-Item -LiteralPath $clog -Destination $raccolta -Force -ErrorAction SilentlyContinue
$script:ok=$true
function Corsa($model,$tag,$minuti,$da,$a,$preset){
  $rep='EASYTREND_' + $tag + '_' + $stamp; $iniRun=Join-Path $W ('easytrend_' + $tag + '_' + $stamp + '.ini')
  $L=@('[Tester]','Expert=ABTG_EasyTrend_v101',('ExpertParameters=' + $preset + '.set'),'Symbol=EURUSD','Period=H1','Optimization=0',('Model=' + $model),('FromDate=' + $da),('ToDate=' + $a),'ForwardMode=0','Deposit=80000','Currency=EUR','Leverage=100','ExecutionMode=0','Visual=0',('Report=' + $rep),'ReplaceReport=1','ShutdownTerminal=1')
  Set-Content -LiteralPath $iniRun -Value ($L -join "`r`n") -Encoding Unicode
  Write-Host ('Avvio la corsa ' + $tag + ' (modello ' + $model + ')...') -ForegroundColor Cyan
  $t0=Get-Date; $p=Start-Process -FilePath $EXE -ArgumentList ('/config:"' + $iniRun + '"') -PassThru; $scad=(Get-Date).AddMinutes($minuti); $ult=Get-Date
  while(-not $p.HasExited -and (Get-Date) -lt $scad){ Start-Sleep -Seconds 10; if(((Get-Date) - $ult).TotalSeconds -ge 60){ Write-Host ('  ... ' + $tag + ' in corso da ' + [int]((Get-Date) - $t0).TotalMinutes + ' min'); $ult=Get-Date } }
  if(-not $p.HasExited){ Write-Host ('ATTENZIONE: la corsa ' + $tag + ' non e finita entro ' + $minuti + ' minuti. NON chiudo il terminale: guardalo a mano.') -ForegroundColor Yellow; $script:ok=$false }
  foreach($dir in @($DATI,$INST)){ foreach($f in @(Get-ChildItem -LiteralPath $dir -Filter ($rep + '*') -File -ErrorAction SilentlyContinue)){ Copy-Item -LiteralPath $f.FullName -Destination $raccolta -Force } }
  $logs=Join-Path $DATI 'Tester'; foreach($lg in @(Get-ChildItem -LiteralPath $logs -Recurse -Filter '*.log' -File -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -ge $t0 -and $_.Directory.Name -eq 'logs' })){ Copy-Item -LiteralPath $lg.FullName -Destination (Join-Path $raccolta ('journal_' + $tag + '_' + $lg.Directory.Parent.Name + '_' + $lg.Name)) -Force }
  Copy-Item -LiteralPath $iniRun -Destination $raccolta -Force
}
$PER=@( @('IS','2005.01.03','2015.01.01',90), @('OOS','2015.01.01','2023.01.01',90), @('HO','2023.01.01','2026.11.13',60) )
foreach($pre in @('ET101_S0','ET101_S1','ET101_S2','ET101_S3','ET101_S4','ET101_S5')){ foreach($pp in $PER){ if($script:ok){ Corsa 1 ($pre + '_' + $pp[0]) $pp[3] $pp[1] $pp[2] $pre } } }
if($script:ok){ Corsa 4 'ET101_S0_TICK' 300 '2025.01.01' '2026.11.13' 'ET101_S0' }
if($script:ok){ Corsa 1 'ET101_S0_M1_STESSA' 60 '2025.01.01' '2026.11.13' 'ET101_S0' }
$trov=@(Get-ChildItem -LiteralPath $raccolta -File).Count; if($trov -le 2){ Write-Host 'Nessun report trovato: il tester potrebbe non essere partito. Mandami lo screenshot di questa finestra.' -ForegroundColor Red }
$zip=Join-Path $od ('EASYTREND_' + $stamp + '.zip'); Compress-Archive -Path (Join-Path $raccolta '*') -DestinationPath $zip -Force
Write-Host ''
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
Write-Host '###   >>>   QUESTO E LO ZIP DA MANDARE A CLAUDE   <<<   ###' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $zip -ForegroundColor Black -BackgroundColor Yellow
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $zip + '"') } catch { }
