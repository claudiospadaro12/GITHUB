import hashlib,sys
PIN1,SHA_EA,SHA_SET=sys.argv[1:4]


src=open('/home/user/GITHUB/backtest_pipeline/righe/TESTER_CPI_T2.ps1',encoding='utf-8').read().split('\n')
head=src[2:12]          # righe 3-12: controlli iniziali, EXE, MT5 chiuso, cartella dati
prof=src[14:21]         # righe 15-21: controllo EA attaccati ai grafici
out=[]
out.append('# MARCATORE_TESTER_GOLDENARTU_v1')
out.append("# Installa e COMPILA GoldenArtu.mq5 (+ preset) nel terminale PRINCIPALE BCM, poi lancia nel Strategy Tester XAUUSD 2024-07-10 -> 2026-11-01: A) tick reali, B) 1 minuto OHLC (calibrazione). Raccoglie report e journal in uno zip sul Desktop. Non apre ordini sul conto: gira SOLO nel tester. Si ferma se MT5 e aperto o se nel profilo ci sono EA attaccati ai grafici. Se la compilazione ha errori si ferma e ti mostra il log da allegare.")
out+=head
out.append("[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12")
out.append("$MEE=Join-Path $INST 'metaeditor64.exe'; if(-not (Test-Path -LiteralPath $MEE)){ Fermo ('manca ' + $MEE); return }")
out.append("$PIN='%s'; $stamp=(Get-Date).ToString('yyyyMMdd_HHmmss',$INV)"%PIN1)
out.append("$FILES=@( @{ src='mql5/Experts/GoldenArtu.mq5'; dst=(Join-Path $DATI 'MQL5\\Experts\\GoldenArtu.mq5'); h='%s' }, @{ src='mql5/Presets/GoldenArtu_XAUUSD_ref.set'; dst=(Join-Path $DATI 'MQL5\\Presets\\GoldenArtu_XAUUSD_ref.set'); h='%s' }, @{ src='mql5/Presets/GoldenArtu_XAUUSD_ref.set'; dst=(Join-Path $DATI 'MQL5\\Profiles\\Tester\\GoldenArtu_XAUUSD_ref.set'); h='%s' } )"%(SHA_EA,SHA_SET,SHA_SET))
out.append("$W0=Join-Path $env:TEMP 'goldenartu'; New-Item -ItemType Directory -Force -Path $W0 | Out-Null")
out.append("foreach($x in $FILES){ $tmp=Join-Path $W0 ([IO.Path]::GetFileName($x.dst)); Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue; irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/' + $x.src + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp; $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $x.h){ Fermo ('SHA256 diverso per ' + $x.src + ': ' + $H); return } }")
out.append("foreach($x in $FILES){ $tmp=Join-Path $W0 ([IO.Path]::GetFileName($x.dst)); New-Item -ItemType Directory -Force -Path (Split-Path $x.dst) | Out-Null; if(Test-Path -LiteralPath $x.dst){ Copy-Item -LiteralPath $x.dst -Destination ($x.dst + '.bak_' + $stamp) -Force }; Copy-Item -LiteralPath $tmp -Destination $x.dst -Force; Write-Host ('Copiato: ' + $x.dst) -ForegroundColor Green }")
out.append("$SET='GoldenArtu_XAUUSD_ref.set'; $mq5=$FILES[0].dst; $ex5=[IO.Path]::ChangeExtension($mq5,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue")
out.append("$desk=[Environment]::GetFolderPath('Desktop'); $od=Join-Path $desk 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null")
out.append("$clog=Join-Path $od ('GOLDENARTU_compilazione_' + $stamp + '.log')")
out.append("[void](Start-Process -FilePath $MEE -ArgumentList ('/compile:\"' + $mq5 + '\" /include:\"' + (Join-Path $DATI 'MQL5') + '\" /log:\"' + $clog + '\"') -PassThru -Wait)")
out.append("$esito='NESSUN LOG'; if(Test-Path -LiteralPath $clog){ $b=[IO.File]::ReadAllBytes($clog); $tx=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }); $m=[regex]::Match($tx,'Result:\\s*(\\d+) errors?,\\s*(\\d+) warnings?'); if($m.Success){ $esito=('errori ' + $m.Groups[1].Value + ', avvisi ' + $m.Groups[2].Value) }; ($tx -split \"`r?`n\" | Where-Object { $_ -match 'error' } | Select-Object -First 25) | ForEach-Object { Write-Host $_ -ForegroundColor Red } }")
out.append("if(-not ((Test-Path -LiteralPath $ex5) -and $esito -match 'errori 0')){ Write-Host ('COMPILAZIONE NON RIUSCITA (' + $esito + '): NIENTE TEST. Allega il log qui sotto.') -ForegroundColor Red; Write-Host $clog -ForegroundColor Black -BackgroundColor Yellow; try { if(Test-Path -LiteralPath $clog){ Start-Process explorer.exe -ArgumentList ('/select,\"' + $clog + '\"') } } catch { }; return }")
out.append("Write-Host ('COMPILATO: ' + $esito) -ForegroundColor Green")
out+=prof
out.append("$W=Join-Path $env:USERPROFILE 'abtg_sonde'; New-Item -ItemType Directory -Force -Path $W | Out-Null")
out.append("$raccolta=Join-Path $od ('GOLDENARTU_' + $stamp); New-Item -ItemType Directory -Force -Path $raccolta | Out-Null; Copy-Item -LiteralPath $clog -Destination $raccolta -Force -ErrorAction SilentlyContinue")
out.append("$script:ok=$true")
out.append("function Corsa($model,$tag,$minuti){")
out.append("  $rep='GOLDENARTU_' + $tag + '_' + $stamp; $iniRun=Join-Path $W ('goldenartu_' + $tag + '_' + $stamp + '.ini')")
out.append("  $L=@('[Tester]','Expert=GoldenArtu',('ExpertParameters=' + $SET),'Symbol=XAUUSD','Period=H1','Optimization=0',('Model=' + $model),'FromDate=2024.07.10','ToDate=2026.11.01','ForwardMode=0','Deposit=100000','Currency=EUR','Leverage=100','ExecutionMode=0','Visual=0',('Report=' + $rep),'ReplaceReport=1','ShutdownTerminal=1')")
out.append("  Set-Content -LiteralPath $iniRun -Value ($L -join \"`r`n\") -Encoding Unicode")
out.append("  Write-Host ('Avvio la corsa ' + $tag + ' (modello ' + $model + ')...') -ForegroundColor Cyan")
out.append("  $t0=Get-Date; $p=Start-Process -FilePath $EXE -ArgumentList ('/config:\"' + $iniRun + '\"') -PassThru; $scad=(Get-Date).AddMinutes($minuti); $ult=Get-Date")
out.append("  while(-not $p.HasExited -and (Get-Date) -lt $scad){ Start-Sleep -Seconds 10; if(((Get-Date) - $ult).TotalSeconds -ge 60){ Write-Host ('  ... ' + $tag + ' in corso da ' + [int]((Get-Date) - $t0).TotalMinutes + ' min'); $ult=Get-Date } }")
out.append("  if(-not $p.HasExited){ Write-Host ('ATTENZIONE: la corsa ' + $tag + ' non e finita entro ' + $minuti + ' minuti. NON chiudo il terminale: guardalo a mano.') -ForegroundColor Yellow; $script:ok=$false }")
out.append("  foreach($dir in @($DATI,$INST)){ foreach($f in @(Get-ChildItem -LiteralPath $dir -Filter ($rep + '*') -File -ErrorAction SilentlyContinue)){ Copy-Item -LiteralPath $f.FullName -Destination $raccolta -Force } }")
out.append("  $logs=Join-Path $DATI 'Tester'; foreach($lg in @(Get-ChildItem -LiteralPath $logs -Recurse -Filter '*.log' -File -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -ge $t0 -and $_.Directory.Name -eq 'logs' })){ Copy-Item -LiteralPath $lg.FullName -Destination (Join-Path $raccolta ('journal_' + $tag + '_' + $lg.Directory.Parent.Name + '_' + $lg.Name)) -Force }")
out.append("  Copy-Item -LiteralPath $iniRun -Destination $raccolta -Force")
out.append("}")
out.append("Corsa 4 'TICK' 240")
out.append("if($script:ok){ Corsa 1 'M1' 60 }")
out.append("$trov=@(Get-ChildItem -LiteralPath $raccolta -File).Count; if($trov -le 2){ Write-Host 'Nessun report trovato: il tester potrebbe non essere partito. Mandami lo screenshot di questa finestra.' -ForegroundColor Red }")
out.append("$zip=Join-Path $od ('GOLDENARTU_' + $stamp + '.zip'); Compress-Archive -Path (Join-Path $raccolta '*') -DestinationPath $zip -Force")
out.append("Write-Host ''")
out.append("Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow")
out.append("Write-Host '###   >>>   QUESTO E LO ZIP DA MANDARE A CLAUDE   <<<   ###' -ForegroundColor Black -BackgroundColor Yellow")
out.append("Write-Host $zip -ForegroundColor Black -BackgroundColor Yellow")
out.append("Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow")
out.append("try { Start-Process explorer.exe -ArgumentList ('/select,\"' + $zip + '\"') } catch { }")
txt='\r\n'.join(out) if False else '\n'.join(out)+'\n'
open('/home/user/GITHUB/backtest_pipeline/righe/TESTER_GOLDENARTU.ps1','w',encoding='utf-8',newline='\n').write(txt)
print(len(txt),hashlib.sha256(txt.encode()).hexdigest().upper())
