# MARCATORE_CONTROLLA_SPREAD_GER40_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_SpreadLog in MQL5\Scripts\ABTG). Campiona lo spread di GER40.cash (bid/ask) durante la sessione sul terminale FTMO e lo confronta con lo spread del tester D30EUR_T (criterio S4 di DaxZoe). Non tocca ordini, posizioni, EA e non chiude il terminale.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' (se il terminale e un altro imposta FTMO_DATI)') -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='06d7d7aaafc1aab54ff263da24670fcda6abf9e5'; $SHA='8BAD83C89A48A0E85F9713AE1E006A28046D477D6A6DB056D5460BD5EFCD611B'
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
$dst=Join-Path $DATI 'MQL5\Scripts\ABTG\ABTG_SpreadLog.mq5'
$ex5=[IO.Path]::ChangeExtension($dst,'.ex5')
$serve=$true; if((Test-Path -LiteralPath $dst) -and (Test-Path -LiteralPath $ex5)){ if((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHA){ $serve=$false } }
if($serve){
  $tmp=Join-Path $env:TEMP 'ABTG_SpreadLog.mq5'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_SpreadLog.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $SHA){ Write-Host ('MI FERMO: SHA256 diverso: ' + $H) -ForegroundColor Red; return }
  New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; Copy-Item -LiteralPath $tmp -Destination $dst -Force
  $of=Join-Path $DATI 'origin.txt'; $INST=$null; if(Test-Path -LiteralPath $of){ $INST=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\') }
  $MEE=$(if($INST){ Join-Path $INST 'metaeditor64.exe' }else{ '' })
  if(-not $MEE -or -not (Test-Path -LiteralPath $MEE)){ Write-Host 'Script copiato ma non trovo MetaEditor: aprilo, compila ABTG_SpreadLog (F7) e rilancia la riga.' -ForegroundColor Yellow; return }
  $lg=Join-Path $env:TEMP 'ABTG_SpreadLog.log'; Remove-Item -LiteralPath $lg -Force -ErrorAction SilentlyContinue
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $tx=''; if(Test-Path -LiteralPath $lg){ $tx=Leggi $lg }; $m=[regex]::Match($tx,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*')
  if(-not ((Test-Path -LiteralPath $ex5) -and $m.Success -and $m.Groups[1].Value -eq '0')){ Write-Host ('LO SCRIPT NON COMPILA: ' + $tx) -ForegroundColor Red; return }
  Write-Host 'Script installato e compilato (0 errori).' -ForegroundColor Green }
$SYM=$env:SPEC_SIMBOLO; if(-not $SYM){ $SYM='GER40.cash' }
$rep=Join-Path $DATI ('MQL5\Files\ABTG_SPREADLOG_' + $SYM + '.txt')
$pronto=$false; $testo=''
$rt=Join-Path $DATI 'MQL5\Files\ABTG_SPREADLOG_TSLA.txt'
if(($SYM -ne 'TSLA') -and (-not (Test-Path -LiteralPath $rep)) -and (Test-Path -LiteralPath $rt)){ if(((Get-Date)-(Get-Item -LiteralPath $rt).LastWriteTime).TotalHours -lt 6){ Write-Host 'ATTENZIONE: trovo un campionamento TSLA recente ma nessuno di GER40.cash: probabilmente hai lasciato TSLA negli Input dello script. Ritrascinalo sul grafico e scrivi GER40.cash.' -ForegroundColor Red } }
if(Test-Path -LiteralPath $rep){ $eta=((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalHours; $testo=Leggi $rep; $mn=[regex]::Match($testo,'INSESSIONE n=(\d+)'); if($eta -lt 12 -and $mn.Success -and [int]$mn.Groups[1].Value -ge 60){ $pronto=$true } }
if(-not $pronto){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (lo script non tocca niente, solo legge bid e ask):' -ForegroundColor Cyan
  Write-Host ' 1) In MT5: Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_SpreadLog su un grafico qualsiasi (Input: CAMBIA il simbolo da TSLA a GER40.cash, InpSessInizioMin 65, InpSessFineMin 1430, minuti 300, passo 5).' -ForegroundColor Cyan
  Write-Host ' 2) Avvialo DURANTE la sessione di GER40.cash: lun-gio 01:05-23:50, ven 01:05-22:50 ora server. Meglio dalle 08:50 server (07:50 italiane) con minuti 120, per vedere la finestra di DaxZoe 09:00-10:30; oggi va bene anche solo un campione di mezz ora, ma la finestra vera e quella.' -ForegroundColor Cyan
  Write-Host ' 3) Non cambiare periodo e non chiudere quel grafico (lo script si fermerebbe). Scrive il riepilogo ogni 5 minuti: puoi rilanciare questa riga anche mentre gira, dopo almeno 10 minuti di campioni.' -ForegroundColor Cyan
  Write-Host ' 4) Alla fine compare un avviso "fatto": rilancia questa stessa riga per il confronto finale.' -ForegroundColor Cyan
  return }
Dire ('SPREAD ' + $SYM + '  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) Cyan
foreach($riga in ($testo -split "`r?`n")){ if($riga.Trim().Length -gt 0){ Dire $riga Gray } }
$mi=[regex]::Match($testo,'INSESSIONE n=(\d+) med_pts=([\d\.]+) med_pct=([\d\.]+) p90_pts=([\d\.]+) p90_pct=([\d\.]+) max_pts=([\d\.]+)')
if($mi.Success){
  $nn=[int]$mi.Groups[1].Value; $mp=[double]$mi.Groups[2].Value; $p9=[double]$mi.Groups[4].Value; $mx=[double]$mi.Groups[6].Value
  $PT=0.01; $imed=[math]::Round($mp*$PT,2); $ip9=[math]::Round($p9*$PT,2); $imx=[math]::Round($mx*$PT,2)
  Dire '' White; Dire '=== SPREAD DI GER40.cash IN PUNTI-INDICE (1 punto-indice = 1 EUR per lotto) ===' Cyan
  Dire ('  Campioni in sessione: ' + $nn + '. Spread MEDIANO ' + $imed + ' punti-indice, 90 percentile ' + $ip9 + ', massimo ' + $imx + '.') White
  Dire '  Le righe FASCIA qui sopra sono a blocchi di 30 minuti in ora server: per DaxZoe contano 09:00 e 09:30 (finestra di ingresso 09:00-10:30 server = 08:00-09:30 italiane).' Gray
  Dire '  Ordine di grandezza (STIMA da R121, NON una misura): DAX_a a 1 minuto 2014-2025 guadagna in media circa 7,4 punti-indice per operazione (+526 EUR su 707 operazioni a 0,1 lotti); ogni punto di spread in piu o in meno sposta circa 0,1 EUR per operazione = circa 13% del guadagno medio. R121 con 1 punto extra: PF 1,22 su 8 anni (da 1,30).' Gray
  $TS=$env:TESTER_SPREAD_PTS
  if($TS){ $d=[math]::Round($imed-[double]$TS,2); $col='Green'; if($d -gt 1){ $col='Red' } elseif($d -gt 0.3){ $col='Yellow' }
    Dire ('  Spread del tester D30EUR_T (da te): ' + $TS + ' punti-indice. Differenza FTMO - tester = ' + $d + ' punti (criterio S4: oltre 1 punto in piu del tester il margine e finito).') $col }
  else { Dire '  Per chiudere S4 serve lo spread del clone D30EUR_T del TESTER: nel terminale BCM del PC dei backtest apri Market Watch, tasto destro, Mostra tutto, Visualizza Spread, e leggi D30EUR_T (in punti da 0,01: dividi per 100). Poi rilancia questa riga con $env:TESTER_SPREAD_PTS=''<valore in punti-indice>''.' Yellow }
}
Dire '  Restano da leggere a mano: commissione su un trade chiuso (script ABTG_TradeCheck dopo la prima chiusura) e, quando DaxZoe sara caricato, il volume del primo ordine (atteso = StartLots, nessun scaling sul prezzo noto).' Yellow
Dire '  Il giudizio finale lo faccio io da questo file: allegalo.' Yellow
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_SPREAD_' + $SYM + '_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
