# MARCATORE_TESTER_MIDAS5_v2
# Installa e COMPILA l'EA MIDAS_5_Asia v5.10 di una collega (sorgente dallo zip MIDAS_PACCHETTO.zip sul Desktop, NON dal repo) e una sonda di sola lettura degli indicatori; lo prova nel tester del terminale PRINCIPALE BCM con conto USD (impostato dal tester). Corse: sonda indicatori, replica della sua finestra (tick e 1 minuto), storico 2018-2026.02 a 1 minuto.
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
$ATT=@{ 'MIDAS_5_Asia.mq5'='C8552D4BEC94E48263F9AC7E3867817EACD251E57C06E9DE303DF8472FE8C8B4'; 'MIDAS_5_Asia_2026.set'='4163B02A14B176491C23BB4CA91311FCDD4AE56806D5BDEFF77D76979BC17C9E'; 'PL_CICLO_HTF_V08_8.ex5'='937C9326A8B49182A5D6F676316E05860DC394DA2CB1BB3A253C11DE0746368E'; 'supertrend.ex5'='88546EFF181A5884CEB1CF9E3A695558BE2AD7E88E705A1E1C928C4EA4A0E13C'; 'ABTG_IndProbeMidas.mq5'='3FC5E0E1E3AD20B0D679063C07A00C405B3F98E734301C91B2A375470C2F3C2F' }
$zipEA=$null; foreach($cartella in @([Environment]::GetFolderPath('Desktop'),(Join-Path $env:USERPROFILE 'Downloads'),[Environment]::GetFolderPath('MyDocuments'))){ if((-not $zipEA) -and (Test-Path -LiteralPath $cartella)){ $cand=@(Get-ChildItem -LiteralPath $cartella -Recurse -Depth 3 -Filter 'MIDAS_PACCHETTO_V2*.zip' -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending); if($cand.Count -gt 0){ $zipEA=$cand[0].FullName } } }
if(-not $zipEA){ Fermo 'non trovo MIDAS_PACCHETTO_V2.zip sul Desktop (ne in Download o Documenti). Mettilo sul Desktop e rilancia.'; return }
$X0=Join-Path $env:TEMP ('midas5_' + $stamp); New-Item -ItemType Directory -Force -Path $X0 | Out-Null; Expand-Archive -LiteralPath $zipEA -DestinationPath $X0 -Force
foreach($nome in @($ATT.Keys)){ $pf=Join-Path $X0 $nome; if(-not (Test-Path -LiteralPath $pf)){ Fermo ('nello zip manca ' + $nome); return }; $hx=(Get-FileHash -LiteralPath $pf -Algorithm SHA256).Hash.ToUpperInvariant(); if($hx -ne $ATT[$nome]){ Fermo ('SHA256 diverso per ' + $nome + ': ' + $hx + ' (atteso ' + $ATT[$nome] + ')'); return } }
Write-Host ('Zip verificato: ' + $zipEA) -ForegroundColor Green
foreach($coppia in @(@('PL_CICLO_HTF_V08_8.ex5','MQL5\Indicators\Ciclo_HTF_V08_8.ex5'),@('PL_CICLO_HTF_V08_8.ex5','MQL5\Indicators\PL_CICLO_HTF_V08_8.ex5'),@('supertrend.ex5','MQL5\Indicators\ABTG\Senza Licenza\supertrend.ex5'))){ $dst=Join-Path $DATI $coppia[1]; New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; if(Test-Path -LiteralPath $dst){ $h0=(Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant(); if($h0 -ne $ATT[$coppia[0]]){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + $stamp) -Force; Write-Host ('Esisteva un file diverso, salvato come .bak: ' + $dst) -ForegroundColor Yellow } }; Copy-Item -LiteralPath (Join-Path $X0 $coppia[0]) -Destination $dst -Force; Write-Host ('Installato: ' + $dst) -ForegroundColor Green }
foreach($nm in @('MIDAS_5_Asia','ABTG_IndProbeMidas')){ $mq5n=Join-Path $DATI ('MQL5\Experts\' + $nm + '.mq5'); New-Item -ItemType Directory -Force -Path (Split-Path $mq5n) | Out-Null; if(Test-Path -LiteralPath $mq5n){ Copy-Item -LiteralPath $mq5n -Destination ($mq5n + '.bak_' + $stamp) -Force }; Copy-Item -LiteralPath (Join-Path $X0 ($nm + '.mq5')) -Destination $mq5n -Force }
foreach($nome in @($ATT.Keys)){ if($nome -like '*.set'){ foreach($sub in @('MQL5\Presets','MQL5\Profiles\Tester')){ $dd=Join-Path $DATI $sub; New-Item -ItemType Directory -Force -Path $dd | Out-Null; Copy-Item -LiteralPath (Join-Path $X0 $nome) -Destination (Join-Path $dd $nome) -Force } } }
$desk=[Environment]::GetFolderPath('Desktop'); $od=Join-Path $desk 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
foreach($nm in @('MIDAS_5_Asia','ABTG_IndProbeMidas')){
$mq5=Join-Path $DATI ('MQL5\Experts\' + $nm + '.mq5'); $ex5=[IO.Path]::ChangeExtension($mq5,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue
$clog=Join-Path $od ('MIDAS5_compilazione_' + $nm + '_' + $stamp + '.log')
[void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $mq5 + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $clog + '"') -PassThru -Wait)
$esito='NESSUN LOG'; if(Test-Path -LiteralPath $clog){ $b=[IO.File]::ReadAllBytes($clog); $tx=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }); $m=[regex]::Match($tx,'Result:\s*(\d+) errors?,\s*(\d+) warnings?'); if($m.Success){ $esito=('errori ' + $m.Groups[1].Value + ', avvisi ' + $m.Groups[2].Value) }; ($tx -split "`r?`n" | Where-Object { $_ -match 'error' } | Select-Object -First 25) | ForEach-Object { Write-Host $_ -ForegroundColor Red } }
if(-not ((Test-Path -LiteralPath $ex5) -and $esito -match 'errori 0')){ Write-Host ('COMPILAZIONE NON RIUSCITA (' + $esito + '): NIENTE TEST. Allega il log qui sotto.') -ForegroundColor Red; Write-Host $clog -ForegroundColor Black -BackgroundColor Yellow; try { if(Test-Path -LiteralPath $clog){ Start-Process explorer.exe -ArgumentList ('/select,"' + $clog + '"') } } catch { }; return }
Write-Host (('COMPILATO ' + $nm + ': ') + $esito) -ForegroundColor Green
}
# nessun EA attaccato ai grafici del profilo attivo
$profilo='Default'; $ini0=Join-Path $DATI 'config\common.ini'
if(Test-Path -LiteralPath $ini0){ $tx0=Get-Content -LiteralPath $ini0 -Raw -Encoding Unicode; if(-not $tx0 -or $tx0.Length -lt 5){ $tx0=Get-Content -LiteralPath $ini0 -Raw }; $m=[regex]::Match($tx0,'(?im)^\s*ProfileLast\s*=\s*(.+?)\s*$'); if($m.Success){ $profilo=$m.Groups[1].Value.Trim() } }
$dirChr=Join-Path $DATI ('MQL5\Profiles\Charts\' + $profilo); $sedie=@()
if(Test-Path -LiteralPath $dirChr){ foreach($c in @(Get-ChildItem -LiteralPath $dirChr -Filter *.chr -File -ErrorAction SilentlyContinue)){ $t=''; try { $b=[IO.File]::ReadAllBytes($c.FullName); $t=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }) } catch { Fermo ('non riesco a leggere ' + $c.FullName); return }; if($t -match '(?im)^\s*<expert>'){ $sedie += $c.Name } } }
if($sedie.Count -gt 0){ Fermo ('nel profilo "' + $profilo + '" ci sono EA attaccati ai grafici (' + ($sedie -join ', ') + '): lanciare il terminale li farebbe ripartire sul demo. Stacca le sedie o cambia profilo.'); return }
Write-Host ('Profilo "' + $profilo + '": nessun EA attaccato. Avvio il tester...') -ForegroundColor Green
$W=Join-Path $env:USERPROFILE 'abtg_sonde'; New-Item -ItemType Directory -Force -Path $W | Out-Null
$raccolta=Join-Path $od ('MIDAS5_' + $stamp); New-Item -ItemType Directory -Force -Path $raccolta | Out-Null; Copy-Item -LiteralPath $clog -Destination $raccolta -Force -ErrorAction SilentlyContinue
$script:ok=$true
function Corsa($expert,$per,$model,$tag,$minuti,$da,$a,$preset){
  $rep='MIDAS5_' + $tag + '_' + $stamp; $iniRun=Join-Path $W ('midas5_' + $tag + '_' + $stamp + '.ini')
  $L=@('[Tester]',('Expert=' + $expert)); if($preset){ $L+=('ExpertParameters=' + $preset) }; $L+=@('Symbol=XAUUSD',('Period=' + $per),'Optimization=0',('Model=' + $model),('FromDate=' + $da),('ToDate=' + $a),'ForwardMode=0','Deposit=10000','Currency=USD','Leverage=100','ExecutionMode=0','Visual=0',('Report=' + $rep),'ReplaceReport=1','ShutdownTerminal=1')
  Set-Content -LiteralPath $iniRun -Value ($L -join "`r`n") -Encoding Unicode
  Write-Host ('Avvio la corsa ' + $tag + ' (modello ' + $model + ')...') -ForegroundColor Cyan
  $t0=Get-Date; $p=Start-Process -FilePath $EXE -ArgumentList ('/config:"' + $iniRun + '"') -PassThru; $scad=(Get-Date).AddMinutes($minuti); $ult=Get-Date
  while(-not $p.HasExited -and (Get-Date) -lt $scad){ Start-Sleep -Seconds 10; if(((Get-Date) - $ult).TotalSeconds -ge 60){ Write-Host ('  ... ' + $tag + ' in corso da ' + [int]((Get-Date) - $t0).TotalMinutes + ' min'); $ult=Get-Date } }
  if(-not $p.HasExited){ Write-Host ('ATTENZIONE: la corsa ' + $tag + ' non e finita entro ' + $minuti + ' minuti. NON chiudo il terminale: guardalo a mano.') -ForegroundColor Yellow; $script:ok=$false }
  foreach($dir in @($DATI,$INST)){ foreach($f in @(Get-ChildItem -LiteralPath $dir -Filter ($rep + '*') -File -ErrorAction SilentlyContinue)){ Copy-Item -LiteralPath $f.FullName -Destination $raccolta -Force } }
  $logs=Join-Path $DATI 'Tester'; foreach($lg in @(Get-ChildItem -LiteralPath $logs -Recurse -Filter '*.log' -File -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -ge $t0 -and $_.Directory.Name -eq 'logs' })){ $dj=Join-Path $raccolta ('journal_' + $tag + '_' + $lg.Directory.Parent.Name + '_' + $lg.Name); try { $fs=[IO.File]::Open($lg.FullName,'Open','Read','ReadWrite'); $n=[int64]6MB; if($fs.Length -lt $n){ $n=$fs.Length }; $off=$fs.Length - $n; if(($off % 2) -ne 0){ $off++; $n-- }; [void]$fs.Seek($off,'Begin'); $bf=New-Object byte[] ([int]$n); $got=$fs.Read($bf,0,[int]$n); $fs.Close(); $fo=[IO.File]::Create($dj); if($off -gt 0){ $fo.WriteByte(255); $fo.WriteByte(254) }; $fo.Write($bf,0,$got); $fo.Close() } catch { Write-Host ('journal non copiato: ' + $_) -ForegroundColor Yellow } }
  $cf=Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files\ABTG_IND_PROBE_MIDAS.csv'; if(($tag -like 'PROBE*') -and (Test-Path -LiteralPath $cf)){ Copy-Item -LiteralPath $cf -Destination (Join-Path $raccolta ('probe_' + $tag + '.csv')) -Force }
  Copy-Item -LiteralPath $iniRun -Destination $raccolta -Force
}
if($script:ok){ Corsa 'ABTG_IndProbeMidas' 'M3' 1 'PROBE_M3' 30 '2026.06.01' '2026.06.30' $null }
$pc=Join-Path $raccolta 'probe_PROBE_M3.csv'; $nr=0; if(Test-Path -LiteralPath $pc){ $nr=@(Get-Content -LiteralPath $pc).Count }; if($nr -lt 100){ Write-Host ('SONDA SENZA DATI (righe ' + $nr + '): gli indicatori non si caricano. Salto le altre corse e preparo lo zip con il giornale.') -ForegroundColor Red; $script:ok=$false } else { Write-Host ('Sonda ok: ' + $nr + ' righe.') -ForegroundColor Green }
if($script:ok){ Corsa 'MIDAS_5_Asia' 'M3' 4 'REPLICA_TICK' 360 '2026.02.11' '2026.12.17' 'MIDAS_5_Asia_2026.set' }
if($script:ok){ Corsa 'MIDAS_5_Asia' 'M3' 1 'REPLICA_M1' 90 '2026.02.11' '2026.12.17' 'MIDAS_5_Asia_2026.set' }
if($script:ok){ Corsa 'MIDAS_5_Asia' 'M3' 1 'IS_2018_22' 240 '2018.01.01' '2023.01.01' 'MIDAS_5_Asia_2026.set' }
if($script:ok){ Corsa 'MIDAS_5_Asia' 'M3' 1 'OOS_2023_24' 120 '2023.01.01' '2025.01.01' 'MIDAS_5_Asia_2026.set' }
if($script:ok){ Corsa 'MIDAS_5_Asia' 'M3' 1 'HO_2025_26' 120 '2025.01.01' '2026.02.11' 'MIDAS_5_Asia_2026.set' }
$trov=@(Get-ChildItem -LiteralPath $raccolta -File).Count; if($trov -le 2){ Write-Host 'Nessun report trovato: il tester potrebbe non essere partito. Mandami lo screenshot di questa finestra.' -ForegroundColor Red }
$zip=Join-Path $od ('MIDAS5_' + $stamp + '.zip'); Compress-Archive -Path (Join-Path $raccolta '*') -DestinationPath $zip -Force
Write-Host ''
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
Write-Host '###   >>>   QUESTO E LO ZIP DA MANDARE A CLAUDE   <<<   ###' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $zip -ForegroundColor Black -BackgroundColor Yellow
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $zip + '"') } catch { }
