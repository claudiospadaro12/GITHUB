# MARCATORE_CONTROLLA_SPREAD_AAPL_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_SpreadLog in MQL5\Scripts\ABTG). Campiona lo spread di AAPL (bid/ask) durante la sessione sul terminale FTMO e lo confronta con gli scenari di R105 (set AAPP07: spread proporzionale 0,05% e 0,10% del prezzo). Non tocca ordini, posizioni, EA e non chiude il terminale.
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
$SYM=$env:SPEC_SIMBOLO; if(-not $SYM){ $SYM='AAPL' }
$rep=Join-Path $DATI ('MQL5\Files\ABTG_SPREADLOG_' + $SYM + '.txt')
$pronto=$false; $testo=''
$rt=Join-Path $DATI 'MQL5\Files\ABTG_SPREADLOG_TSLA.txt'
if(($SYM -ne 'TSLA') -and (-not (Test-Path -LiteralPath $rep)) -and (Test-Path -LiteralPath $rt)){ if(((Get-Date)-(Get-Item -LiteralPath $rt).LastWriteTime).TotalHours -lt 6){ Write-Host 'ATTENZIONE: trovo un campionamento TSLA recente ma nessuno di AAPL: probabilmente hai lasciato TSLA negli Input dello script. Ritrascinalo sul grafico e scrivi AAPL.' -ForegroundColor Red } }
if(Test-Path -LiteralPath $rep){ $eta=((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalHours; $testo=Leggi $rep; $mn=[regex]::Match($testo,'INSESSIONE n=(\d+)'); if($eta -lt 12 -and $mn.Success -and [int]$mn.Groups[1].Value -ge 60){ $pronto=$true } }
if(-not $pronto){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (lo script non tocca niente, solo legge bid e ask):' -ForegroundColor Cyan
  Write-Host ' 1) In MT5: Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_SpreadLog su un grafico qualsiasi (Input: CAMBIA il simbolo da TSLA ad AAPL, minuti 300, passo 5).' -ForegroundColor Cyan
  Write-Host ' 2) Avvialo DURANTE la sessione di AAPL: lun-ven 16:35-23:00 ora server (15:35-22:00 italiane). Meglio dalle 16:40 server e lascialo girare fino alle 21:40: cosi vede apertura, meta giornata e chiusura.' -ForegroundColor Cyan
  Write-Host ' 3) Non cambiare periodo e non chiudere quel grafico (lo script si fermerebbe). Scrive il riepilogo ogni 5 minuti: puoi rilanciare questa riga anche mentre gira, dopo almeno 10 minuti di campioni.' -ForegroundColor Cyan
  Write-Host ' 4) Alla fine compare un avviso "fatto": rilancia questa stessa riga per il confronto finale.' -ForegroundColor Cyan
  return }
Dire ('SPREAD ' + $SYM + '  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) Cyan
foreach($riga in ($testo -split "`r?`n")){ if($riga.Trim().Length -gt 0){ Dire $riga Gray } }
$mi=[regex]::Match($testo,'INSESSIONE n=(\d+) med_pts=([\d\.]+) med_pct=([\d\.]+) p90_pts=([\d\.]+) p90_pct=([\d\.]+) max_pts=([\d\.]+)')
if($mi.Success){
  $nn=[int]$mi.Groups[1].Value; $mp=[double]$mi.Groups[2].Value; $mc=[double]$mi.Groups[3].Value; $p9=[double]$mi.Groups[4].Value; $p9c=[double]$mi.Groups[5].Value
  Dire '' White; Dire '=== CONFRONTO CON R105 (AAPP07, spread proporzionale al prezzo) ===' Cyan
  Dire ('  In sessione (16:35-22:50 server), ' + $nn + ' campioni: spread MEDIANO ' + $mp + ' punti = ' + $mc + '% del prezzo; 90 percentile ' + $p9 + ' punti = ' + $p9c + '%') White
  Dire '  R105 a 0,05%: 199 op, PF 1,37, +470 (circa 2,4 USD e 0,079% del prezzo per operazione). A 0,10%: 205 op, PF 1,07, +96 (circa 0,016% per operazione). Blocchi a 0,10%: 0,92 / 1,03 / 1,22.' Gray
  Dire '  Stima per interpolazione lineare fra i due scenari (NON una misura): guadagno per operazione a spread S = 0,079% - (S - 0,05%) x 1,26, zero a circa 0,113%.' Gray
  foreach($e in @(@('spread MEDIANO',$mc),@('spread al 90 percentile',$p9c))){
    $g=0.079-($e[1]-0.05)*1.26
    $col='Green'; if($g -le 0){ $col='Red' } elseif($g -lt 0.04){ $col='Yellow' }
    Dire ('  Con ' + $e[0] + ' (' + $e[1] + '%): guadagno stimato ' + [math]::Round($g,3) + '% per operazione (' + [math]::Round(100*$g/0.079) + '% del valore a 0,05%)') $col }
  if($mc -le 0.05){ Dire '  Spread mediano entro lo scenario 0,05% di R105.' Green }
  elseif($mc -le 0.10){ Dire '  Spread mediano fra gli scenari 0,05% e 0,10% di R105.' Yellow }
  else { Dire '  ATTENZIONE: spread mediano oltre lo 0,10%, oltre lo scenario peggiore di R105 (PF 1,07): il margine dell edge e finito.' Red }
  Dire '  Lo spread non e tutto: in R105 anche 0,1% di slippage extra per lato portava il PF a 0,63. Lo slippage sugli stop su FTMO si misura solo con operazioni reali.' Yellow
}
Dire '  Restano da leggere a mano: commissione su un trade chiuso, prezzo/margine con lo script SpecSimbolo in sessione e, se AAPP07 verra caricato, volume del primo ordine.' Yellow
Dire '  Il giudizio finale lo faccio io da questo file: allegalo.' Yellow
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_SPREAD_' + $SYM + '_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
