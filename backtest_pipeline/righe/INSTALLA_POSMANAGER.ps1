# MARCATORE_INSTALLA_POSMANAGER_v1
# Installa (SHA256 verificato) ABTG_PosManager v1.00 in uno o piu terminali MT5 di QUESTO computer e lo COMPILA. NON chiude il terminale, NON tocca ordini/posizioni/conto, NON attacca l EA ai grafici (si fa a mano).
$ErrorActionPreference='Continue'
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='02ac29051739bff7af57d549c37d2a14477527d1'; $SHA='18F769DBDE7CC18AFB8001ACA00CD0C8EA8584950C4CBCAB5D45F4B8531CDA81'
$baseT=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
$cand=New-Object System.Collections.Generic.List[object]
foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'
  if(Test-Path -LiteralPath $of){ $ip=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim()
    if((Test-Path -LiteralPath (Join-Path $ip 'terminal64.exe')) -and (Test-Path -LiteralPath (Join-Path $o.FullName 'MQL5'))){ $cand.Add([pscustomobject]@{Inst=$ip;Dati=$o.FullName}) } } }
if($env:POS_MT5_DATI){ $dd=$env:POS_MT5_DATI.TrimEnd('\'); $of=Join-Path $dd 'origin.txt'
  if(-not (Test-Path -LiteralPath $of)){ Write-Host ('MI FERMO: in ' + $dd + ' non c e origin.txt') -ForegroundColor Red; return }
  $ip=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\'); $cand.Clear(); $cand.Add([pscustomobject]@{Inst=$ip;Dati=$dd}) }
if($cand.Count -eq 0){ Write-Host 'MI FERMO: non trovo nessun terminale MT5 in %APPDATA%\MetaQuotes\Terminal. Imposta la variabile POS_MT5_DATI con la cartella dati del terminale e rilancia.' -ForegroundColor Red; return }
Write-Host 'Terminali MT5 trovati su questo computer:' -ForegroundColor Cyan
for($i=0;$i -lt $cand.Count;$i++){ $lg=@(Get-ChildItem -LiteralPath (Join-Path $cand[$i].Dati 'logs') -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1)
  $acc=''; if($lg.Count -gt 0){ $m=Select-String -LiteralPath $lg[0].FullName -Pattern 'authorized on|autorizzato' -ErrorAction SilentlyContinue | Select-Object -Last 1; if($m){ $acc=$m.Line.Trim() } }
  Write-Host (' [' + $i + '] ' + $cand[$i].Inst + '   dati: ' + $cand[$i].Dati) ; if($acc){ Write-Host ('      ultimo accesso nel log: ' + $acc) -ForegroundColor DarkGray } }
$s=Read-Host 'Numero del terminale (o piu numeri separati da virgola) dove installare'
$sel=@(); foreach($x in ($s -split ',')){ $x=$x.Trim(); if($x -match '^\d+$' -and [int]$x -lt $cand.Count){ $sel+=$cand[[int]$x] } }
if($sel.Count -eq 0){ Write-Host 'MI FERMO: scelta non valida.' -ForegroundColor Red; return }
$W=Join-Path $env:TEMP 'posmanager_install'; New-Item -ItemType Directory -Force -Path $W | Out-Null; $tmp=Join-Path $W 'ABTG_PosManager.mq5'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Experts/ABTG_PosManager.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
$H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $SHA){ Write-Host ('MI FERMO: SHA256 diverso: ' + $H) -ForegroundColor Red; return }
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$stamp=(Get-Date).ToString('yyyyMMdd_HHmm'); $logTot=Join-Path $od ('POSMANAGER_compilazione_' + $stamp + '.log'); $tutti=$true
foreach($T in $sel){ $MEE=Join-Path $T.Inst 'metaeditor64.exe'
  if(-not (Test-Path -LiteralPath $MEE)){ Write-Host ('SALTO ' + $T.Inst + ': non trovo metaeditor64.exe') -ForegroundColor Red; $tutti=$false; continue }
  if(@(Get-Process -Name metaeditor64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -and $_.Path.StartsWith($T.Inst + '\',[StringComparison]::OrdinalIgnoreCase) }).Count -gt 0){ Write-Host ('SALTO ' + $T.Inst + ': chiudi MetaEditor di questo terminale e rilancia') -ForegroundColor Red; $tutti=$false; continue }
  $dd=Join-Path $T.Dati 'MQL5\Experts\ABTG'; New-Item -ItemType Directory -Force -Path $dd | Out-Null; $dst=Join-Path $dd 'ABTG_PosManager.mq5'
  if((Test-Path -LiteralPath $dst) -and ((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -ne $SHA)){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss')) -Force }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; Write-Host ('Installato: ' + $dst) -ForegroundColor Green
  $ex5=[IO.Path]::ChangeExtension($dst,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue; $lg=Join-Path $W ('compila_' + [Guid]::NewGuid().ToString('N') + '.log')
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $T.Dati 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $tx=''; $esito='NESSUN LOG'; if(Test-Path -LiteralPath $lg){ $b=[IO.File]::ReadAllBytes($lg); $tx=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }); $m=[regex]::Match($tx,'Result:[^\r\n]*'); if($m.Success){ $esito=$m.Value } }
  $ok=((Test-Path -LiteralPath $ex5) -and -not ($esito -match '[1-9][0-9]* error|errori [1-9]|[1-9][0-9]* errori')); if(-not $ok){ $tutti=$false }
  Write-Host ('ABTG_PosManager in ' + $T.Inst + ': ' + $esito + $(if($ok){' OK'}else{' NON COMPILATO'})) -ForegroundColor $(if($ok){'Green'}else{'Red'})
  Add-Content -LiteralPath $logTot -Value ('===== ' + $T.Inst + ' =====') -Encoding UTF8; Add-Content -LiteralPath $logTot -Value (($tx -split "`r?`n" | Where-Object { $_ -match 'error|warning|Result' }) -join "`r`n") -Encoding UTF8 }
Write-Host ''
if($tutti){ Write-Host 'ABTG_PosManager COMPILA. Passi a mano:' -ForegroundColor Green
  Write-Host ' 1) Navigatore -> tasto destro su Expert Advisors -> Aggiorna; trovi ABTG\ABTG_PosManager.' -ForegroundColor Cyan
  Write-Host ' 2) Trascinalo sul grafico del DAX (D30EUR): spunta Consenti trading algoritmico; resta tutto di default (parziale 20 punti 50%, finestra 08:49-12:00 ora server, una operazione al giorno).' -ForegroundColor Cyan
  Write-Host ' 3) Nel Giornale Esperti deve comparire la riga ABTG PosManager v1.00 INPUT. Il tasto Algo Trading del terminale deve essere VERDE. Non apre ordini: gestisce solo quelli che apri tu.' -ForegroundColor Cyan
  Write-Host ' 4) Diario: cartella Common\Files, file ABTG_PosManager_diario.csv (File -> Apri cartella dati comune).' -ForegroundColor Cyan
} else { Write-Host 'ABTG_PosManager NON COMPILA o terminale saltato: allega il log qui sotto.' -ForegroundColor Red }
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (log di compilazione)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $logTot -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $logTot + '"') } catch { }
