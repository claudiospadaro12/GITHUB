# MARCATORE_PROVASTOP_v1
# Installa e compila ABTG_ProvaStop v1.00 (script di PROVA: piazza ordini stop da 0,01 lotti e li chiude subito) in MQL5\Scripts\ABTG del terminale FTMO e del terminale del conto REALE. NON invia ordini: partono solo quando trascini lo script su un grafico e metti InpConfirm = true. Non chiude i terminali e non tocca EA, ordini o posizioni.
$ErrorActionPreference='Continue'
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='1ac3abc92a52980fad7b982f756b909f2e1b63ae'; $SHA='148978D993D8B94FAB46D69B7DED5330BB3BF71FBE89EA47AB34FE256FA1184D'
$datiFtmo=$env:FTMO_DATI;  if(-not $datiFtmo){  $datiFtmo=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
$datiReale=$env:REALE_DATI; if(-not $datiReale){ $datiReale=Join-Path $env:APPDATA 'MetaQuotes\Terminal\E23E1504A8D02A22179395F0652B86B6' }
$conti=@( @{Nome='FTMO'; Dati=$datiFtmo}, @{Nome='REALE'; Dati=$datiReale} )
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $tx=[Text.Encoding]::Unicode.GetString($b) } else { $tx=[Text.Encoding]::UTF8.GetString($b) }; return $tx.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
$tmp=Join-Path $env:TEMP 'ABTG_ProvaStop_v100.mq5'; $scaricato=$false
function Installa($c){
  $dati=$c.Dati; $dst=Join-Path $dati 'MQL5\Scripts\ABTG\ABTG_ProvaStop.mq5'; $ex5=[IO.Path]::ChangeExtension($dst,'.ex5')
  $serve=$true; if((Test-Path -LiteralPath $dst) -and (Test-Path -LiteralPath $ex5)){ if((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHA){ $serve=$false } }
  if(-not $serve){ Write-Host ($c.Nome + ': script gia installato e compilato (v1.00).') -ForegroundColor Green; return $true }
  if(-not $script:scaricato){
    Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
    irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_ProvaStop.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
    $hash=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant()
    if($hash -ne $SHA){ Write-Host ('MI FERMO: SHA256 diverso: ' + $hash) -ForegroundColor Red; return $false }
    $script:scaricato=$true }
  New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; Copy-Item -LiteralPath $tmp -Destination $dst -Force
  $of=Join-Path $dati 'origin.txt'; $inst=$null; if(Test-Path -LiteralPath $of){ $inst=(Leggi $of); $inst=($inst -replace "[\r\n]",'').Trim().TrimEnd('\') }
  $mee=$(if($inst){ Join-Path $inst 'metaeditor64.exe' }else{ '' })
  if(-not $mee -or -not (Test-Path -LiteralPath $mee)){ Write-Host ($c.Nome + ': script copiato ma non trovo MetaEditor (origin: ' + $inst + '). Aprilo, compila ABTG_ProvaStop (F7) e rilancia la riga.') -ForegroundColor Yellow; return $false }
  $lg=Join-Path $env:TEMP ('ABTG_ProvaStop_' + $c.Nome + '.log'); Remove-Item -LiteralPath $lg -Force -ErrorAction SilentlyContinue
  [void](Start-Process -FilePath $mee -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $dati 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $log=''; if(Test-Path -LiteralPath $lg){ $log=Leggi $lg }; $m=[regex]::Match($log,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*')
  if(-not ((Test-Path -LiteralPath $ex5) -and $m.Success -and $m.Groups[1].Value -eq '0')){ Write-Host ($c.Nome + ': LO SCRIPT NON COMPILA: ' + $log) -ForegroundColor Red; return $false }
  Write-Host ($c.Nome + ': script installato e compilato (0 errori).') -ForegroundColor Green; return $true }
$ok=0
foreach($c in $conti){
  if(-not (Test-Path -LiteralPath (Join-Path $c.Dati 'MQL5'))){ Write-Host ($c.Nome + ': non trovo ' + $c.Dati + ' (imposta FTMO_DATI o REALE_DATI). SALTATO.') -ForegroundColor Red; continue }
  if(Installa $c){ $ok++ } }
Write-Host ''
if($ok -eq 0){ Write-Host 'Nessun terminale pronto.' -ForegroundColor Red; return }
Write-Host 'PRONTO. Lo script ABTG\ABTG_ProvaStop e installato. NON ha inviato nessun ordine.' -ForegroundColor Green
Write-Host 'Prima di lanciarlo nel terminale FTMO: controlla che l equity sia sopra 72.400 (soglia del Guardian) altrimenti il Guardian chiude subito le posizioni di prova; metti InpMinEquity = 72500.' -ForegroundColor Cyan
Write-Host 'Poi in ENTRAMBI i terminali: Navigatore -> Script -> trascina ABTG\ABTG_ProvaStop sul grafico XAUUSD, scheda Input, stesso InpStartGMT (un orario GMT fra 5 minuti), InpConfirm = true.' -ForegroundColor Cyan
