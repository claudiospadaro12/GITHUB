# MARCATORE_SLIPPAGE_DUE_CONTI_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_SlippageExport v1.01 in MQL5\Scripts\ABTG di ciascun terminale). Esporta dal terminale FTMO (challenge) e dal terminale del conto REALE BCM tutti i deal degli ultimi giorni con l'ordine che li ha generati (prezzo richiesto contro prezzo eseguito) e i tick intorno al fill degli ingressi su ordini stop. Serve a confrontare lo slippage dei due broker. Non tocca ordini, posizioni, EA e non chiude i terminali.
$ErrorActionPreference='Continue'
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='222938f7804b295fc8e41f6ddcd23424888a0347'; $SHA='C617FEFFA73DC205442597B6C0DE8A7D318F7F1572EBF2C2C3760BF276DC1BD6'
$datiFtmo=$env:FTMO_DATI;  if(-not $datiFtmo){  $datiFtmo=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
$datiReale=$env:REALE_DATI; if(-not $datiReale){ $datiReale=Join-Path $env:APPDATA 'MetaQuotes\Terminal\E23E1504A8D02A22179395F0652B86B6' }
$conti=@( @{Nome='FTMO'; Dati=$datiFtmo}, @{Nome='REALE'; Dati=$datiReale} )
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $tx=[Text.Encoding]::Unicode.GetString($b) } else { $tx=[Text.Encoding]::UTF8.GetString($b) }; return $tx.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
$tmp=Join-Path $env:TEMP 'ABTG_SlippageExport_v101.mq5'; $scaricato=$false
function Installa($c){
  $dati=$c.Dati; $dst=Join-Path $dati 'MQL5\Scripts\ABTG\ABTG_SlippageExport.mq5'; $ex5=[IO.Path]::ChangeExtension($dst,'.ex5')
  $serve=$true; if((Test-Path -LiteralPath $dst) -and (Test-Path -LiteralPath $ex5)){ if((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHA){ $serve=$false } }
  if(-not $serve){ Write-Host ($c.Nome + ': script gia installato e compilato (v1.01).') -ForegroundColor Green; return $true }
  if(-not $script:scaricato){
    Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
    irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_SlippageExport.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
    $hash=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant()
    if($hash -ne $SHA){ Write-Host ('MI FERMO: SHA256 diverso: ' + $hash) -ForegroundColor Red; return $false }
    $script:scaricato=$true }
  New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; Copy-Item -LiteralPath $tmp -Destination $dst -Force
  $of=Join-Path $dati 'origin.txt'; $inst=$null; if(Test-Path -LiteralPath $of){ $inst=(Leggi $of); $inst=($inst -replace "[\r\n]",'').Trim().TrimEnd('\') }
  $mee=$(if($inst){ Join-Path $inst 'metaeditor64.exe' }else{ '' })
  if(-not $mee -or -not (Test-Path -LiteralPath $mee)){ Write-Host ($c.Nome + ': script copiato ma non trovo MetaEditor (origin: ' + $inst + '). Aprilo, compila ABTG_SlippageExport (F7) e rilancia la riga.') -ForegroundColor Yellow; return $false }
  $lg=Join-Path $env:TEMP ('ABTG_SlippageExport_' + $c.Nome + '.log'); Remove-Item -LiteralPath $lg -Force -ErrorAction SilentlyContinue
  [void](Start-Process -FilePath $mee -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $dati 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $log=''; if(Test-Path -LiteralPath $lg){ $log=Leggi $lg }; $m=[regex]::Match($log,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*')
  if(-not ((Test-Path -LiteralPath $ex5) -and $m.Success -and $m.Groups[1].Value -eq '0')){ Write-Host ($c.Nome + ': LO SCRIPT NON COMPILA: ' + $log) -ForegroundColor Red; return $false }
  Write-Host ($c.Nome + ': script installato e compilato (0 errori).') -ForegroundColor Green; return $true }
$pronti=@(); $daFare=@()
foreach($c in $conti){
  $cartella=Join-Path $c.Dati 'MQL5'
  if(-not (Test-Path -LiteralPath $cartella)){ Write-Host ($c.Nome + ': non trovo ' + $c.Dati + ' (se il terminale e un altro imposta FTMO_DATI o REALE_DATI). SALTATO.') -ForegroundColor Red; continue }
  if(-not (Installa $c)){ continue }
  $cand=$null; $files=Join-Path $c.Dati 'MQL5\Files'
  if(Test-Path -LiteralPath $files){ $cand=Get-ChildItem -LiteralPath $files -Filter 'ABTG_SLIPPAGE_*.csv' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1 }
  $ok=$false; if($cand){ $eta=((Get-Date)-$cand.LastWriteTime).TotalMinutes; if($eta -lt 90 -and $cand.Length -gt 200){ $ok=$true } }
  if($ok){ $pronti += ,@($c.Nome,$cand) } else { $daFare += $c.Nome } }
if($daFare.Count -gt 0){
  Write-Host ''
  Write-Host ('ORA FAI QUESTO nel terminale ' + ($daFare -join ' e nel terminale ') + ' (lo script legge soltanto, non tocca niente):') -ForegroundColor Cyan
  Write-Host ' 1) In MT5: Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_SlippageExport su un grafico qualsiasi. Input: lascia i valori di default (giorni 120, simboli gia elencati). Compare un avviso "fatto" (uno-due minuti).' -ForegroundColor Cyan
  Write-Host ' 2) Rilancia QUESTA STESSA riga: raccoglie i file di entrambi i conti, li comprime e li mostra in giallo.' -ForegroundColor Cyan
  if($pronti.Count -eq 0){ return } }
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; $stamp=(Get-Date).ToString('yyyyMMdd_HHmm')
$cart=Join-Path $od ('SLIPPAGE_CONFRONTO_' + $stamp); New-Item -ItemType Directory -Force -Path $cart | Out-Null
foreach($p in $pronti){
  $righe=@(Import-Csv -LiteralPath $p[1].FullName -Delimiter ';')
  $nIn=@($righe | Where-Object { $_.entry -eq '0' }).Count
  $nStop=@($righe | Where-Object { $_.entry -eq '0' -and ($_.ord_tipo -in @('4','5','6','7')) }).Count
  $nTick=@($righe | Where-Object { [int]$_.tick_n -gt 0 }).Count
  Write-Host ($p[0] + ': deal ' + $righe.Count + '  ingressi ' + $nIn + '  ingressi su ordine stop ' + $nStop + '  con tick ' + $nTick) -ForegroundColor Gray
  if($nTick -eq 0 -and $nStop -gt 0){ Write-Host ('  ATTENZIONE ' + $p[0] + ': nessun tick letto (storico tick non disponibile nel terminale per quei giorni): resta il confronto prezzo richiesto contro eseguito.') -ForegroundColor Yellow }
  Copy-Item -LiteralPath $p[1].FullName -Destination (Join-Path $cart ($p[0] + '_' + $p[1].Name)) -Force }
$zip=$cart + '.zip'; Remove-Item -LiteralPath $zip -Force -ErrorAction SilentlyContinue
Compress-Archive -Path (Join-Path $cart '*') -DestinationPath $zip -Force
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $zip -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $zip + '"') }catch{}
