# MARCATORE_CONTROLLA_SPEC_GER40_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_SpecSimbolo in MQL5\Scripts\ABTG). Legge dal terminale FTMO le specifiche di GER40.cash (DAX 40 CFD) e le confronta con i set DaxA FTMO. Non tocca ordini, posizioni, EA e non chiude il terminale.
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
$SYM=$env:SPEC_SIMBOLO; if(-not $SYM){ $SYM='GER40.cash' }
$rep=Join-Path $DATI ('MQL5\Files\ABTG_SPEC_' + $SYM + '.txt')
$fresco=$false; if(Test-Path -LiteralPath $rep){ $fresco=(((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalMinutes -lt 30) }
if(-not $fresco){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (20 secondi, lo script non tocca niente):' -ForegroundColor Cyan
  Write-Host ' 1) In MT5: Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_SpecSimbolo su un grafico qualsiasi (Input: simbolo GER40.cash).' -ForegroundColor Cyan
  Write-Host ' 2) Compare un avviso "fatto". Poi RILANCIA QUESTA STESSA RIGA: stampa il referto e il confronto con i set.' -ForegroundColor Cyan
  return }
Dire ('SPECIFICHE ' + $SYM + '  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) Cyan
$T=(Leggi $rep); foreach($l in ($T -split "`r?`n")){ if($l.Trim().Length -gt 0){ Dire $l Gray } }
if($T -match 'SIMBOLO NON TROVATO'){ Dire 'Simbolo non trovato: guarda i simili sopra e rilancia con $env:SPEC_SIMBOLO=<nome esatto>.' Red }
else {
  Dire '' White; Dire '=== CONFRONTO CON I SET DaxA / R122 (D30EUR_T, BCM) ===' Cyan
  $pt=[double]([regex]::Match($T,'point ([\d\.]+)').Groups[1].Value -replace ',','.'); $ts=[regex]::Match($T,'tick_size ([\d\.]+)').Groups[1].Value
  $ct=[regex]::Match($T,'contratto ([\d\.]+)').Groups[1].Value
  $vmin=[double]([regex]::Match($T,'volume min/step/max: ([\d\.]+)').Groups[1].Value); $vstep=[double]([regex]::Match($T,'volume min/step/max: [\d\.]+ / ([\d\.]+)').Groups[1].Value); $vmax=[double]([regex]::Match($T,'volume min/step/max: [\d\.]+ / [\d\.]+ / ([\d\.]+)').Groups[1].Value)
  $sl=[int][regex]::Match($T,'stops_level (\d+)').Groups[1].Value
  $vp=[regex]::Match($T,'1 punto per 1 lotto[^:]*: ([\d\.\-]+)').Groups[1].Value
  $bid=0.0; $ask=0.0; $mb=[regex]::Match($T,'bid/ask: ([\d\.]+) / ([\d\.]+)'); if($mb.Success){ $bid=[double]$mb.Groups[1].Value; $ask=[double]$mb.Groups[2].Value }
  Dire ('  contratto ' + $ct + '   point ' + $pt + '   tick_size ' + $ts + '   stops_level ' + $sl + '   volume min/step/max ' + $vmin + ' / ' + $vstep + ' / ' + $vmax + '   valore di 1 punto-prezzo per 1 lotto ' + $vp) White
  Dire '  Riferimento tester BCM D30EUR_T: 1 lotto = circa 1 EUR per punto-indice, lotto minimo 0,1. Il lotto vero dei set e circa 1,22-1,25 x StartLots (R122): MEDIO 3,2 = circa 4 lotti.' Gray
  Dire '  Se il valore di 1 punto per 1 lotto qui sotto e circa 1 EUR i lotti dei set DaxA FTMO sono quelli provati; se e 10 (o 0,1) NON caricare e dimmelo: errore gia visto con DowCla e JP225.' Yellow
  if($vmin -gt 0 -and $vmin -gt 1.6){ Dire ('  ATTENZIONE: lotto minimo ' + $vmin + ' sopra StartLots PROP 1,6') Red }
  if($vmax -gt 0 -and $vmax -lt 6.6){ Dire ('  ATTENZIONE: volume massimo ' + $vmax + ' sotto il lotto reale dell ALTO (circa 6,6)') Red }
  if($bid -le 0){ Dire '  PREZZO NON LETTO (mercato chiuso): spread e margine non letti. Rilancia lo script durante la sessione del DAX (09:00-17:30 ora italiana almeno).' Yellow }
  else { Dire ('  prezzo ' + $bid + ' / ' + $ask + '   spread istantaneo ' + [math]::Round($ask-$bid,2) + ' punti-indice (UN solo istante; nel tester D30EUR_T lo spread e fisso)') White }
  foreach($g in 'lun','mar','mer','gio','ven'){
    $rs=[regex]::Match($T,'\n\s*'+$g+':([^\r\n]*)').Groups[1].Value.Trim(); $ap=''
    $mm=[regex]::Match($rs,'(\d{1,2}):(\d{2})'); if($mm.Success){ $ap=[int]$mm.Groups[1].Value*60+[int]$mm.Groups[2].Value }
    $nota=''; if($ap -ne ''){ if($ap -gt 540){ $nota='   <-- APRE DOPO LE 09:00 SERVER (=08:00 italiane): il set DaxA entra dalle 09:00 server, la finestra 09:00-10:30 sarebbe tagliata' } }
    Dire ('  sessione ' + $g + ' (ora server FTMO = ora italiana + 1): ' + $rs + $nota) White }
  Dire '  Il set DaxA FTMO ha le finestre ORIGINALI 09:00-10:30 server = 08:00-09:30 italiane (R121-R122): se la sessione apre alle 09:00 italiane (10:00 server) il primo ora e mezza va perso e il test non vale.' Yellow
  Dire '  La commissione non si legge da script: confermala su un trade chiuso. Il giudizio lo faccio io da questo file: allegalo.' Yellow
}
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_SPEC_' + $SYM + '_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
