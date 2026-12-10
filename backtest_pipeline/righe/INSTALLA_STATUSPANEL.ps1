# MARCATORE_INSTALLA_STATUSPANEL_v1
# Installa (SHA256 verificati) lo SPECCHIETTO DI STATO ABTG: include ABTG_StatusPanel.mqh, indicatore ABTG_StatusPanelEA (per i set UBS di Wim) e le nuove versioni di GoldenZoe_H4 1.15, GoldenArtu 1.04, ClauBigben 1.01, GoldichiClau 3.12 nel terminale MT5 FTMO, e COMPILA. NON chiude il terminale, NON stacca/attacca EA, NON tocca ordini o posizioni. Sola scrittura di file in MQL5. Le vecchie versioni vengono salvate come .bak.
$ErrorActionPreference='Continue'
$CONTO='510359516'
$cand=New-Object System.Collections.Generic.List[object]
$baseT=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'
  if(Test-Path -LiteralPath $of){ $ip=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim(); if($ip -match 'FTMO' -and (Test-Path -LiteralPath (Join-Path $ip 'terminal64.exe'))){ $cand.Add([pscustomobject]@{Inst=$ip;Dati=$o.FullName}) } } }
if($env:FTMO_DATI){ $dd=$env:FTMO_DATI.TrimEnd('\'); $of=Join-Path $dd 'origin.txt'
  if(-not (Test-Path -LiteralPath $of)){ Write-Host ('MI FERMO: in ' + $dd + ' non c e origin.txt') -ForegroundColor Red; return }
  $ip=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\')
  if(-not (Test-Path -LiteralPath (Join-Path $ip 'terminal64.exe'))){ Write-Host ('MI FERMO: origin.txt indica ' + $ip + ' ma li non c e terminal64.exe') -ForegroundColor Red; return }
  $f=@(Get-ChildItem -LiteralPath (Join-Path $dd 'config'),(Join-Path $dd 'logs') -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 6)
  $trovato=(($f.Count -gt 0) -and [bool]($f | Select-String -SimpleMatch -Pattern $CONTO -List -ErrorAction SilentlyContinue))
  Write-Host ('Terminale: ' + $ip) -ForegroundColor Cyan; Write-Host ('Tracce del conto ' + $CONTO + ' nei file di config/log: ' + $(if($trovato){'SI'}else{'NO'})) -ForegroundColor $(if($trovato){'Green'}else{'Yellow'})
  $r=Read-Host 'E il terminale della challenge FTMO? (s/n)'; if($r -ne 's'){ Write-Host 'Annullato, non ho toccato niente.' -ForegroundColor Yellow; return }
  $cand.Clear(); $cand.Add([pscustomobject]@{Inst=$ip;Dati=$dd}); $env:FTMO_MT5=$ip }
if($env:FTMO_MT5 -and -not $env:FTMO_DATI){ $pp=$env:FTMO_MT5.TrimEnd('\'); $dd=$null
  if(-not (Test-Path -LiteralPath (Join-Path $pp 'terminal64.exe'))){ Write-Host ('MI FERMO: in ' + $pp + ' non c e terminal64.exe') -ForegroundColor Red; return }
  if(Test-Path -LiteralPath (Join-Path $pp 'MQL5')){ $dd=$pp } else { foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $ip=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\'); if($ip -eq $pp){ $dd=$o.FullName } } } }
  if(-not $dd){ Write-Host 'MI FERMO: non trovo la cartella dati di quel terminale.' -ForegroundColor Red; return }
  $cand.Clear(); $cand.Add([pscustomobject]@{Inst=$pp;Dati=$dd}) }
$roots=@('C:\','C:\Program Files','C:\Program Files (x86)','D:\')
if(-not $env:FTMO_MT5){ foreach($r in $roots){ foreach($d in @(Get-ChildItem -LiteralPath $r -Directory -Filter '*FTMO*' -ErrorAction SilentlyContinue)){ if((Test-Path -LiteralPath (Join-Path $d.FullName 'terminal64.exe')) -and (Test-Path -LiteralPath (Join-Path $d.FullName 'MQL5')) -and -not ($cand | Where-Object { $_.Dati -eq $d.FullName })){ $cand.Add([pscustomobject]@{Inst=$d.FullName;Dati=$d.FullName}) } } } }
if($cand.Count -eq 0){ Write-Host 'MI FERMO: non trovo nessun terminale MT5 con FTMO nel nome su questo computer. Se sai la cartella, imposta prima la variabile FTMO_MT5 con il percorso del terminale FTMO (dammi il percorso e ti preparo la riga) e rilancia.' -ForegroundColor Red; return }
$hit=@($cand | Where-Object { $d=$_.Dati; $f=@(Get-ChildItem -LiteralPath (Join-Path $d 'config'),(Join-Path $d 'logs') -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 6); ($f.Count -gt 0) -and ($f | Select-String -SimpleMatch -Pattern $CONTO -List -ErrorAction SilentlyContinue) })
if($env:FTMO_MT5){ $T=$cand[0] } elseif($hit.Count -eq 1){ $T=$hit[0] } else {
  $pool=$(if($hit.Count -gt 1){ $hit } else { $cand }); Write-Host ('Terminali FTMO trovati (' + $(if($hit.Count -gt 1){'tutti col conto ' + $CONTO}else{'nessuno con tracce del conto ' + $CONTO}) + '):') -ForegroundColor Yellow
  for($i=0;$i -lt $pool.Count;$i++){ Write-Host (' [' + $i + '] ' + $pool[$i].Inst + '   dati: ' + $pool[$i].Dati) }
  $s=Read-Host 'Numero del terminale della CHALLENGE (quello col conto 510359516)'; if($s -notmatch '^\d+$' -or [int]$s -ge $pool.Count){ Write-Host 'MI FERMO: scelta non valida.' -ForegroundColor Red; return }; $T=$pool[[int]$s] }
$INST=$T.Inst; $DATI=$T.Dati; $MEE=Join-Path $INST 'metaeditor64.exe'
Write-Host ('Uso: ' + $INST + '   (dati: ' + $DATI + ')') -ForegroundColor Cyan
if(-not (Test-Path -LiteralPath $MEE)){ Write-Host ('MI FERMO: non trovo ' + $MEE) -ForegroundColor Red; return }
if(@(Get-Process -Name metaeditor64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -and $_.Path.StartsWith($INST + '\',[StringComparison]::OrdinalIgnoreCase) }).Count -gt 0){ Write-Host 'MI FERMO: chiudi MetaEditor di questo terminale (il terminale MT5 e i tuoi ordini restano com e).' -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='7e6a9522ba71d8dbb997c760cf4c2d1598f98bb4'
$LISTA=@(
  @('mql5/Include/ABTG/ABTG_StatusPanel.mqh','MQL5\Include\ABTG','ABTG_StatusPanel.mqh','210AC99058DA2D4D5389C718D04826B861D48DB96D91A6758A4150055029AEDA'),
  @('mql5/Indicators/ABTG_StatusPanelEA.mq5','MQL5\Indicators\ABTG','ABTG_StatusPanelEA.mq5','C8A2E41B97E961519428BB2FDC5421934ACE70B005F1162C8FE8303488753723'),
  @('mql5/Experts/GoldenZoe_H4.mq5','MQL5\Experts\FTMO_COMBO','GoldenZoe_H4.mq5','047257822B14B878050C09324DA8FEAA0AB8F4E4BFD6578F0B26489ADEA6E4B3'),
  @('mql5/Experts/GoldenArtu.mq5','MQL5\Experts\FTMO_COMBO','GoldenArtu.mq5','A00DEDC5E39A9E6D034317950055A28A4E4AC402D3B2638EDE5E476292F21F7F'),
  @('mql5/Experts/ClauBigben.mq5','MQL5\Experts\FTMO_COMBO','ClauBigben.mq5','3E91ADF34722EDB3993021BA8291DDA68B4B4ED45CD14E1BDE762EF76EF3931B'),
  @('mql5/Experts/GoldichiClau.mq5','MQL5\Experts\FTMO_COMBO','GoldichiClau.mq5','28063597E24F86F47BD18573C8D3716735961A3C59E92C6A2E2E2D588110791C')
)
$W=Join-Path $env:TEMP 'statuspanel_install'; New-Item -ItemType Directory -Force -Path $W | Out-Null
foreach($f in $LISTA){ $tmp=Join-Path $W $f[2]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $f[3]){ Write-Host ('MI FERMO: SHA256 diverso per ' + $f[2] + ': ' + $H) -ForegroundColor Red; return } }
foreach($f in $LISTA){ $tmp=Join-Path $W $f[2]; $dd=Join-Path $DATI $f[1]; New-Item -ItemType Directory -Force -Path $dd | Out-Null; $dst=Join-Path $dd $f[2]
  if((Test-Path -LiteralPath $dst) -and ((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -ne $f[3])){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmm')) -Force }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; Write-Host ('Installato: ' + $f[1] + '\' + $f[2]) -ForegroundColor Green }
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$stamp=(Get-Date).ToString('yyyyMMdd_HHmm'); $logTot=Join-Path $od ('STATUSPANEL_compilazione_' + $stamp + '.log'); $tutti=$true; $somm=New-Object System.Collections.Generic.List[string]
foreach($f in @($LISTA | Where-Object { $_[2] -like '*.mq5' })){
  $nome=$f[2]; $src=Join-Path (Join-Path $DATI $f[1]) $nome; $ex5=[IO.Path]::ChangeExtension($src,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue; $lg=Join-Path $W ($nome + '.log'); Remove-Item -LiteralPath $lg -Force -ErrorAction SilentlyContinue
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $src + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $tx=''; $esito='NESSUN LOG'; if(Test-Path -LiteralPath $lg){ $b=[IO.File]::ReadAllBytes($lg); $tx=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }); $m=[regex]::Match($tx,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*'); if($m.Success){ $esito=('errori ' + $m.Groups[1].Value + ', avvisi ' + $m.Groups[2].Value) } }
  $ok=((Test-Path -LiteralPath $ex5) -and $esito -match 'errori 0'); if(-not $ok){ $tutti=$false }
  $somm.Add($nome + ': ' + $esito + $(if($ok){' OK'}else{' NON COMPILATO'})); Write-Host ($nome + ': ' + $esito) -ForegroundColor $(if($ok){'Green'}else{'Red'})
  Add-Content -LiteralPath $logTot -Value ('===== ' + $nome + ' =====') -Encoding UTF8; Add-Content -LiteralPath $logTot -Value (($tx -split "`r?`n" | Where-Object { $_ -match 'error|warning|Result' }) -join "`r`n") -Encoding UTF8 }
Add-Content -LiteralPath $logTot -Value ('TERMINALE: ' + $INST + ' | SOMMARIO: ' + ($somm -join ' | ')) -Encoding UTF8
Write-Host ''
if($tutti){ Write-Host 'TUTTO COMPILA (4 EA + indicatore). I file sono pronti ma NESSUN EA in esecuzione e stato toccato: continuano col codice vecchio finche non li riattacchi.' -ForegroundColor Green
  Write-Host ' EA NOSTRI (Zoe, Artu, ClauBigben, GoldichiClau): fallo SOLO senza posizioni ne ordini pendenti (es. nel weekend). Togli l EA dal grafico, riattaccalo, Input -> Carica il SUO set; lo specchietto compare da solo (input InpPanel = true).' -ForegroundColor Cyan
  Write-Host ' SET DI WIM (DowCla, YenZoe, NasLory, Emily, StefyGold): NON si toccano. Su ognuno di quei grafici: Inserisci -> Indicatori -> Personalizzati -> ABTG\ABTG_StatusPanelEA e negli Input metti nome, MAGIC del set (es. DowCla MEDIO 984012, YenZoe 983012, NasLory 985012, Emily 982062, StefyGold PROP 992031) e commento. Un indicatore per grafico. Non tocca gli ordini.' -ForegroundColor Cyan
} else { Write-Host 'QUALCUNO NON COMPILA: allega il log qui sotto.' -ForegroundColor Red }
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (log di compilazione)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $logTot -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $logTot + '"') } catch { }
