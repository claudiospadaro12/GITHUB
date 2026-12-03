# MARCATORE_INSTALLA_FTMO_GUARDIAN_v1
# Installa (SHA256 verificati) il GUARDIAN v1.18 e il suo set FTMO nel terminale MT5 FTMO e lo COMPILA. NON chiude il terminale, NON tocca ordini/posizioni/conto, NON attacca EA ai grafici (si fa a mano). Copie .bak dei file preesistenti diversi.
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
$PIN='3bbd8f1f1f032619275f956417f12727b845ac1b'
$LISTA=@(
  @('mql5_patch/copia_v1_18/ABTG_Guardian_v118_PROVA.mq5','MQL5\Experts\FTMO_COMBO','ABTG_Guardian_v118.mq5','3D84598066650DBE07A70E795290D7CC750001C3DF6953EBFBD3C2D424219853'),
  @('mql5/Include/ABTG_PausaGuardian.mqh','MQL5\Include','ABTG_PausaGuardian.mqh','3EC971152E85E0082488CC4243FF45AE09948C191D52AB96050B48F94641A737'),
  @('forward_demo/FTMO_COMBO_05_09_09_015/5_Guardian_v118_FTMO.set','MQL5\Presets','5_Guardian_v118_FTMO.set','915B75EEF47362C17167D17D9B4954BA15D86A711FE89B468DEE0EDEB232E812'),
  @('forward_demo/FTMO_COMBO_05_09_09_015/5b_Guardian_v118_FTMO_SOLO_OGGI.set','MQL5\Presets','5b_Guardian_v118_FTMO_SOLO_OGGI.set','87CB6C327316CF320F43F50102D092F10BECBC193C6B0C9A3C8560844A6E4727')
)
$W=Join-Path $env:TEMP 'ftmo_combo_install'; New-Item -ItemType Directory -Force -Path $W | Out-Null
foreach($f in $LISTA){ $tmp=Join-Path $W $f[2]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $f[3]){ Write-Host ('MI FERMO: SHA256 diverso per ' + $f[2] + ': ' + $H) -ForegroundColor Red; return } }
foreach($f in $LISTA){ $tmp=Join-Path $W $f[2]; $dd=Join-Path $DATI $f[1]; New-Item -ItemType Directory -Force -Path $dd | Out-Null; $dst=Join-Path $dd $f[2]
  if((Test-Path -LiteralPath $dst) -and ((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -ne $f[3])){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss')) -Force }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; Write-Host ('Installato: ' + $f[1] + '\' + $f[2]) -ForegroundColor Green }
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$stamp=(Get-Date).ToString('yyyyMMdd_HHmm'); $logTot=Join-Path $od ('FTMO_GUARDIAN_compilazione_' + $stamp + '.log'); $tutti=$true; $somm=New-Object System.Collections.Generic.List[string]
foreach($nome in @('ABTG_Guardian_v118.mq5')){
  $src=Join-Path $DATI ('MQL5\Experts\FTMO_COMBO\' + $nome); $ex5=[IO.Path]::ChangeExtension($src,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue; $lg=Join-Path $W ($nome + '.log')
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $src + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $tx=''; $esito='NESSUN LOG'; if(Test-Path -LiteralPath $lg){ $b=[IO.File]::ReadAllBytes($lg); $tx=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }); $m=[regex]::Match($tx,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*'); if($m.Success){ $esito=('errori ' + $m.Groups[1].Value + ', avvisi ' + $m.Groups[2].Value) } }
  $ok=((Test-Path -LiteralPath $ex5) -and $esito -match 'errori 0'); if(-not $ok){ $tutti=$false }
  $somm.Add($nome + ': ' + $esito + $(if($ok){' OK'}else{' NON COMPILATO'})); Write-Host ($nome + ': ' + $esito) -ForegroundColor $(if($ok){'Green'}else{'Red'})
  Add-Content -LiteralPath $logTot -Value ('===== ' + $nome + ' =====') -Encoding UTF8; Add-Content -LiteralPath $logTot -Value (($tx -split "`r?`n" | Where-Object { $_ -match 'error|warning|Result' }) -join "`r`n") -Encoding UTF8 }
Add-Content -LiteralPath $logTot -Value ('TERMINALE: ' + $INST + ' | SOMMARIO: ' + ($somm -join ' | ')) -Encoding UTF8
Write-Host ''
if($tutti){ Write-Host 'GUARDIAN COMPILATO. Ora i passi a mano (nessun EA e stato attaccato):' -ForegroundColor Green
  Write-Host ' 1) Navigatore -> tasto destro su Expert Advisors -> Aggiorna: il Guardian e in Expert Advisors\FTMO_COMBO\ABTG_Guardian_v118.' -ForegroundColor Cyan
  Write-Host ' 2) UN SOLO grafico nuovo (es. XAUUSD H1): trascina il Guardian, spunta Consenti trading algoritmico, Input -> Carica.' -ForegroundColor Cyan
  Write-Host ' 3) OGGI carica 5b_Guardian_v118_FTMO_SOLO_OGGI.set (2,36%): partendo a meta giornata il Guardian non vede la perdita gia fatta oggi. Pannello: StartBalance 80000, giornaliero 2,36%, totale 9,5%, baseline = saldo di adesso.' -ForegroundColor Yellow
  Write-Host ' 4) DOMANI dopo le 01:00 server: Input -> Carica 5_Guardian_v118_FTMO.set (4,7%). Quando scatta chiude TUTTO il conto (anche ordini manuali) e blocca fino al reset (01:00 server).' -ForegroundColor Cyan
} else { Write-Host 'IL GUARDIAN NON COMPILA: allega il log qui sotto.' -ForegroundColor Red }
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (log di compilazione)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $logTot -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $logTot + '"') } catch { }
