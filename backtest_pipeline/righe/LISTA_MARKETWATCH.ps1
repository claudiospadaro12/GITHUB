# MARCATORE_LISTA_MARKETWATCH_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_MarketWatchLista in MQL5\Scripts\ABTG). Passo 1: installa e compila lo script nel terminale BCM. Passo 2 (dopo che l'hai trascinato su un grafico): legge ABTG_MARKETWATCH.csv e scrive l'elenco dei simboli del Market Watch con specifiche e prima barra H1. Non tocca ordini, posizioni, EA e non chiude il terminale.
$ErrorActionPreference='Continue'
$DATI=$env:BCM_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\215D85D767A1C39E22D242C8114BF9F5' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' (imposta BCM_DATI con la cartella dati del terminale BCM: File > Apri cartella dati)') -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='bb12494c9e4168c824e6502f5537d3de52291733'; $SHA='6CA07DE96C8ADFC807CD417BC5FAD817B906408D08D7B43176D697ACD2C0F0D7'
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $by=$ms.ToArray() } finally { $fs.Dispose() }; if($by.Length -ge 2 -and $by[0] -eq 255 -and $by[1] -eq 254){ return [Text.Encoding]::Unicode.GetString($by) } else { return [Text.Encoding]::UTF8.GetString($by) } }
$dst=Join-Path $DATI 'MQL5\Scripts\ABTG\ABTG_MarketWatchLista.mq5'; $ex5=[IO.Path]::ChangeExtension($dst,'.ex5')
$serve=$true; if((Test-Path -LiteralPath $dst) -and (Test-Path -LiteralPath $ex5)){ if((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHA){ $serve=$false } }
if($serve){
  $tmp=Join-Path $env:TEMP 'ABTG_MarketWatchLista.mq5'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_MarketWatchLista.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $hh=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($hh -ne $SHA){ Write-Host ('MI FERMO: SHA256 diverso: ' + $hh) -ForegroundColor Red; return }
  New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; Copy-Item -LiteralPath $tmp -Destination $dst -Force
  $of=Join-Path $DATI 'origin.txt'; $INST=$null; if(Test-Path -LiteralPath $of){ $INST=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\') }
  if((-not $INST) -and (Test-Path -LiteralPath (Join-Path $DATI 'metaeditor64.exe'))){ $INST=$DATI }
  $MEE=''; if($INST){ $MEE=Join-Path $INST 'metaeditor64.exe' }
  if((-not $MEE) -or (-not (Test-Path -LiteralPath $MEE))){ Write-Host 'Script copiato ma non trovo MetaEditor: aprilo, compila ABTG_MarketWatchLista (F7) e rilancia la riga.' -ForegroundColor Yellow; return }
  $lg=Join-Path $env:TEMP 'ABTG_MarketWatchLista.log'; Remove-Item -LiteralPath $lg -Force -ErrorAction SilentlyContinue
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $lgt=''; if(Test-Path -LiteralPath $lg){ $lgt=Leggi $lg }; $mm=[regex]::Match($lgt,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*')
  if(-not ((Test-Path -LiteralPath $ex5) -and $mm.Success -and $mm.Groups[1].Value -eq '0')){ Write-Host ('LO SCRIPT NON COMPILA: ' + $lgt) -ForegroundColor Red; return }
  Write-Host 'Script installato e compilato (0 errori).' -ForegroundColor Green }
$rep=Join-Path $DATI 'MQL5\Files\ABTG_MARKETWATCH.csv'
$fresco=$false; if(Test-Path -LiteralPath $rep){ $fresco=(((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalMinutes -lt 30) }
if(-not $fresco){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (20 secondi, lo script non apre ordini):' -ForegroundColor Cyan
  Write-Host ' 1) Nel terminale BCM apri la finestra Market Watch con i simboli che vuoi provare (tasto destro > Mostra tutti non serve: conta quello che e gia visibile).' -ForegroundColor Cyan
  Write-Host ' 2) Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_MarketWatchLista su un grafico qualsiasi (lascia InpSoloMarketWatch = true).' -ForegroundColor Cyan
  Write-Host ' 3) Compare un avviso "fatto". Poi RILANCIA QUESTA STESSA RIGA.' -ForegroundColor Cyan
  return }
$TXT=Leggi $rep
$righe=@($TXT -split "`r?`n" | Where-Object { $_.Trim().Length -gt 0 })
$desk=[Environment]::GetFolderPath('Desktop'); $od=Join-Path $desk 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$stamp=(Get-Date).ToString('yyyyMMdd_HHmm')
$out=Join-Path $od ('MARKETWATCH_' + $stamp + '.txt')
$L=New-Object System.Collections.Generic.List[string]
$L.Add('SIMBOLI DEL MARKET WATCH  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '  (cartella dati: ' + $DATI + ')')
$L.Add('')
$L.Add($righe[0])
for($k=1;$k -lt $righe.Count;$k++){ $L.Add($righe[$k]) }
$L.Add('')
$L.Add('Totale simboli: ' + ($righe.Count-1))
[IO.File]::WriteAllLines($out,$L,[Text.Encoding]::UTF8)
Copy-Item -LiteralPath $rep -Destination (Join-Path $od ('MARKETWATCH_' + $stamp + '.csv')) -Force
foreach($riga1 in $L){ Write-Host $riga1 }
Write-Host ''
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
Write-Host '###   >>>   QUESTO E IL FILE DA MANDARE A CLAUDE   <<<  ###' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
