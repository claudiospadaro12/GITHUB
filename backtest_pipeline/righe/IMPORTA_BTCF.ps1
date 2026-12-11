# =====================================================================
#  MARCATORE_IMPORTA_BTCF_v1
#  v1 (11/12/2026): derivato da IMPORTA_US30F.ps1. Importa nel terminale
#  PRINCIPALE BCM i CSV M1 del BTCUSD FTMO (2017-2026, esportati con
#  RIGA_EXPORT_M1_FTMO_BTC) come DUE simboli PERSONALIZZATI clonati da
#  U30USD_T: BTCUSD_F_T (swap FTMO -30% annuo) e BTCUSD_F0_T (swap 0), con
#  l orario convertito dal server FTMO al server BCM, proprieta da Bitcoin
#  (contratto 1, tick 0,01, sessioni 24/7) e righe aggregate 00:00 scartate.
#  Serve per misurare i set Bitcoin del pacchetto TMGM su BCM (R52).
#
#  COSA FA: certifica il terminale, verifica che MT5 sia chiuso e che nel
#  profilo non ci siano EA; scarica lo script ABTG_ImportBTC.mq5 dal
#  commit fissato e ne verifica SHA256; SENZA -Esegui e una PROVA; CON
#  -Esegui: cerca i CSV (Common\Files, poi gli zip EXPORT_M1_FTMO_*.zip in
#  Desktop\ABTG_RISULTATI / Desktop / Download) e li copia in Common\Files
#  se mancano, compila lo script, avvia il terminale con uno [StartUp] che
#  esegue SOLO lo script, attende il file di fine e scrive UN txt di esito
#  in Desktop\ABTG_RISULTATI.
#  COSA NON FA: nessun ordine (lo script non ha funzioni di trading), non
#  cancella file, non tocca altri terminali. Effetto collaterale dichiarato:
#  crea/aggiorna i simboli personalizzati BTCUSD_F_T e BTCUSD_F0_T nel
#  terminale principale.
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
$NOME       = 'ABTG_ImportBTC'
$SET_AUTO   = 'ABTG_ImportBTC_AUTO.set'
$TIMEOUT_MIN = 90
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
Write-Host ' IMPORT DEL BTCUSD FTMO (BTCUSD_F_T e BTCUSD_F0_T) NEL TERMINALE BCM -- PC DI BACKTEST'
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
Set-Content -LiteralPath $destSet -Value ("InpChiudiTerminale=true`r`n") -Encoding ASCII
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

# PASSO 4b -- i CSV del BTCUSD FTMO devono stare in Common\Files
$cf = Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files'
[void](New-Item -ItemType Directory -Force -Path $cf)
$anni = 2017..2026
$mancano = @()
foreach($a in $anni){ if(-not (Test-Path -LiteralPath (Join-Path $cf ('ABTG_M1_BTCUSD_' + $a + '.csv')))){ $mancano += $a } }
if($mancano.Count -gt 0){
  Write-Host ('      CSV mancanti in Common\Files: ' + ($mancano -join ', ') + ' -- li cerco negli zip EXPORT_M1_FTMO_*.zip') -ForegroundColor Yellow
  Add-Type -AssemblyName System.IO.Compression.FileSystem
  $desk = [Environment]::GetFolderPath('Desktop')
  $cartelle = @((Join-Path $desk 'ABTG_RISULTATI'), $desk, (Join-Path $env:USERPROFILE 'Downloads'))
  $zips = @()
  foreach($c in $cartelle){ if(Test-Path -LiteralPath $c){ $zips += @(Get-ChildItem -LiteralPath $c -Filter 'EXPORT_M1_FTMO_*.zip' -File -ErrorAction SilentlyContinue) } }
  $zips = @($zips | Sort-Object LastWriteTime -Descending)
  foreach($zf in $zips){
    if($mancano.Count -eq 0){ break }
    try { $arc = [IO.Compression.ZipFile]::OpenRead($zf.FullName) } catch { continue }
    try {
      foreach($en in $arc.Entries){
        $nm = Split-Path -Leaf $en.FullName
        foreach($a in @($mancano)){
          if($nm -ieq ('ABTG_M1_BTCUSD_' + $a + '.csv')){
            $dest = Join-Path $cf $nm
            [IO.Compression.ZipFileExtensions]::ExtractToFile($en, $dest, $true)
            Write-Host ('      estratto ' + $nm + ' da ' + $zf.Name) -ForegroundColor Green
            $mancano = @($mancano | Where-Object { $_ -ne $a })
          }
        }
      }
    } finally { $arc.Dispose() }
  }
}
if($mancano.Count -gt 0){ Muori ('mancano i CSV del BTCUSD FTMO degli anni ' + ($mancano -join ', ') + '. Servono i file ABTG_M1_BTCUSD_<anno>.csv in ' + $cf + ' oppure uno zip EXPORT_M1_FTMO_*.zip che li contenga sul Desktop (o in ABTG_RISULTATI / Download): e quello prodotto da RIGA_EXPORT_M1_FTMO_BTC.') }
Write-Host '[4b/6] CSV del BTCUSD FTMO 2017-2026 presenti in Common\Files.' -ForegroundColor Green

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
$fo = Join-Path $out ('IMPORT_BTCF_' + $stamp + '.txt')
$rg = @('IMPORT BTCF -- esito della corsa ' + $stamp, 'terminale chiuso da solo: ' + $chiuso, 'file di fine scritto: ' + $fatto, '')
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
