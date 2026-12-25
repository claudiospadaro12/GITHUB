# MARCATORE_CONTROLLA_SPEC_AAPL_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_SpecSimbolo in MQL5\Scripts\ABTG). Legge dal terminale FTMO le specifiche di AAPL (azione Apple CFD) e le confronta con i cloni di prova AAPLS5_T / AAPLS10_T usati in R104-R105 (set AAPP07: spread proporzionale 0,05% e 0,10%, 1 lotto = 1 azione, volume massimo 10000, stops level 0). Non tocca ordini, posizioni, EA e non chiude il terminale.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' (se il terminale e un altro imposta FTMO_DATI)') -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='ca1f173620057770c547cbe0acb684f40aad15be'; $SHA='77375F218F6149977262BBBB6D1E18B178F3F2B6AE0BA65967856B0534719EB7'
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
$SYM=$env:SPEC_SIMBOLO; if(-not $SYM){ $SYM='AAPL' }
$rep=Join-Path $DATI ('MQL5\Files\ABTG_SPEC_' + $SYM + '.txt')
$fresco=$false; if(Test-Path -LiteralPath $rep){ $fresco=(((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalMinutes -lt 30) }
if(-not $fresco){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (20 secondi, lo script non tocca niente):' -ForegroundColor Cyan
  Write-Host ' 1) In MT5: Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_SpecSimbolo su un grafico qualsiasi (Input: simbolo AAPL; se non lo trova cerca i simili e li scrive nel referto).' -ForegroundColor Cyan
  Write-Host ' 2) Fallo durante la sessione di AAPL (di solito lun-ven 16:35-23:00 ora server FTMO = 15:35-22:00 italiane, da confermare dal referto): fuori orario il prezzo e 0 e margine/valore per punto non si leggono.' -ForegroundColor Cyan
  Write-Host ' 3) Compare un avviso "fatto". Poi RILANCIA QUESTA STESSA RIGA: stampa il referto e il confronto con i set.' -ForegroundColor Cyan
  return }
Dire ('SPECIFICHE ' + $SYM + '  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) Cyan
$REFERTO=(Leggi $rep); foreach($l in ($REFERTO -split "`r?`n")){ if($l.Trim().Length -gt 0){ Dire $l Gray } }
if($REFERTO -match 'SIMBOLO NON TROVATO'){ Dire 'Simbolo non trovato: guarda i simili sopra e rilancia con $env:SPEC_SIMBOLO=<nome esatto>.' Red }
else {
  Dire '' White; Dire '=== CONFRONTO CON I CLONI DI PROVA AAPLS5_T / AAPLS10_T (R104-R105) ===' Cyan
  $ct=[regex]::Match($REFERTO,'contratto ([\d\.]+)').Groups[1].Value; $ts=[regex]::Match($REFERTO,'tick_size ([\d\.]+)').Groups[1].Value
  $vmin=[regex]::Match($REFERTO,'volume min/step/max: ([\d\.]+)').Groups[1].Value; $vstep=[regex]::Match($REFERTO,'volume min/step/max: [\d\.]+ / ([\d\.]+)').Groups[1].Value; $vmax=[regex]::Match($REFERTO,'volume min/step/max: [\d\.]+ / [\d\.]+ / ([\d\.]+)').Groups[1].Value
  $sl=[regex]::Match($REFERTO,'stops_level (\d+)').Groups[1].Value; $pt=[double]([regex]::Match($REFERTO,'point ([\d\.]+)').Groups[1].Value)
  $bid=0.0; $ask=0.0; $mb=[regex]::Match($REFERTO,'bid/ask: ([\d\.]+) / ([\d\.]+)'); if($mb.Success){ $bid=[double]$mb.Groups[1].Value; $ask=[double]$mb.Groups[2].Value }
  $vp=0.0; $mv=[regex]::Match($REFERTO,'1 punto per 1 lotto[^:]*: ([\d\.\-]+)'); if($mv.Success){ $vp=[double]$mv.Groups[1].Value }
  $mg=0.0; $mm=[regex]::Match($REFERTO,'margine per 1 lotto: ([\d\.]+)'); if($mm.Success){ $mg=[double]$mm.Groups[1].Value }
  $swl=0.0; $sws=0.0; $ms=[regex]::Match($REFERTO,'\nswap:[^\r\n]*long ([\-\d\.]+)\s+short ([\-\d\.]+)'); if($ms.Success){ $swl=[double]$ms.Groups[1].Value; $sws=[double]$ms.Groups[2].Value }
  Dire ('  contratto ' + $ct + ' (prova: 1 lotto = 1 azione)   tick_size ' + $ts + '   volume min/step/max ' + $vmin + ' / ' + $vstep + ' / ' + $vmax + ' (prova 1 / 1 / 10000)   stops_level ' + $sl + ' (prova 0)') White
  if($ct -and [double]$ct -ne 1){ Dire '  ATTENZIONE: contratto diverso da 1: il numero di azioni dei set non corrisponde al rischio provato' Red }
  if($vmax -and [double]$vmax -lt 100){ Dire ('  ATTENZIONE: volume massimo ' + $vmax + ' azioni: il set di prova usava in media 33-36 azioni (picchi piu alti)') Red }
  if($vstep -and [double]$vstep -ne 1){ Dire ('  ATTENZIONE: passo volume ' + $vstep + ' diverso da 1 azione') Yellow }
  if($sl -and [int]$sl -gt 0){ Dire ('  ATTENZIONE: stops_level ' + $sl + ' > 0: gli stop del set (20000 punti) vanno bene, ma verifica il passo del trailing') Yellow }
  if($bid -le 0 -or $vp -eq 0 -or $mg -eq 0){ Dire '  PREZZO/VALORE PER PUNTO/MARGINE NON LETTI (mercato chiuso): rilancia lo script durante la sessione di AAPL e poi questa riga.' Yellow }
  else {
    $nozLotto=$bid*($vp/$pt)
    $sprPct=100*($ask-$bid)/$bid
    Dire ('  prezzo ' + $bid + ' / ' + $ask + '   valore di 1 punto per 1 azione ' + $vp + '   nozionale di 1 azione (valuta conto) ' + [math]::Round($nozLotto,2) + '   margine di 1 azione ' + $mg + '   = ' + [math]::Round(100*$mg/$nozLotto,1) + '% del nozionale') White
    Dire ('  SPREAD ISTANTANEO ' + [math]::Round($sprPct,3) + '% del prezzo (test R105: 0,05% = PF 1,37 e 0,10% = PF 0,92 / 1,03 / 1,22 per blocco). UN solo istante, non basta: lo spread vero si campiona per ore (ABTG_SpreadLog).') White
    if($sprPct -gt 0.10){ Dire '  ATTENZIONE: spread istantaneo sopra lo 0,10%: oltre lo scenario peggiore di R105' Red }
    elseif($sprPct -gt 0.05){ Dire '  Spread fra lo scenario 0,05% e lo 0,10% di R105.' Yellow }
    foreach($az in 33,100){ $m1=$az*$mg; Dire ('  margine di ' + $az + ' azioni: ' + [math]::Round($m1) + ' (' + [math]::Round(100*$m1/80000,1) + '% di 80.000); nozionale ' + [math]::Round($az*$nozLotto) + ' (' + [math]::Round(100*$az*$nozLotto/80000,1) + '%)') Gray }
    Dire ('  SWAP: long ' + $swl + ' punti, short ' + $sws + ' punti = ' + [math]::Round($swl*$vp,3) + ' / ' + [math]::Round($sws*$vp,3) + ' valuta conto per azione per notte (' + [math]::Round(100*$swl*$pt*365/$bid,1) + '% / ' + [math]::Round(100*$sws*$pt*365/$bid,1) + '% annuo del prezzo, venerdi x3). AAPP07 tiene posizioni di ore: lo swap conta solo se resta aperta la notte.') White
  }
  $sw=[regex]::Match($REFERTO,'\nswap:[^\r\n]*').Value.Trim(); Dire ('  ' + $sw + '   (per AAPL non ancora letto)') White
  foreach($g in 'lun','mar','mer','gio','ven','sab','dom'){ $rs=[regex]::Match($REFERTO,'\n\s*'+$g+':([^\r\n]*)').Groups[1].Value.Trim(); Dire ('  sessione ' + $g + ' (ora server): ' + $rs) White }
  Dire '  Il set AAPP07 ha le finestre lun-ven 16:30-22:45 (ora FTMO NY+7 = 09:30-15:45 NY): se la sessione di AAPL parte alle 16:35 gli ordini delle 16:30-16:35 non esistono, e se finisce alle 23:00 la chiusura delle 22:45 e dentro la sessione.' Gray
  Dire '  Commissione: non si legge da script (su TSLA era 0,002% del nozionale per lato); confermala su un trade chiuso.' Yellow
  Dire '  Il confronto con AAPLS5_T/AAPLS10_T (Dukascopy) e il giudizio li faccio io da questo file: allegalo.' Yellow
}
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_SPEC_' + $SYM + '_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
