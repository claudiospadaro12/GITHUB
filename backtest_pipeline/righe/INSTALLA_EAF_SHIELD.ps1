# MARCATORE_INSTALLA_EAF_SHIELD_v1
param([switch]$Collauda)
# Scarica dal repository (SHA256 verificato) PropFirmShield.mqh (in MQL5\Include\EAF) ed EAF_ShieldSmoke.mq5 (in MQL5\Experts\EAF) nel terminale PRINCIPALE BCM e COMPILA l EA di collaudo con MetaEditor. Non apre grafici, non attacca EA, non tocca conti, VPS o ordini. Copie .bak dei file preesistenti.
$ErrorActionPreference='Continue'
if($env:COMPUTERNAME -ne 'DESKTOP-H4D7CAJ'){ Write-Host ('Questa riga e pensata per il PC di backtest DESKTOP-H4D7CAJ. Qui: ' + $env:COMPUTERNAME) -ForegroundColor Yellow }
$INST='C:\Program Files\BCM Markets MT5 Terminal'; $MEE=Join-Path $INST 'metaeditor64.exe'
if(-not (Test-Path -LiteralPath $MEE)){ Write-Host ('MI FERMO: non trovo ' + $MEE) -ForegroundColor Red; return }
$pr=@(Get-Process -Name terminal64,metaeditor64,metatester64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -and $_.Path.StartsWith($INST + '\',[StringComparison]::OrdinalIgnoreCase) })
if($pr.Count -gt 0){ Write-Host 'MI FERMO: il terminale principale BCM o MetaEditor sono aperti (o il tester sta girando). Chiudi SOLO quelli del principale e rilancia. L ottimizzazione in C:\MT5_BCM_Opt puo restare aperta.' -ForegroundColor Red; return }
$DATI=$null; $baseT=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $c0=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace '[\r\n\0]','').Trim(); if($c0.TrimEnd('\') -eq $INST){ $DATI=$o.FullName; break } } }
if(-not $DATI){ Write-Host 'MI FERMO: non trovo la cartella dati del terminale BCM principale.' -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='b12a0de6d4de38db3abfbaefea2aabddfb5c017a'
$LISTA=@( @('ea_factory/mql5/Include/EAF/PropFirmShield.mqh','MQL5\Include\EAF','PropFirmShield.mqh','7298A27B2F7D4227DF5A738F139382A21A9AC0057CA9EB3F9F9D3D35DC00D61C'), @('ea_factory/mql5/Experts/EAF_ShieldSmoke.mq5','MQL5\Experts\EAF','EAF_ShieldSmoke.mq5','D4BBFB1D855C3DBEE92BC358DD6F9EDA38C024BB4BE7F5449EBBB4FDDD0AF634') )
$W=Join-Path $env:TEMP 'eaf_shield'; New-Item -ItemType Directory -Force -Path $W | Out-Null
foreach($f in $LISTA){ $tmp=Join-Path $W $f[2]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $f[3]){ Write-Host ('MI FERMO: SHA256 diverso per ' + $f[2] + ': ' + $H) -ForegroundColor Red; return }
  $dd=Join-Path $DATI $f[1]; New-Item -ItemType Directory -Force -Path $dd | Out-Null; $dst=Join-Path $dd $f[2]
  if(Test-Path -LiteralPath $dst){ $bak=$dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss'); Copy-Item -LiteralPath $dst -Destination $bak -Force; Write-Host ('Copia di sicurezza: ' + $bak) -ForegroundColor Yellow }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; Write-Host ('Installato: ' + $dst) -ForegroundColor Green }
$smoke=Join-Path $DATI 'MQL5\Experts\EAF\EAF_ShieldSmoke.mq5'; $ex5=[IO.Path]::ChangeExtension($smoke,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$log=Join-Path $od ('EAF_Shield_compilazione_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.log')
[void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $smoke + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $log + '"') -PassThru -Wait)
$esito='NESSUN LOG'; if(Test-Path -LiteralPath $log){ $b=[IO.File]::ReadAllBytes($log); $tx=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }); $m=[regex]::Match($tx,'Result:\s*(\d+) errors?,\s*(\d+) warnings?'); if($m.Success){ $esito=('errori ' + $m.Groups[1].Value + ', avvisi ' + $m.Groups[2].Value) } }
if((Test-Path -LiteralPath $ex5) -and $esito -match 'errori 0'){ Write-Host ('COMPILATO: ' + $esito + '. File pronto: ' + $ex5) -ForegroundColor Green } else { Write-Host ('COMPILAZIONE NON RIUSCITA (' + $esito + '): allegami il log qui sotto.') -ForegroundColor Red }
$ok=((Test-Path -LiteralPath $ex5) -and $esito -match 'errori 0')
$daAllegare=$log
if($Collauda -and $ok){
  Write-Host ''; Write-Host '=== COLLAUDO DELLO SHIELD NEL TESTER (3 passate XAUUSD H1 2024, modello 1 minuto, deposito 80000) ===' -ForegroundColor Cyan
  $TERM=Join-Path $INST 'terminal64.exe'; $stamp=(Get-Date).ToString('yyyyMMdd_HHmm'); $out=Join-Path $od ('EAF_COLLAUDO_SHIELD_' + $stamp); New-Item -ItemType Directory -Force -Path $out | Out-Null
  $PASSES=@( @('A_normale','InpShRiskPct=1.0|InpShDailyDDPct=4.0|InpShTotalDDPct=8.0|InpShFridayCloseHr=20'), @('B_giornaliero','InpShRiskPct=2.0|InpShDailyDDPct=3.0|InpShTotalDDPct=50.0|InpShFridayCloseHr=20'), @('C_totale','InpShRiskPct=2.0|InpShDailyDDPct=50.0|InpShTotalDDPct=5.0|InpShFridayCloseHr=20') )
  foreach($ps in $PASSES){
    $nome='EAF_' + $ps[0] + '_' + $stamp
    $ini=@('[Experts]','AllowLiveTrading=false','AllowDllImport=false','','[Tester]','Expert=EAF\EAF_ShieldSmoke.ex5','Symbol=XAUUSD','Period=H1','Model=1','Optimization=0','FromDate=2024.01.01','ToDate=2024.12.31','ForwardMode=0','Deposit=80000','Currency=EUR','Leverage=100','ExecutionMode=0','Visual=0','ReplaceReport=1','ShutdownTerminal=1',('Report=' + $nome),'','[TesterInputs]')
    foreach($kv in ($ps[1] -split '\|')){ $ini += $kv }
    $iniF=Join-Path $out ($nome + '.ini'); Set-Content -LiteralPath $iniF -Value (($ini -join "`r`n") + "`r`n") -Encoding ASCII -NoNewline
    $t0=Get-Date; Write-Host ('passata ' + $ps[0] + ': avvio ' + $t0.ToString('HH:mm:ss') + ' (circa 2-6 minuti)') -ForegroundColor Green
    $p=Start-Process -FilePath $TERM -ArgumentList ('/config:"' + $iniF + '"') -PassThru
    $scade=$t0.AddMinutes(40); while(-not $p.HasExited -and (Get-Date) -lt $scade){ Start-Sleep -Seconds 5 }
    if(-not $p.HasExited){ Write-Host 'TIMEOUT: chiudo il terminale con CloseMainWindow' -ForegroundColor Red; [void]$p.CloseMainWindow(); Start-Sleep -Seconds 20 }
    $rep=@(Get-ChildItem -LiteralPath $DATI -Filter ($nome + '*.htm*') -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1)
    if($rep.Count -gt 0){ Copy-Item -LiteralPath $rep[0].FullName -Destination $out -Force; Write-Host ('   report: ' + $rep[0].Name) -ForegroundColor Green } else { Write-Host '   REPORT NON TROVATO' -ForegroundColor Red }
    $righe=New-Object System.Collections.Generic.List[string]
    foreach($lg in @(Get-ChildItem -LiteralPath (Join-Path $DATI 'Tester') -Recurse -Filter '*.log' -File -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -ge $t0 })){ foreach($ln in @(Get-Content -LiteralPath $lg.FullName -Encoding Unicode -ErrorAction SilentlyContinue)){ if($ln -match '\[EAF'){ $righe.Add($ln) } } }
    $righe | Set-Content -LiteralPath (Join-Path $out ($nome + '_shield_log.txt')) -Encoding UTF8
    $nd=@($righe | Where-Object { $_ -match 'MAX DAILY' }).Count; $nt=@($righe | Where-Object { $_ -match 'MAX TOTAL' }).Count; $ns=@($righe | Where-Object { $_ -match 'ingresso saltato' }).Count
    Write-Host ('   righe Shield nel giornale: ' + $righe.Count + '   MAX DAILY DD: ' + $nd + '   MAX TOTAL DD: ' + $nt + '   ingressi saltati: ' + $ns) -ForegroundColor Cyan
  }
  $zip=$out + '.zip'; Compress-Archive -Path (Join-Path $out '*') -DestinationPath $zip -Force; $daAllegare=$zip
}
Write-Host ''
if($ok){ Write-Host 'COMPILAZIONE OK.' -ForegroundColor Green }
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $daAllegare -ForegroundColor Black -BackgroundColor Yellow
try { if(Test-Path -LiteralPath $daAllegare){ Start-Process explorer.exe -ArgumentList ('/select,"' + $daAllegare + '"') } } catch { }
