# MARCATORE_CONTROLLA_SPEC_JP225_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_SpecSimbolo in MQL5\Scripts\ABTG). Legge dal terminale FTMO le specifiche di JP225.cash e le confronta con i set ZoeNikkey/FTMO. Non tocca ordini, posizioni, EA e non chiude il terminale.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' (se il terminale e un altro imposta FTMO_DATI)') -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='ca000dc0112f0d2cd1034b859c1cef243a28134e'; $SHA='77375F218F6149977262BBBB6D1E18B178F3F2B6AE0BA65967856B0534719EB7'
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
$dst=Join-Path $DATI 'MQL5\Scripts\ABTG\ABTG_SpecSimbolo.mq5'
$ex5=[IO.Path]::ChangeExtension($dst,'.ex5')
$serve=$true; if((Test-Path -LiteralPath $dst) -and (Test-Path -LiteralPath $ex5)){ if((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHA){ $serve=$false } }
if($serve){
  $tmp=Join-Path $env:TEMP 'ABTG_SpecSimbolo.mq5'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_SpecSimbolo.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $SHA){ Write-Host ('MI FERMO: SHA256 diverso: ' + $H) -ForegroundColor Red; return }
  New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; Copy-Item -LiteralPath $tmp -Destination $dst -Force
  $of=Join-Path $DATI 'origin.txt'; $INST=$null; if(Test-Path -LiteralPath $of){ $INST=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\') }
  $MEE=$(if($INST){ Join-Path $INST 'metaeditor64.exe' }else{ '' })
  if(-not $MEE -or -not (Test-Path -LiteralPath $MEE)){ Write-Host 'Script copiato ma non trovo MetaEditor: aprilo, compila ABTG_SpecSimbolo (F7) e rilancia la riga.' -ForegroundColor Yellow; return }
  $lg=Join-Path $env:TEMP 'ABTG_SpecSimbolo.log'; Remove-Item -LiteralPath $lg -Force -ErrorAction SilentlyContinue
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $tx=''; if(Test-Path -LiteralPath $lg){ $tx=Leggi $lg }; $m=[regex]::Match($tx,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*')
  if(-not ((Test-Path -LiteralPath $ex5) -and $m.Success -and $m.Groups[1].Value -eq '0')){ Write-Host ('LO SCRIPT NON COMPILA: ' + $tx) -ForegroundColor Red; return }
  Write-Host 'Script installato e compilato (0 errori).' -ForegroundColor Green }
$SYM=$env:SPEC_SIMBOLO; if(-not $SYM){ $SYM='JP225.cash' }
$rep=Join-Path $DATI ('MQL5\Files\ABTG_SPEC_' + $SYM + '.txt')
$fresco=$false; if(Test-Path -LiteralPath $rep){ $fresco=(((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalMinutes -lt 30) }
if(-not $fresco){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (20 secondi, lo script non tocca niente):' -ForegroundColor Cyan
  Write-Host ' 1) In MT5: Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_SpecSimbolo su un grafico qualsiasi (Input: simbolo JP225.cash).' -ForegroundColor Cyan
  Write-Host ' 2) Compare un avviso "fatto". Poi RILANCIA QUESTA STESSA RIGA: stampa il referto e il confronto con i set.' -ForegroundColor Cyan
  return }
Dire ('SPECIFICHE ' + $SYM + '  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) Cyan
$T=(Leggi $rep); foreach($l in ($T -split "`r?`n")){ if($l.Trim().Length -gt 0){ Dire $l Gray } }
if($T -match 'SIMBOLO NON TROVATO'){ Dire 'Simbolo non trovato: guarda i simili sopra e rilancia con $env:SPEC_SIMBOLO=<nome esatto>.' Red }
else {
  Dire '' White; Dire '=== CONFRONTO CON I SET ZoeNikkey/FTMO ===' Cyan
  $pt=[double]([regex]::Match($T,'point ([\d\.]+)').Groups[1].Value -replace ',','.'); $ts=[regex]::Match($T,'tick_size ([\d\.]+)').Groups[1].Value
  $vmax=[double]([regex]::Match($T,'volume min/step/max: [\d\.]+ / [\d\.]+ / ([\d\.]+)').Groups[1].Value)
  $sl=[int][regex]::Match($T,'stops_level (\d+)').Groups[1].Value
  $vp=[regex]::Match($T,'1 punto per 1 lotto[^:]*: ([\d\.\-]+)').Groups[1].Value
  Dire ('  point ' + $pt + '   tick_size ' + $ts + '   stops_level ' + $sl + '   volume max ' + $vmax + '   valore 1 punto/lotto ' + $vp) White
  Dire ('  hard SL dei set = 60000 punti = ' + (60000*$pt) + ' in prezzo (stop virtuale 40000 punti = ' + (40000*$pt) + ')') White
  if($sl -gt 0 -and $sl -gt 40000){ Dire '  ATTENZIONE: stops_level piu alto dello stop del set' Red }
  if($vmax -gt 0 -and $vmax -lt 24.4){ Dire ('  ATTENZIONE: volume max ' + $vmax + ' < StartLots ALTO 24,4 (il lotto vero e 0,4-1,0 x StartLots, ma controlla)') Yellow }
  $ven=[regex]::Match($T,'\n\s*ven:([^\r\n]*)').Groups[1].Value.Trim()
  Dire ('  sessione del venerdi (ora server): ' + $ven + '   | i set chiudono alle 21:30 FTMO (FridayEnd) con ordini fermi da KillOpen') White
  Dire '  Il confronto del VALORE per punto con il tester BCM (225JPY) va fatto da me con questo file: allegalo.' Yellow
}
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_SPEC_' + $SYM + '_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
