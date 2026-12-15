# MARCATORE_CONTROLLA_SPREAD_TSLA_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_SpreadLog in MQL5\Scripts\ABTG). Campiona lo spread di TSLA (bid/ask) durante la sessione sul terminale FTMO e lo confronta con i 13 punti fissi usati nei test R65-R68. Non tocca ordini, posizioni, EA e non chiude il terminale.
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
$SYM=$env:SPEC_SIMBOLO; if(-not $SYM){ $SYM='TSLA' }
$rep=Join-Path $DATI ('MQL5\Files\ABTG_SPREADLOG_' + $SYM + '.txt')
$pronto=$false; $testo=''
if(Test-Path -LiteralPath $rep){ $eta=((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalHours; $testo=Leggi $rep; $mn=[regex]::Match($testo,'INSESSIONE n=(\d+)'); if($eta -lt 12 -and $mn.Success -and [int]$mn.Groups[1].Value -ge 60){ $pronto=$true } }
if(-not $pronto){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (lo script non tocca niente, solo legge bid e ask):' -ForegroundColor Cyan
  Write-Host ' 1) In MT5: Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_SpreadLog su un grafico qualsiasi (Input: simbolo TSLA, minuti 300, passo 5).' -ForegroundColor Cyan
  Write-Host ' 2) Avvialo DURANTE la sessione di TSLA: lun-ven 16:35-23:00 ora server (15:35-22:00 italiane). Meglio dalle 16:40 server e lascialo girare fino alle 21:40: cosi vede apertura, meta giornata e chiusura.' -ForegroundColor Cyan
  Write-Host ' 3) Non cambiare periodo e non chiudere quel grafico (lo script si fermerebbe). Scrive il riepilogo ogni 5 minuti: puoi rilanciare questa riga anche mentre gira, dopo almeno 10 minuti di campioni.' -ForegroundColor Cyan
  Write-Host ' 4) Alla fine compare un avviso "fatto": rilancia questa stessa riga per il confronto finale.' -ForegroundColor Cyan
  return }
Dire ('SPREAD ' + $SYM + '  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) Cyan
foreach($riga in ($testo -split "`r?`n")){ if($riga.Trim().Length -gt 0){ Dire $riga Gray } }
$mi=[regex]::Match($testo,'INSESSIONE n=(\d+) med_pts=([\d\.]+) med_pct=([\d\.]+) p90_pts=([\d\.]+) p90_pct=([\d\.]+) max_pts=([\d\.]+)')
if($mi.Success){
  $nn=[int]$mi.Groups[1].Value; $mp=[double]$mi.Groups[2].Value; $mc=[double]$mi.Groups[3].Value; $p9=[double]$mi.Groups[4].Value; $p9c=[double]$mi.Groups[5].Value
  Dire '' White; Dire '=== CONFRONTO CON I TEST (13 punti fissi = 0,046% del prezzo medio 2021-26) ===' Cyan
  Dire ('  In sessione (16:35-22:50 server), ' + $nn + ' campioni: spread MEDIANO ' + $mp + ' punti = ' + $mc + '% del prezzo; 90 percentile ' + $p9 + ' punti = ' + $p9c + '%') White
  Dire '  Guadagno medio per operazione nei test (gia al netto dei 13 punti): KiraTsla 0,163%, ArtuTsla 0,269%, JackTsla 0,315% del prezzo.' Gray
  foreach($e in @(@('KiraTsla',0.163),@('ArtuTsla',0.269),@('JackTsla',0.315))){
    $dm=$mc-0.046; $d9=$p9c-0.046
    $rm=$e[1]-$dm; $r9=$e[1]-$d9
    Dire ('  ' + $e[0].PadRight(9) + ' con spread mediano: ' + [math]::Round($rm,3) + '% per operazione (' + [math]::Round(100*($rm/$e[1]-1)) + '%)   con spread al 90 percentile: ' + [math]::Round($r9,3) + '% (' + [math]::Round(100*($r9/$e[1]-1)) + '%)') $(if($rm -le 0){'Red'}elseif($rm/$e[1] -lt 0.6){'Yellow'}else{'Green'}) }
  Dire '  Sono stime: il guadagno medio e un dato dei test a 1 minuto; il costo reale include anche lo slippage sugli stop, non misurato qui.' Yellow
}
Dire '  Restano da leggere a mano: commissione su un trade chiuso e volume del primo ordine.' Yellow
Dire '  Il giudizio finale lo faccio io da questo file: allegalo.' Yellow
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_SPREAD_' + $SYM + '_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
