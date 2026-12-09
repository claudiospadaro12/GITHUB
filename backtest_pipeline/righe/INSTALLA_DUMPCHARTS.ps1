# MARCATORE_INSTALLA_DUMPCHARTS_v1
# Installa (SHA256 verificato) lo script di sola lettura ABTG_DumpCharts nel terminale MT5 FTMO e lo COMPILA. Lo script salva un modello .tpl per ogni grafico (EA e input compresi) per poterli confrontare con i preset. NON chiude il terminale, NON tocca ordini/posizioni/conto, NON attacca ne stacca EA.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
$of=Join-Path $DATI 'origin.txt'
if(-not (Test-Path -LiteralPath $of)){ Write-Host ('MI FERMO: in ' + $DATI + ' non c e origin.txt (imposta $env:FTMO_DATI)') -ForegroundColor Red; return }
$INST=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\')
$MEE=Join-Path $INST 'metaeditor64.exe'
Write-Host ('Uso: ' + $INST + '   (dati: ' + $DATI + ')') -ForegroundColor Cyan
if(-not (Test-Path -LiteralPath $MEE)){ Write-Host ('MI FERMO: non trovo ' + $MEE) -ForegroundColor Red; return }
if(@(Get-Process -Name metaeditor64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -and $_.Path.StartsWith($INST + '\',[StringComparison]::OrdinalIgnoreCase) }).Count -gt 0){ Write-Host 'MI FERMO: chiudi MetaEditor di questo terminale (il terminale MT5 e i tuoi ordini restano com e).' -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='2ca008338a663cc80d3169409a054df03cd97a4b'
$SHAS='E8DF159B0B375350D0ABD97287A43777C9000C7B4786EA9ADCBCFBB67F3AB1CB'
$W=Join-Path $env:TEMP 'ftmo_dump_install'; New-Item -ItemType Directory -Force -Path $W | Out-Null
$tmp=Join-Path $W 'ABTG_DumpCharts.mq5'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_DumpCharts.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
$H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $SHAS){ Write-Host ('MI FERMO: SHA256 diverso: ' + $H) -ForegroundColor Red; return }
$dd=Join-Path $DATI 'MQL5\Scripts\ABTG'; New-Item -ItemType Directory -Force -Path $dd | Out-Null; $dst=Join-Path $dd 'ABTG_DumpCharts.mq5'
Copy-Item -LiteralPath $tmp -Destination $dst -Force; Write-Host 'Installato: MQL5\Scripts\ABTG\ABTG_DumpCharts.mq5' -ForegroundColor Green
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$stamp=(Get-Date).ToString('yyyyMMdd_HHmm'); $logTot=Join-Path $od ('FTMO_DUMPCHARTS_compilazione_' + $stamp + '.log')
$ex5=[IO.Path]::ChangeExtension($dst,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue; $lg=Join-Path $W 'dump.log'
[void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
$tx=''; $esito='NESSUN LOG'; if(Test-Path -LiteralPath $lg){ $b=[IO.File]::ReadAllBytes($lg); $tx=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }); $m=[regex]::Match($tx,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*'); if($m.Success){ $esito=('errori ' + $m.Groups[1].Value + ', avvisi ' + $m.Groups[2].Value) } }
$ok=((Test-Path -LiteralPath $ex5) -and $esito -match 'errori 0')
Write-Host ('ABTG_DumpCharts: ' + $esito) -ForegroundColor $(if($ok){'Green'}else{'Red'})
Add-Content -LiteralPath $logTot -Value ('TERMINALE: ' + $INST + ' | ' + $esito + $(if($ok){' OK'}else{' NON COMPILATO'})) -Encoding UTF8
Add-Content -LiteralPath $logTot -Value (($tx -split "`r?`n" | Where-Object { $_ -match 'error|warning|Result' }) -join "`r`n") -Encoding UTF8
Write-Host ''
if($ok){ Write-Host 'COMPILA. Passi a mano (non tocca nessun EA): Navigatore -> Script -> clic destro Aggiorna -> ABTG -> ABTG_DumpCharts: trascinalo su un grafico qualsiasi (es. EURUSD del Guardian). Esce da solo e scrive il giornale Esperti. Poi lancia la riga CONTROLLA_FTMO_INPUTS.' -ForegroundColor Green } else { Write-Host 'Lo script NON compila: allega il log qui sotto.' -ForegroundColor Red }
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (log di compilazione)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $logTot -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $logTot + '"') } catch { }
