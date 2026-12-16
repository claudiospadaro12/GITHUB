# =====================================================================
#  MARCATORE_IMPORTA_TSLA_SPREAD_v1
#  v1 (16/12/2026): derivato da IMPORTA_TSLA_DUKA.ps1. Crea nel terminale
#  PRINCIPALE BCM tre cloni PERSONALIZZATI di TSLAD_T con spread diverso,
#  per provare nel tester i 3 EA Tesla con lo spread reale misurato su FTMO
#  il 16/12 in sessione (mediano 0,0825% del prezzo = 30 punti a 364 USD;
#  90 percentile 0,1216% = 44 punti; i test R65-R68 avevano 13 punti FISSI):
#    TSLA13_T   = spread fisso 13 punti (CONTROLLO: riproduce TSLAD_T)
#    TSLAS83_T  = spread PROPORZIONALE 0,0825% della chiusura di ogni barra
#    TSLAS122_T = spread PROPORZIONALE 0,1216% della chiusura di ogni barra
#  Proporzionale (e non fisso in punti) perche il prezzo dello storico
#  2021-2023 e molto piu basso di oggi: 30 punti fissi sarebbero 0,3-0,5% di
#  spread nel 2021 e falserebbero la prova.
#  Stessi CSV TSLA_M1_<anno>.csv (2017-2026, Dukascopy, ora NY -> BCM) gia
#  usati per TSLAD_T; template = TSLAD_T (contratto 1, tick size 0,01) e
#  volume massimo 10000 impostato dallo script (ABTG_ImportM1NY.mq5 v1.01:
#  quarto campo del lavoro = spread, input InpVolMax). TSLAD_T NON viene
#  toccato.
#  COSA FA: certifica il terminale, verifica che MT5 sia chiuso e che nel
#  profilo non ci siano EA; scarica lo script dal commit fissato e ne verifica
#  SHA256; SENZA -Esegui e una PROVA; CON -Esegui: cerca i CSV, compila,
#  avvia il terminale con uno [StartUp] che esegue SOLO lo script, attende il
#  file di fine e scrive UN txt di esito in Desktop\ABTG_RISULTATI.
#  COSA NON FA: nessun ordine, non cancella file, non tocca altri terminali.
#  ASCII PURO (PS 5.1 legge i .ps1 come ANSI).
# =====================================================================
param(
  [Parameter(Mandatory=$true)][ValidatePattern('^[0-9a-f]{40}$')][string]$Pin,
  [Parameter(Mandatory=$true)][ValidatePattern('^[0-9A-Fa-f]{64}$')][string]$ShaMq5,
  [switch]$Esegui
)

$ErrorActionPreference = 'Stop'
$INV = [Globalization.CultureInfo]::InvariantCulture
try { [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12 } catch { }

$PC_ATTESO  = 'DESKTOP-H4D7CAJ'
$PROG       = 'C:\Program Files\BCM Markets MT5 Terminal'
$CONTO      = '50503392'
$REPO_RAW   = 'https://raw.githubusercontent.com/claudiospadaro12/GITHUB'
$NOME       = 'ABTG_ImportM1NY'
$SET_AUTO   = 'ABTG_ImportTSLASpread_AUTO.set'
$TIMEOUT_MIN = 240
$F_FINE      = 'ABTG_IMPORT_FINE.txt'
$F_PROGRESSO = 'ABTG_IMPORT_PROGRESSO.txt'

function Leggi-Testo($path) {
  $fs = [IO.File]::Open($path, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite)
  try {
    $b = New-Object byte[] $fs.Length
    $letti = 0
    while($letti -lt $b.Length){
      $q = $fs.Read($b, $letti, $b.Length - $letti)
      if($q -le 0){ break }
      $letti += $q
    }
  } finally { $fs.Close() }
  if($b.Count -lt 2){ return '' }
  if($b[0] -eq 0xFF -and $b[1] -eq 0xFE){ return [Text.Encoding]::Unicode.GetString($b) }
  $zeri = 0
  $n = [math]::Min(400, $b.Count)
  for($i = 1; $i -lt $n; $i += 2){ if($b[$i] -eq 0){ $zeri++ } }
  if($zeri -gt ($n / 4)){ return [Text.Encoding]::Unicode.GetString($b) }
  return [Text.Encoding]::UTF8.GetString($b)
}

function Muori($msg) {
  Write-Host ''
  Write-Host '=====================================================================' -ForegroundColor Red
  Write-Host ('FERMO: ' + $msg) -ForegroundColor Red
  Write-Host 'NIENTE E STATO AVVIATO. Nessun ordine, nessun processo toccato.' -ForegroundColor Red
  Write-Host 'STATO: FERMO'
  Write-Host '=====================================================================' -ForegroundColor Red
  exit 1
}

Write-Host '====================================================================='
Write-Host ' IMPORT TSLA SPREAD (TSLA13_T, TSLAS83_T, TSLAS122_T) NEL TERMINALE BCM -- PC DI BACKTEST'
Write-Host (' pc   : ' + $env:COMPUTERNAME)
Write-Host (' pin  : ' + $Pin)
Write-Host (' ora  : ' + (Get-Date).ToString('yyyy-MM-dd HH:mm:ss', $INV) + '  (ora locale)')
Write-Host '====================================================================='

# PASSO 1 -- macchina, processi, cartella dati
if($env:COMPUTERNAME -ne $PC_ATTESO){ Muori ('questa macchina si chiama ' + $env:COMPUTERNAME + ', non ' + $PC_ATTESO + '.') }
$vivi = @(Get-Process -Name terminal64 -ErrorAction SilentlyContinue | Where-Object { (-not $_.Path) -or $_.Path.StartsWith($PROG + '\', [StringComparison]::OrdinalIgnoreCase) })
if($vivi.Count -gt 0){ Muori 'il terminale PRINCIPALE BCM risulta APERTO. Chiudilo a mano (File > Esci) e rilancia; il portatile C:\MT5_BCM_Opt puo restare aperto.' }
$exe = Join-Path $PROG 'terminal64.exe'
$med = Join-Path $PROG 'metaeditor64.exe'
if(-not (Test-Path -LiteralPath $exe)){ Muori ('manca ' + $exe) }
if(-not (Test-Path -LiteralPath $med)){ Muori ('manca ' + $med) }
$radice = Join-Path $env:APPDATA 'MetaQuotes\Terminal'
$dati = ''
foreach($d in @(Get-ChildItem -LiteralPath $radice -Directory -ErrorAction SilentlyContinue)){
  if($d.Name -ieq 'Common'){ continue }
  $o = Join-Path $d.FullName 'origin.txt'
  if(-not (Test-Path -LiteralPath $o)){ continue }
  $inst = ((Leggi-Testo $o) -replace '[^\u0020-\u007E]', '').Trim()
  if($inst -ieq $PROG){ if($dati -ne ''){ Muori 'due cartelle dati puntano allo stesso terminale.' }; $dati = $d.FullName }
}
if($dati -eq ''){ Muori ('non trovo la cartella dati di ' + $PROG + ' sotto ' + $radice) }
Write-Host ('[1/6] terminale certificato: ' + $PROG) -ForegroundColor Green
Write-Host ('      cartella dati: ' + $dati)

# PASSO 2 -- il profilo attivo non deve avere SEDIE
$ini0 = Join-Path $dati 'config\common.ini'
$profilo = 'Default'
if(Test-Path -LiteralPath $ini0){
  $m = [regex]::Match((Leggi-Testo $ini0), '(?im)^\s*ProfileLast\s*=\s*(.+?)\s*$')
  if($m.Success){ $profilo = $m.Groups[1].Value.Trim() }
}
$dirChr = Join-Path $dati ('MQL5\Profiles\Charts\' + $profilo)
$sedie = @()
if(Test-Path -LiteralPath $dirChr){
  foreach($c in @(Get-ChildItem -LiteralPath $dirChr -Filter *.chr -File -ErrorAction SilentlyContinue)){
    $t = ''
    try { $t = Leggi-Testo $c.FullName } catch { Muori ('non riesco a leggere ' + $c.FullName + ': non posso escludere sedie attaccate.') }
    if($t -match '(?im)^\s*<expert>'){
      $nm = [regex]::Match($t, '(?is)<expert>.*?^\s*name\s*=\s*([^\r\n]+)', 'IgnoreCase,Singleline,Multiline')
      $nomeEA = '?'
      if($nm.Success){ $nomeEA = $nm.Groups[1].Value.Trim() }
      $sedie += ($c.Name + ' -> ' + $nomeEA)
    }
  }
}
Write-Host ('[2/6] profilo attivo: "' + $profilo + '"; grafici con un EA attaccato: ' + $sedie.Count.ToString($INV)) -ForegroundColor Green
if($sedie.Count -gt 0){
  foreach($s in $sedie){ Write-Host ('      SEDIA: ' + $s) -ForegroundColor Yellow }
  Muori 'nel profilo attivo ci sono EA attaccati ai grafici: lanciare il terminale li farebbe ripartire su un conto demo. Stacca le sedie a mano (o cambia profilo), chiudi MT5 e rilancia.'
}

# PASSO 3 -- scarico lo script al commit fissato e ne verifico l'impronta
$W = Join-Path $env:USERPROFILE 'abtg_sonde'
[void](New-Item -ItemType Directory -Force -Path $W)
$loc = Join-Path $W ($NOME + '.mq5')
Remove-Item -LiteralPath $loc -Force -ErrorAction SilentlyContinue
$url = $REPO_RAW + '/' + $Pin + '/mql5/Scripts/' + $NOME + '.mq5'
$wc = New-Object Net.WebClient
try { $wc.DownloadFile($url, $loc) } catch { Muori ('scaricamento FALLITO da ' + $url + ' -- ' + $_.Exception.Message) } finally { $wc.Dispose() }
$sha = (Get-FileHash -LiteralPath $loc -Algorithm SHA256).Hash
Write-Host ('[3/6] script scaricato, SHA256 ' + $sha)
if($sha -ne $ShaMq5.ToUpper()){ Muori ('SHA256 DIVERSO dall atteso (' + $ShaMq5.ToUpper() + '): non si parte.') }
$txt = Leggi-Testo $loc
if($txt -match '(?i)\b(OrderSend|CTrade|PositionOpen|PositionClose|PositionModify|OrderDelete|TradeRequest)\b'){ Muori 'lo script scaricato contiene funzioni di trading: NON e quello atteso.' }
Write-Host '      nessuna funzione di trading nel testo dello script (controllo testuale).' -ForegroundColor Green

$destScr = Join-Path $dati ('MQL5\Scripts\' + $NOME + '.mq5')
$destSet = Join-Path $dati ('MQL5\Presets\' + $SET_AUTO)
if(-not $Esegui){
  Write-Host ''
  Write-Host '=====================================================================' -ForegroundColor Cyan
  Write-Host ' PROVA: nel terminale NON e stato scritto niente. Con -Esegui:' -ForegroundColor Cyan
  Write-Host ('   - copia lo script in   ' + $destScr) -ForegroundColor Cyan
  Write-Host ('   - scrive il preset     ' + $destSet + '   (InpChiudiTerminale=true)') -ForegroundColor Cyan
  Write-Host '   - compila con MetaEditor, cerca i CSV, avvia il terminale con lo [StartUp] e scrive un txt di esito' -ForegroundColor Cyan
  Write-Host '=====================================================================' -ForegroundColor Cyan
  Write-Host 'STATO: PROVA_OK'
  exit 0
}

# PASSO 4 -- installazione e compilazione
$dirScr = Split-Path -Parent $destScr
$dirSet = Split-Path -Parent $destSet
[void](New-Item -ItemType Directory -Force -Path $dirScr)
[void](New-Item -ItemType Directory -Force -Path $dirSet)
$stamp = (Get-Date).ToString('yyyyMMdd_HHmmss', $INV)
if(Test-Path -LiteralPath $destScr){ Copy-Item -LiteralPath $destScr -Destination ($destScr + '.prima_' + $stamp) -Force }
Copy-Item -LiteralPath $loc -Destination $destScr -Force
Set-Content -LiteralPath $destSet -Value ("InpJobs=TSLA_M1_|TSLAD_T|TSLA13_T|13;TSLA_M1_|TSLAD_T|TSLAS83_T|p0.0825;TSLA_M1_|TSLAD_T|TSLAS122_T|p0.1216`r`nInpYears=2017,2018,2019,2020,2021,2022,2023,2024,2025,2026`r`nInpVolMax=10000`r`nInpChiudiTerminale=true`r`n") -Encoding ASCII
Write-Host '[4/6] script e preset installati; compilo con MetaEditor...'
$logc = Join-Path $W ('compila_import_' + $stamp + '.log')
$tc = Get-Date
$pc = Start-Process -FilePath $med -ArgumentList @(('/compile:"' + $destScr + '"'), ('/log:"' + $logc + '"')) -PassThru -Wait
$ex5 = Join-Path $dirScr ($NOME + '.ex5')
$compOk = $false
if(Test-Path -LiteralPath $logc){
  $lt = Leggi-Testo $logc
  if($lt -match 'Result:\s*0 errors'){ $compOk = $true }
  Write-Host ('      ' + (($lt -split "`n" | Where-Object { $_ -match 'Result:' } | Select-Object -Last 1)))
}
if(-not $compOk -or -not (Test-Path -LiteralPath $ex5) -or ((Get-Item -LiteralPath $ex5).LastWriteTime -lt $tc)){
  Write-Host ('      log di compilazione: ' + $logc) -ForegroundColor Yellow
  Muori 'la COMPILAZIONE non e riuscita (0 errori attesi e un .ex5 fresco). Mandami il log: lo script non e stato eseguito.'
}
Write-Host '      compilato: 0 errori.' -ForegroundColor Green

# PASSO 4b -- i CSV (TSLA_M1_<anno>.csv) devono stare in Common\Files
$cf = Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files'
[void](New-Item -ItemType Directory -Force -Path $cf)
$prefissi = @('TSLA_M1_')
$anni = 2017..2026
$mancano = @()
foreach($pf in $prefissi){ foreach($a in $anni){ if(-not (Test-Path -LiteralPath (Join-Path $cf ($pf + $a + '.csv')))){ $mancano += ($pf + $a) } } }
if($mancano.Count -gt 0){
  Write-Host ('      CSV mancanti in Common\Files: ' + $mancano.Count.ToString($INV) + ' -- cerco lo zip TSLA_DUKA_BCM*.zip (o i csv) sotto Desktop e Download (fino a 3 livelli)') -ForegroundColor Yellow
  Add-Type -AssemblyName System.IO.Compression.FileSystem
  $desk = [Environment]::GetFolderPath('Desktop')
  $radici = @($desk, (Join-Path $env:USERPROFILE 'Downloads'))
  $trovati = @()
  foreach($c in $radici){
    if(Test-Path -LiteralPath $c){
      $trovati += @(Get-ChildItem -LiteralPath $c -Recurse -Depth 3 -File -ErrorAction SilentlyContinue | Where-Object { $_.Name -match '^TSLA_DUKA_BCM.*\.zip$' -or $_.Name -match '^TSLA_M1_20\d\d\.csv$' })
    }
  }
  $trovati = @($trovati | Sort-Object LastWriteTime -Descending)
  foreach($f in $trovati){
    if($mancano.Count -eq 0){ break }
    try {
      if($f.Extension -ieq '.csv'){
        $base = [IO.Path]::GetFileNameWithoutExtension($f.Name)
        if($mancano -contains $base){ Copy-Item -LiteralPath $f.FullName -Destination (Join-Path $cf ($base + '.csv')) -Force; $mancano = @($mancano | Where-Object { $_ -ne $base }); Write-Host ('      preso ' + $f.Name + ' da ' + $f.FullName) -ForegroundColor Green }
      } else {
        $arc = [IO.Compression.ZipFile]::OpenRead($f.FullName)
        try {
          foreach($en in $arc.Entries){
            $nm = (Split-Path -Leaf $en.FullName)
            if($nm -match '^TSLA_M1_20\d\d\.csv$'){
              $base = [IO.Path]::GetFileNameWithoutExtension($nm)
              if($mancano -contains $base){ [IO.Compression.ZipFileExtensions]::ExtractToFile($en, (Join-Path $cf $nm), $true); $mancano = @($mancano | Where-Object { $_ -ne $base }) }
            }
          }
        } finally { $arc.Dispose() }
        Write-Host ('      letto lo zip ' + $f.FullName) -ForegroundColor Green
      }
    } catch { }
  }
}
if($mancano.Count -gt 0){ Muori ('mancano ' + $mancano.Count.ToString($INV) + ' CSV: ' + ($mancano -join ', ') + '. Serve lo zip TSLA_DUKA_BCM.zip (o i file TSLA_M1_<anno>.csv) in ' + $cf + ' oppure sul Desktop o in Download.') }
Write-Host '[4b/6] CSV TSLA 2017-2026 presenti in Common\Files.' -ForegroundColor Green

# PASSO 5 -- esecuzione (nessun file viene cancellato: i prodotti si riconoscono dall ora)
$iniRun = Join-Path $W ('import_' + $stamp + '.ini')
$iniTxt = "[Charts]`r`nMaxBars=2000000000`r`n`r`n[StartUp]`r`nScript=" + $NOME + "`r`nScriptParameters=" + $SET_AUTO + "`r`nSymbol=XAUUSD`r`nPeriod=M1`r`n"
Set-Content -LiteralPath $iniRun -Value $iniTxt -Encoding Unicode
Write-Host '[5/6] avvio il terminale con lo [StartUp] (SOLO lo script, nessun EA nel profilo)...'
$t0 = Get-Date
$p = Start-Process -FilePath $exe -ArgumentList ('/config:"' + $iniRun + '"') -PassThru
$fine = Join-Path $cf $F_FINE
$progf = Join-Path $cf $F_PROGRESSO
$scad = (Get-Date).AddMinutes($TIMEOUT_MIN)
$fatto = $false
$ultimaProg = ''
$prossimo = Get-Date
while((Get-Date) -lt $scad){
  Start-Sleep -Seconds 10
  try {
    if((Test-Path -LiteralPath $fine) -and ((Get-Item -LiteralPath $fine).LastWriteTime -ge $t0)){ $fatto = $true; break }
  } catch { }
  if((Get-Date) -ge $prossimo){
    $prossimo = (Get-Date).AddSeconds(60)
    try {
      if((Test-Path -LiteralPath $progf) -and ((Get-Item -LiteralPath $progf).LastWriteTime -ge $t0)){
        $rg = @(Get-Content -LiteralPath $progf)
        if($rg.Count -gt 0){
          $u = [string]$rg[$rg.Count - 1]
          if($u -ne $ultimaProg){ $ultimaProg = $u; Write-Host ('      ' + $u.Substring(0, [math]::Min(170, $u.Length))) }
        }
      }
    } catch { }
  }
}
if($fatto){ Write-Host '      lo script ha scritto il file di fine.' -ForegroundColor Green }
else { Write-Host ('      TIMEOUT: nessun file di fine dopo ' + $TIMEOUT_MIN + ' minuti.') -ForegroundColor Red }
$chiuso = $p.WaitForExit(120000)
if(-not $chiuso){
  Write-Host '      Il terminale e ANCORA APERTO. Non lo chiudo io: chiudilo tu a mano (File > Esci).' -ForegroundColor Yellow
}

# PASSO 6 -- raccolta: UN solo file di testo con l esito (nessun file viene cancellato)
$out = Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'
[void](New-Item -ItemType Directory -Force -Path $out)
$fo = Join-Path $out ('IMPORT_TSLA_SPREAD_' + $stamp + '.txt')
$rg = @('IMPORT TSLA SPREAD -- esito della corsa ' + $stamp, 'terminale chiuso da solo: ' + $chiuso, 'file di fine scritto: ' + $fatto, '')
$rilievi = 0
if(Test-Path -LiteralPath $fine){
  foreach($r2 in @(Get-Content -LiteralPath $fine -ErrorAction SilentlyContinue)){ $rg += $r2; if($r2 -cmatch 'PROBLEMI|ERRORE|NON TROVATO|NON VALIDA|problemi=[1-9]'){ $rilievi++ } }
} else { $rg += 'MANCA il file di fine (lo script non e arrivato in fondo).'; $rilievi++ }
$rg += ''
$rg += '--- log MQL5 dell esecuzione (ultime righe) ---'
$dirLog = Join-Path $dati 'MQL5\Logs'
if(Test-Path -LiteralPath $dirLog){
  foreach($lg in @(Get-ChildItem -LiteralPath $dirLog -Filter *.log -File -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -ge $t0 })){
    $rg += ('# ' + $lg.Name); $rg += @(Get-Content -LiteralPath $lg.FullName -Tail 60 -ErrorAction SilentlyContinue)
  }
}
$lt2 = ''; if(Test-Path -LiteralPath $logc){ $lt2 = Leggi-Testo $logc }
$rg += '--- log di compilazione ---'; $rg += ($lt2 -split "`r?`n" | Select-Object -Last 15)
Set-Content -LiteralPath $fo -Value ($rg -join "`r`n") -Encoding UTF8
Write-Host ''
$rg | Select-Object -First 40 | ForEach-Object { Write-Host $_ }
Write-Host ''
Write-Host ('File prodotto (uno solo): ' + $fo) -ForegroundColor Green
Write-Host ('>>> ALLEGA QUESTO TXT ALLA CHAT: ' + $fo + ' <<<') -ForegroundColor Black -BackgroundColor Yellow
Start-Process explorer.exe -ArgumentList ('/select,"' + $fo + '"')
if($fatto -and $chiuso -and $rilievi -eq 0){ Write-Host 'STATO: ESEGUITO_OK'; exit 0 }
Write-Host ('STATO: ESEGUITO_CON_RILIEVI (rilievi: ' + $rilievi.ToString($INV) + ')')
exit 2
