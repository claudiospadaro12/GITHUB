# MARCATORE_INSTALLA_LEDGER_v1
# Installa e compila lo script ABTG_ExportDeals (SOLA LETTURA) nel terminale scelto, scarica il pannello ABTG_Ledger.html sul Desktop (cartella ABTG_LEDGER) e, dopo che lo script e stato lanciato su un grafico, copia il file ABTG_DEALS_<conto>.csv accanto al pannello. Non tocca ordini, EA, profili e non chiude il terminale.
$ErrorActionPreference='Continue'
$DATI=$env:LEDGER_DATI; if(-not $DATI){ $DATI=$env:FTMO_DATI }; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' (imposta $env:LEDGER_DATI con la cartella dati del terminale che vuoi leggere)') -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='451971d803cb2e9f31b9418dc7105a73a2cb5c43'; $SHAM='C1C8DEDE17AD2C1E988E3DC70D99A7A897247093183A42AEACE9943DE98E60AE'; $SHAH='C540C5FD0814337612D0724473B304C393F1AFA8B0BB73B16BD950A8C8EF7119'
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
$desk=[Environment]::GetFolderPath('Desktop'); $cart=Join-Path $desk 'ABTG_LEDGER'; New-Item -ItemType Directory -Force -Path $cart | Out-Null
$html=Join-Path $cart 'ABTG_Ledger.html'
$serveH=$true; if(Test-Path -LiteralPath $html){ if((Get-FileHash -LiteralPath $html -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHAH){ $serveH=$false } }
if($serveH){ $tmp=Join-Path $env:TEMP 'ABTG_Ledger.html'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue; irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/tools/ABTG_Ledger/ABTG_Ledger.html?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp; $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $SHAH){ Write-Host ('MI FERMO: SHA256 del pannello diverso: ' + $H) -ForegroundColor Red; return }; Copy-Item -LiteralPath $tmp -Destination $html -Force; Write-Host ('Pannello scaricato: ' + $html) -ForegroundColor Green }
$dst=Join-Path $DATI 'MQL5\Scripts\ABTG\ABTG_ExportDeals.mq5'; $ex5=[IO.Path]::ChangeExtension($dst,'.ex5')
$serve=$true; if((Test-Path -LiteralPath $dst) -and (Test-Path -LiteralPath $ex5)){ if((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHAM){ $serve=$false } }
if($serve){
  $tmp=Join-Path $env:TEMP 'ABTG_ExportDeals.mq5'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_ExportDeals.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $SHAM){ Write-Host ('MI FERMO: SHA256 dello script diverso: ' + $H) -ForegroundColor Red; return }
  New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; Copy-Item -LiteralPath $tmp -Destination $dst -Force
  $of=Join-Path $DATI 'origin.txt'; $INST=$null; if(Test-Path -LiteralPath $of){ $INST=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\') }
  $MEE=$(if($INST){ Join-Path $INST 'metaeditor64.exe' }else{ '' })
  if(-not $MEE -or -not (Test-Path -LiteralPath $MEE)){ Write-Host 'Script copiato ma non trovo MetaEditor: aprilo, compila ABTG_ExportDeals (F7) e rilancia la riga.' -ForegroundColor Yellow; return }
  $lg=Join-Path $env:TEMP 'ABTG_ExportDeals.log'; Remove-Item -LiteralPath $lg -Force -ErrorAction SilentlyContinue
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $tx=''; if(Test-Path -LiteralPath $lg){ $tx=Leggi $lg }; $m=[regex]::Match($tx,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*')
  if(-not ((Test-Path -LiteralPath $ex5) -and $m.Success -and $m.Groups[1].Value -eq '0')){ Write-Host ('LO SCRIPT NON COMPILA: ' + $tx) -ForegroundColor Red; return }
  Write-Host 'Script installato e compilato (0 errori).' -ForegroundColor Green }
$com=Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files'
$csv=@(Get-ChildItem -LiteralPath $com -Filter 'ABTG_DEALS_*.csv' -File -ErrorAction SilentlyContinue | Where-Object { ((Get-Date) - $_.LastWriteTime).TotalMinutes -lt 30 } | Sort-Object LastWriteTime -Descending)
if($csv.Count -eq 0){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (20 secondi, lo script e di sola lettura):' -ForegroundColor Cyan
  Write-Host ' 1) In MT5: Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_ExportDeals su un grafico qualsiasi (Input: giorni = 0 per tutto lo storico).' -ForegroundColor Cyan
  Write-Host ' 2) Compare un avviso con il numero di operazioni scritte. Poi RILANCIA QUESTA STESSA RIGA: copia il file accanto al pannello.' -ForegroundColor Cyan
  Write-Host ('Pannello gia pronto in: ' + $html) -ForegroundColor Gray
  return }
$ultimo=$null; foreach($c in $csv){ $dd=Join-Path $cart ($c.BaseName + '_' + $c.LastWriteTime.ToString('yyyyMMdd_HHmm') + '.csv'); Copy-Item -LiteralPath $c.FullName -Destination $dd -Force; Write-Host ('Copiato: ' + $dd) -ForegroundColor Green; $ultimo=$dd }
Write-Host ''
Write-Host 'APRI ABTG_Ledger.html (doppio clic) e TRASCINA il file .csv nel riquadro. Allega a me il .csv e, se vuoi che lo legga io, anche uno screenshot del pannello.' -ForegroundColor Cyan
Write-Host 'FILE DA ALLEGARE (CSV):' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $ultimo -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $ultimo + '"') } catch { }
