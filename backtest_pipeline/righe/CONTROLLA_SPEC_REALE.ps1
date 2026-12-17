# MARCATORE_CONTROLLA_SPEC_REALE_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_SpecMulti in MQL5\Scripts\ABTG). Legge da un terminale BCM (demo o reale: lo script non fa trading) le specifiche dei simboli degli EA scelti per il conto reale e le confronta con quelle dei test (XAUUSD, USDJPY, U30USD). Non tocca ordini, posizioni, EA e non chiude il terminale.
$ErrorActionPreference='Continue'
$DATI=$env:BCM_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\215D85D767A1C39E22D242C8114BF9F5' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' (imposta BCM_DATI con la cartella dati del terminale BCM che vuoi leggere: File > Apri cartella dati)') -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='455f25839f3a682a7476e2bb3917b7ea9cbc60f9'; $SHA='0111DBFDACD4F3255A268D285D9EF9D72FCA9803CD0837E3AC842E182FFFFE58'
$RIS=New-Object System.Collections.Generic.List[string]
function Dire($msg,$col){ $script:RIS.Add($msg); Write-Host $msg -ForegroundColor $col }
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $by=$ms.ToArray() } finally { $fs.Dispose() }; if($by.Length -ge 2 -and $by[0] -eq 255 -and $by[1] -eq 254){ $tx=[Text.Encoding]::Unicode.GetString($by) } else { $tx=[Text.Encoding]::UTF8.GetString($by) }; return $tx.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
$dst=Join-Path $DATI 'MQL5\Scripts\ABTG\ABTG_SpecMulti.mq5'
$ex5=[IO.Path]::ChangeExtension($dst,'.ex5')
$serve=$true; if((Test-Path -LiteralPath $dst) -and (Test-Path -LiteralPath $ex5)){ if((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHA){ $serve=$false } }
if($serve){
  $tmp=Join-Path $env:TEMP 'ABTG_SpecMulti.mq5'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_SpecMulti.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $HH=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($HH -ne $SHA){ Write-Host ('MI FERMO: SHA256 diverso: ' + $HH) -ForegroundColor Red; return }
  New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; Copy-Item -LiteralPath $tmp -Destination $dst -Force
  $of=Join-Path $DATI 'origin.txt'; $INST=$null; if(Test-Path -LiteralPath $of){ $INST=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\') }
  if(-not $INST -and (Test-Path -LiteralPath (Join-Path $DATI 'metaeditor64.exe'))){ $INST=$DATI }
  $MEE=''; if($INST){ $MEE=Join-Path $INST 'metaeditor64.exe' }
  if(-not $MEE -or -not (Test-Path -LiteralPath $MEE)){ Write-Host 'Script copiato ma non trovo MetaEditor: aprilo, compila ABTG_SpecMulti (F7) e rilancia la riga.' -ForegroundColor Yellow; return }
  $lg=Join-Path $env:TEMP 'ABTG_SpecMulti.log'; Remove-Item -LiteralPath $lg -Force -ErrorAction SilentlyContinue
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $lgt=''; if(Test-Path -LiteralPath $lg){ $lgt=Leggi $lg }; $mm=[regex]::Match($lgt,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*')
  if(-not ((Test-Path -LiteralPath $ex5) -and $mm.Success -and $mm.Groups[1].Value -eq '0')){ Write-Host ('LO SCRIPT NON COMPILA: ' + $lgt) -ForegroundColor Red; return }
  Write-Host 'Script installato e compilato (0 errori).' -ForegroundColor Green }
$rep=Join-Path $DATI 'MQL5\Files\ABTG_SPECMULTI.txt'
$fresco=$false; if(Test-Path -LiteralPath $rep){ $fresco=(((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalMinutes -lt 30) }
if(-not $fresco){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (20 secondi, lo script non apre ordini):' -ForegroundColor Cyan
  Write-Host ' 1) In MT5 (il terminale BCM collegato al conto, demo o reale): Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_SpecMulti su un grafico qualsiasi (lascia la lista dei simboli com e).' -ForegroundColor Cyan
  Write-Host ' 2) Meglio con il mercato aperto (lun-ven): a mercato chiuso prezzo, margine e valore per punto non si leggono.' -ForegroundColor Cyan
  Write-Host ' 3) Compare un avviso "fatto". Poi RILANCIA QUESTA STESSA RIGA.' -ForegroundColor Cyan
  return }
$TXT=Leggi $rep
$righe=@($TXT -split "`r?`n" | Where-Object { $_.Trim().Length -gt 0 })
Dire ('SPECIFICHE BCM  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) Cyan
$conto=@{}; foreach($rr in $righe){ if($rr.StartsWith('CONTO=')){ foreach($kv in ($rr -split ';')){ $p=$kv -split '=',2; if($p.Count -eq 2){ $conto[$p[0]]=$p[1] } } } }
Dire ('Conto ' + $conto['CONTO'] + '  server ' + $conto['SERVER'] + '  valuta ' + $conto['VALUTA'] + '  leva 1:' + $conto['LEVA'] + '  saldo ' + $conto['SALDO'] + '  ora server ' + $conto['ORASERVER']) White
if($conto['CONTO'] -eq '10105439'){ Dire '  NB: questo e il conto REALE: lo script ha solo letto le specifiche.' Yellow }
$SP=@{}
foreach($rr in $righe){ if($rr.StartsWith('SYM=')){ $d=@{}; foreach($kv in ($rr -split ';')){ $p=$kv -split '=',2; if($p.Count -eq 2){ $d[$p[0]]=$p[1] } }; $SP[$d['SYM']]=$d } }
function N($v){ $o=0.0; if($v -and $v -ne 'NA' -and [double]::TryParse(($v -replace ',','.'),[Globalization.NumberStyles]::Float,[Globalization.CultureInfo]::InvariantCulture,[ref]$o)){ return $o } ; return 0.0 }
$saldo=N $conto['SALDO']; $cap=1409.28
Dire '' White
foreach($k in @($SP.Keys | Sort-Object)){
  $d=$SP[$k]
  if($d['TROVATO'] -eq '0'){ Dire ('[' + $k + '] NON TROVATO sul server. Simili: ' + $d['SIMILI']) Red; continue }
  Dire ('[' + $k + '] ' + $d['DESC'] + '   percorso ' + $d['PATH']) Cyan
  Dire ('   contratto ' + $d['CONTRATTO'] + '   point ' + $d['POINT'] + '   tick_size ' + $d['TICKSIZE'] + '   tick_value ' + $d['TICKVALUE'] + '   digits ' + $d['DIGITS']) White
  Dire ('   volume min/step/max ' + $d['VMIN'] + ' / ' + $d['VSTEP'] + ' / ' + $d['VMAX'] + '   stops_level ' + $d['STOPS'] + '   freeze ' + $d['FREEZE'] + '   trade_mode ' + $d['TRADEMODE']) White
  Dire ('   bid/ask ' + $d['BID'] + ' / ' + $d['ASK'] + '   spread ' + $d['SPREAD'] + ' punti') White
  Dire ('   VALORE di 1.00 di prezzo per 1 lotto (valuta conto): ' + $d['VAL1PREZZO'] + '   margine 1 lotto ' + $d['MARGINE1LOTTO'] + '   margine lotto minimo ' + $d['MARGINEVMIN']) White
  Dire ('   swap modo ' + $d['SWAPMODE'] + ' (1=punti)  long ' + $d['SWAPLONG'] + '  short ' + $d['SWAPSHORT'] + '  giorno triplo ' + $d['SWAP3']) White
  Dire ('   sessioni: ' + $d['SESSIONI']) Gray
}
Dire '' White; Dire '=== CONFRONTO CON I TEST (conto 80.000, lotti scalati su 1.409,28) ===' Cyan
$KS=$cap/80000
$d=$SP['XAUUSD']
if($d -and $d['TROVATO'] -eq '1'){
  $ct=N $d['CONTRATTO']; $vm=N $d['VMIN']
  Dire ('XAUUSD: contratto ' + $ct + ' (atteso 100)   lotto minimo ' + $vm + ' (atteso 0,01)   passo ' + $d['VSTEP'] + '   stops_level ' + $d['STOPS']) White
  if($ct -ne 100){ Dire '  ATTENZIONE: contratto XAUUSD diverso da 100: i lotti dei test non corrispondono' Red }
  $mg=N $d['MARGINEVMIN']; if($mg -gt 0){ Dire ('  margine per 0,01 lotti: ' + $mg + '   (14 set oro al minimo tutti aperti insieme: circa ' + [math]::Round(14*$mg) + ' = ' + [math]::Round(100*14*$mg/$cap,0) + '% di ' + $cap + ')') White }
}
$d=$SP['USDJPY']
if($d -and $d['TROVATO'] -eq '1'){
  $ct=N $d['CONTRATTO']; $vm=N $d['VMIN']
  Dire ('USDJPY: contratto ' + $ct + ' (atteso 100000)   lotto minimo ' + $vm + '   passo ' + $d['VSTEP'] + '   YenZoe MEDIO su 1.409 EUR ~ 0,07 lotti (ok se il passo e 0,01)') White
  if($ct -ne 100000){ Dire '  ATTENZIONE: contratto USDJPY diverso da 100000' Red }
}
$d=$SP['U30USD']
if($d -and $d['TROVATO'] -eq '1'){
  $ct=N $d['CONTRATTO']; $vm=N $d['VMIN']; $va=N $d['VAL1PREZZO']
  Dire ('U30USD (Dow, DowCla): contratto ' + $ct + '   lotto minimo ' + $vm + '   passo ' + $d['VSTEP'] + '   tick_size ' + $d['TICKSIZE'] + '   stops_level ' + $d['STOPS']) White
  Dire ('  Nei test (clone con contratto 1) 1 lotto = circa 0,9 EUR per 1,00 di prezzo (1 USD). Qui: ' + $d['VAL1PREZZO'] + ' ' + $conto['VALUTA'] + ' per 1,00 di prezzo per 1 lotto.') White
  if($ct -gt 0){
    $f=1.0; if($va -gt 0){ $f=[math]::Round($va/0.9,2) }
    $lotProv=[math]::Round(3.2*$KS,3)
    $lotEq=[math]::Round($lotProv/$f,4)
    Dire ('  Fattore di rischio rispetto ai test (valore di 1,00 di prezzo per lotto: ' + $va + ' contro 0,9): x' + $f + '. DowCla MEDIO a 1.409 EUR vorrebbe ' + $lotProv + ' lotti nei test = ' + $lotEq + ' lotti su questo simbolo per lo STESSO rischio.') White
    if($vm -gt $lotEq){ Dire ('  NON ESEGUIBILE AL RISCHIO PROVATO: il lotto minimo ' + $vm + ' ha circa ' + [math]::Round($vm/$lotEq,1) + ' volte il rischio provato (DD MEDIO ~89 EUR -> ~' + [math]::Round(89*$vm/$lotEq) + ' EUR). Non includere DowCla al lotto minimo senza ricalcolare.') Red }
    else { Dire '  Lotto eseguibile (minimo <= lotto per lo stesso rischio).' Green }
  }
}
foreach($s2 in 'EURUSD','GBPUSD','NASUSD','D30EUR','USOIL'){ $d=$SP[$s2]; if($d -and $d['TROVATO'] -eq '1'){ Dire ($s2 + ': contratto ' + $d['CONTRATTO'] + '  lotto minimo ' + $d['VMIN'] + '  passo ' + $d['VSTEP'] + '  stops_level ' + $d['STOPS'] + '  margine lotto minimo ' + $d['MARGINEVMIN']) Gray } }
Dire '' White
Dire 'NON leggibile da script: commissione per lotto (guarda un trade chiuso dello storico) e come Gold Reaper / MaxBotOro arrotondano il lotto quando il calcolo del rischio da meno del minimo: va visto aprendo un trade demo o dagli Input dell EA.' Yellow
Dire 'Il giudizio lo faccio io da questo file: allegalo.' Yellow
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('BCM_SPEC_REALE_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value (@($RIS) + @("") + @("--- GREZZO ---") + @($righe)) -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
