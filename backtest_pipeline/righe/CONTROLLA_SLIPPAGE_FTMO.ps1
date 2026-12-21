# MARCATORE_SLIPPAGE_EXPORT_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_SlippageExport in MQL5\Scripts\ABTG). Legge sul terminale FTMO tutti i deal degli ultimi giorni con l'ordine che li ha generati (prezzo richiesto contro prezzo eseguito) e, per gli ingressi su ordini stop dell'oro, i tick intorno al fill: serve a misurare lo slippage reale e a scomporlo in gap e ritardo. Non tocca ordini, posizioni, EA e non chiude il terminale.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' (se il terminale e un altro imposta FTMO_DATI)') -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='b141c8fe945193d7f0e19b8b3adf34bb53ab76dc'; $SHA='A0D37657DE1CE10A089215763B06623D9C3B4755FF9B72F66D97C7C175FB2D63'
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
$dst=Join-Path $DATI 'MQL5\Scripts\ABTG\ABTG_SlippageExport.mq5'
$ex5=[IO.Path]::ChangeExtension($dst,'.ex5')
$serve=$true; if((Test-Path -LiteralPath $dst) -and (Test-Path -LiteralPath $ex5)){ if((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHA){ $serve=$false } }
if($serve){
  $tmp=Join-Path $env:TEMP 'ABTG_SlippageExport.mq5'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_SlippageExport.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $SHA){ Write-Host ('MI FERMO: SHA256 diverso: ' + $H) -ForegroundColor Red; return }
  New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; Copy-Item -LiteralPath $tmp -Destination $dst -Force
  $of=Join-Path $DATI 'origin.txt'; $INST=$null; if(Test-Path -LiteralPath $of){ $INST=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\') }
  $MEE=$(if($INST){ Join-Path $INST 'metaeditor64.exe' }else{ '' })
  if(-not $MEE -or -not (Test-Path -LiteralPath $MEE)){ Write-Host 'Script copiato ma non trovo MetaEditor: aprilo, compila ABTG_SlippageExport (F7) e rilancia la riga.' -ForegroundColor Yellow; return }
  $lg=Join-Path $env:TEMP 'ABTG_SlippageExport.log'; Remove-Item -LiteralPath $lg -Force -ErrorAction SilentlyContinue
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $tx=''; if(Test-Path -LiteralPath $lg){ $tx=Leggi $lg }; $m=[regex]::Match($tx,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*')
  if(-not ((Test-Path -LiteralPath $ex5) -and $m.Success -and $m.Groups[1].Value -eq '0')){ Write-Host ('LO SCRIPT NON COMPILA: ' + $tx) -ForegroundColor Red; return }
  Write-Host 'Script installato e compilato (0 errori).' -ForegroundColor Green }
$riS=Join-Path $DATI 'MQL5\Files'
$cand=$null; if(Test-Path -LiteralPath $riS){ $cand=Get-ChildItem -LiteralPath $riS -Filter 'ABTG_SLIPPAGE_*.csv' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1 }
$pronto=$false
if($cand){ $eta=((Get-Date)-$cand.LastWriteTime).TotalMinutes; if($eta -lt 60 -and $cand.Length -gt 200){ $pronto=$true } }
if(-not $pronto){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (lo script legge soltanto, non tocca niente):' -ForegroundColor Cyan
  Write-Host ' 1) In MT5 (terminale FTMO): Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_SlippageExport su un grafico qualsiasi. Input: giorni 120, simboli tick XAUUSD (lascia i valori di default). Compare un avviso "fatto" (puo richiedere uno-due minuti per i tick).' -ForegroundColor Cyan
  Write-Host ' 2) Rilancia QUESTA STESSA riga: copia il file sul Desktop e lo mostra in giallo.' -ForegroundColor Cyan
  return }
$righe=@(Import-Csv -LiteralPath $cand.FullName -Delimiter ';')
$nIn=@($righe | Where-Object { $_.entry -eq '0' }).Count
$nStop=@($righe | Where-Object { $_.entry -eq '0' -and ($_.ord_tipo -in @('4','5','6','7')) }).Count
$nTick=@($righe | Where-Object { [int]$_.tick_n -gt 0 }).Count
$nOro=@($righe | Where-Object { $_.simbolo -eq 'XAUUSD' }).Count
Write-Host ('SLIPPAGE EXPORT  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) -ForegroundColor Cyan
Write-Host ('deal letti ' + $righe.Count + '  ingressi ' + $nIn + '  ingressi su ordine stop ' + $nStop + '  ingressi stop con tick ' + $nTick + '  deal XAUUSD ' + $nOro) -ForegroundColor Gray
if($nTick -eq 0 -and $nStop -gt 0){ Write-Host 'ATTENZIONE: nessun tick letto (il terminale non ha lo storico dei tick di quei giorni?): il file e comunque utile per prezzo richiesto contro prezzo eseguito.' -ForegroundColor Yellow }
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_SLIPPAGE_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.csv'); Copy-Item -LiteralPath $cand.FullName -Destination $out -Force
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
