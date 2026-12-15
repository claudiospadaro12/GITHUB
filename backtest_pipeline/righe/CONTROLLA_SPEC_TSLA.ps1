# MARCATORE_CONTROLLA_SPEC_TSLA_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_SpecSimbolo in MQL5\Scripts\ABTG). Legge dal terminale FTMO le specifiche di TSLA (azione Tesla CFD) e le confronta con il simbolo di prova TSLAD_T usato in R65-R68 (KiraTsla, ArtuTsla, JackTsla). Non tocca ordini, posizioni, EA e non chiude il terminale.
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
$SYM=$env:SPEC_SIMBOLO; if(-not $SYM){ $SYM='TSLA' }
$rep=Join-Path $DATI ('MQL5\Files\ABTG_SPEC_' + $SYM + '.txt')
$fresco=$false; if(Test-Path -LiteralPath $rep){ $fresco=(((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalMinutes -lt 30) }
if(-not $fresco){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (20 secondi, lo script non tocca niente):' -ForegroundColor Cyan
  Write-Host ' 1) In MT5: Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_SpecSimbolo su un grafico qualsiasi (Input: simbolo TSLA).' -ForegroundColor Cyan
  Write-Host ' 2) Fallo durante la sessione di TSLA (lun-ven 16:35-23:00 ora server FTMO = 15:35-22:00 italiane): fuori orario il prezzo e 0 e margine/valore per punto non si leggono.' -ForegroundColor Cyan
  Write-Host ' 3) Compare un avviso "fatto". Poi RILANCIA QUESTA STESSA RIGA: stampa il referto e il confronto con i set.' -ForegroundColor Cyan
  return }
Dire ('SPECIFICHE ' + $SYM + '  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) Cyan
$T=(Leggi $rep); foreach($l in ($T -split "`r?`n")){ if($l.Trim().Length -gt 0){ Dire $l Gray } }
if($T -match 'SIMBOLO NON TROVATO'){ Dire 'Simbolo non trovato: guarda i simili sopra e rilancia con $env:SPEC_SIMBOLO=<nome esatto>.' Red }
else {
  Dire '' White; Dire '=== CONFRONTO CON IL SIMBOLO DI PROVA TSLAD_T (R65-R68) ===' Cyan
  $ct=[regex]::Match($T,'contratto ([\d\.]+)').Groups[1].Value; $ts=[regex]::Match($T,'tick_size ([\d\.]+)').Groups[1].Value
  $vmin=[regex]::Match($T,'volume min/step/max: ([\d\.]+)').Groups[1].Value; $vstep=[regex]::Match($T,'volume min/step/max: [\d\.]+ / ([\d\.]+)').Groups[1].Value; $vmax=[regex]::Match($T,'volume min/step/max: [\d\.]+ / [\d\.]+ / ([\d\.]+)').Groups[1].Value
  $sl=[regex]::Match($T,'stops_level (\d+)').Groups[1].Value; $pt=[double]([regex]::Match($T,'point ([\d\.]+)').Groups[1].Value)
  $bid=0.0; $mb=[regex]::Match($T,'bid/ask: ([\d\.]+) / ([\d\.]+)'); if($mb.Success){ $bid=[double]$mb.Groups[1].Value }
  $vp=0.0; $mv=[regex]::Match($T,'1 punto per 1 lotto[^:]*: ([\d\.\-]+)'); if($mv.Success){ $vp=[double]$mv.Groups[1].Value }
  $mg=0.0; $mm=[regex]::Match($T,'margine per 1 lotto: ([\d\.]+)'); if($mm.Success){ $mg=[double]$mm.Groups[1].Value }
  $swl=0.0; $sws=0.0; $ms=[regex]::Match($T,'\nswap:[^\r\n]*long ([\-\d\.]+)\s+short ([\-\d\.]+)'); if($ms.Success){ $swl=[double]$ms.Groups[1].Value; $sws=[double]$ms.Groups[2].Value }
  Dire ('  contratto ' + $ct + ' (prova: 1 lotto = 1 azione)   tick_size ' + $ts + '   volume min/step/max ' + $vmin + ' / ' + $vstep + ' / ' + $vmax + ' (prova 1 / 1 / 10000)   stops_level ' + $sl + ' (prova 0)') White
  if($ct -and [double]$ct -ne 1){ Dire '  ATTENZIONE: contratto diverso da 1: le azioni dei set (MaxLots) non corrispondono al rischio provato' Red }
  if($vmax -and [double]$vmax -lt 257){ Dire ('  ATTENZIONE: volume massimo ' + $vmax + ' < 257 azioni (MaxLots ALTO di JackTsla)') Red }
  if($vstep -and [double]$vstep -ne 1){ Dire ('  ATTENZIONE: passo volume ' + $vstep + ' diverso da 1 azione') Yellow }
  if($bid -le 0 -or $vp -eq 0 -or $mg -eq 0){ Dire '  PREZZO/VALORE PER PUNTO/MARGINE NON LETTI (mercato chiuso): rilancia lo script durante la sessione 16:35-23:00 server e poi questa riga.' Yellow }
  else {
    $nozLotto=$bid*($vp/$pt)
    Dire ('  prezzo ' + $bid + '   valore di 1 punto per 1 azione ' + $vp + '   nozionale di 1 azione (valuta conto) ' + [math]::Round($nozLotto,2) + '   margine di 1 azione ' + $mg + '   = ' + [math]::Round(100*$mg/$nozLotto,1) + '% del nozionale (atteso 30%)') White
    Dire '  MARGINE PER I SET (azioni = MaxLots) su conto 80.000:' White
    $tot=@{PROP=0;MEDIO=0;ALTO=0}
    foreach($e in @(@('KiraTsla',68,136,227),@('ArtuTsla',54,107,179),@('JackTsla',77,154,257))){ $riga=$e[0].PadRight(10); $k=1; foreach($p in 'PROP','MEDIO','ALTO'){ $n=$e[$k]; $m=$n*$mg; $tot[$p]+=$m; $riga+= ('  ' + $p + ' ' + $n + ' az = margine ' + [math]::Round($m) + ' (' + [math]::Round(100*$m/80000,1) + '%)'); $k++ }; Dire ('    ' + $riga) Gray }
    Dire ('    I TRE EA insieme, margine:  PROP ' + [math]::Round($tot.PROP) + ' (' + [math]::Round(100*$tot.PROP/80000,1) + '%)   MEDIO ' + [math]::Round($tot.MEDIO) + ' (' + [math]::Round(100*$tot.MEDIO/80000,1) + '%)   ALTO ' + [math]::Round($tot.ALTO) + ' (' + [math]::Round(100*$tot.ALTO/80000,1) + '%)  -> da sommare al margine degli altri EA aperti') White
    Dire ('  SWAP: long ' + $swl + ' punti, short ' + $sws + ' punti = ' + [math]::Round($swl*$vp,3) + ' / ' + [math]::Round($sws*$vp,3) + ' valuta conto per azione per notte (' + [math]::Round(100*$swl*$pt*365/$bid,1) + '% / ' + [math]::Round(100*$sws*$pt*365/$bid,1) + '% annuo del prezzo, venerdi x3). I set chiudono ogni giorno: lo swap non dovrebbe maturare.') White
  }
  $sw=[regex]::Match($T,'\nswap:[^\r\n]*').Value.Trim(); Dire ('  ' + $sw + '   (letto il 15/12 da screenshot: long -7,96 / short -6,29 punti)') White
  foreach($g in 'lun','mar','mer','gio','ven','sab','dom'){ $rs=[regex]::Match($T,'\n\s*'+$g+':([^\r\n]*)').Groups[1].Value.Trim(); Dire ('  sessione ' + $g + ' (ora server): ' + $rs) White }
  Dire '  Atteso: lun-ven 16:35-23:00, sab/dom chiuso. I set chiudono alle 22:50 server: ultima barra utile 22:50, chiusura 10 minuti prima della fine sessione.' Gray
  Dire '  Commissione (0,002% del nozionale per lato, letta da screenshot): non si legge da script; confermala su un trade chiuso e scrivila in chat.' Yellow
  Dire '  Il confronto con TSLAD_T (Dukascopy) e il giudizio li faccio io da questo file: allegalo.' Yellow
}
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_SPEC_' + $SYM + '_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
