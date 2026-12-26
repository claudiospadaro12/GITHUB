# analizza_live.ps1 - pipeline per le live di trading in opzioni (sola lettura sui video).
# Per ogni video: 1) un fotogramma ogni 2 secondi (ffmpeg), 2) audio WAV 16 kHz mono, 3) trascrizione in italiano con timestamp (faster-whisper).
# Uso:
#   .\scripts\analizza_live.ps1                              # processa tutti i video NUOVI in video_input\
#   .\scripts\analizza_live.ps1 -Video "C:\percorso\live.mp4" # processa un solo video
#   .\scripts\analizza_live.ps1 -Cartella "D:\Live"          # processa i video NUOVI di una cartella a scelta (senza copiarli)
# Opzioni: -Passo 2 (secondi fra i fotogrammi) -Modello auto|tiny|base|small|medium|large-v3 -Lingua it -NoTesto -NoFoto -Forza
# Risultato: output_analisi\<nome_video>\{frames, trascrizione, report}\  (il report lo scrive Claude)
param([string]$Video='',[int]$Passo=2,[string]$Modello='auto',[string]$Lingua='it',[switch]$NoTesto,[switch]$NoFoto,[switch]$Forza,[string]$Cartella='')
$ErrorActionPreference='Continue'
$Radice=Split-Path -Parent $PSScriptRoot
$Inp=Join-Path $Radice 'video_input'
$Out=Join-Path $Radice 'output_analisi'
$PyScript=Join-Path $PSScriptRoot 'trascrivi.py'
$Inv=[Globalization.CultureInfo]::InvariantCulture
function Tc($s){ $s=[int]$s; ('{0:00}:{1:00}:{2:00}' -f [Math]::Floor($s/3600),[Math]::Floor(($s%3600)/60),($s%60)) }
function NomeSicuro($s){ $n=($s -replace '[^\w\.\-]+','_').Trim('_'); if(-not $n){ $n='live' }; return $n }
function TrovaPy {
  foreach($vv in @('3.12','3.13','3.11','3.10')){ $n=$vv.Replace('.','')
    foreach($c in @((Join-Path $env:LOCALAPPDATA ('Programs\Python\Python' + $n + '\python.exe')),(Join-Path $env:ProgramFiles ('Python' + $n + '\python.exe')))){ if(Test-Path -LiteralPath $c){ return $c } }
    if(Get-Command py -ErrorAction SilentlyContinue){ $t=& py ('-' + $vv) -c "import sys;print(sys.executable)" 2>$null; if($LASTEXITCODE -eq 0 -and $t){ return ($t | Select-Object -First 1) } } }
  return $null }

Write-Host 'ANALIZZA_LIVE (Opzioni): i video non vengono modificati.' -ForegroundColor Cyan
$mancano=New-Object System.Collections.Generic.List[string]

# --- 1) verifica dipendenze (nessun errore criptico: se manca qualcosa stampo il comando esatto)
$ff=(Get-Command ffmpeg -ErrorAction SilentlyContinue).Source
if(-not $ff){ $c=@(Get-ChildItem -Path (Join-Path $env:LOCALAPPDATA 'Microsoft\WinGet\Packages'),'C:\ffmpeg','C:\Program Files\ffmpeg' -Recurse -Filter ffmpeg.exe -ErrorAction SilentlyContinue | Select-Object -First 1); if($c.Count){ $ff=$c[0].FullName } }
if(-not $ff){
  Write-Host 'MANCA ffmpeg (serve per fotogrammi e audio). Installalo cosi, poi CHIUDI e RIAPRI PowerShell e rilancia:' -ForegroundColor Red
  Write-Host '    winget install --id Gyan.FFmpeg -e' -ForegroundColor Yellow
  return }
$fp=Join-Path (Split-Path $ff) 'ffprobe.exe'; if(-not (Test-Path -LiteralPath $fp)){ $g=(Get-Command ffprobe -ErrorAction SilentlyContinue).Source; if($g){ $fp=$g } }
$py=$null; $pyOk=$false
if(-not $NoTesto){
  $py=TrovaPy
  if(-not $py){ $mancano.Add('Python 3.12: winget install --id Python.Python.3.12 -e   (poi chiudi e riapri PowerShell)') }
  else { & $py -c "import faster_whisper" 2>$null
    if($LASTEXITCODE -eq 0){ $pyOk=$true } else { $mancano.Add('faster-whisper: & "' + $py + '" -m pip install faster-whisper') } }
  if(-not $pyOk){ Write-Host 'ATTENZIONE: la trascrizione verra saltata (fotogrammi e audio si fanno comunque). Per attivarla esegui:' -ForegroundColor Yellow; $mancano | ForEach-Object { Write-Host ('    ' + $_) -ForegroundColor Yellow } }
}

# --- 2) elenco dei video da processare
$est='.mp4','.mkv','.mov','.m4v','.webm','.avi'
$lista=@()
if($Video -ne ''){
  if(-not (Test-Path -LiteralPath $Video)){ Write-Host ('File non trovato: ' + $Video) -ForegroundColor Red; return }
  $lista=@(Get-Item -LiteralPath $Video)
} else {
  if($Cartella -ne ''){
    if(-not (Test-Path -LiteralPath $Cartella -PathType Container)){ Write-Host ('Cartella non trovata: ' + $Cartella) -ForegroundColor Red; return }
    $Inp=(Get-Item -LiteralPath $Cartella).FullName }
  else { New-Item -ItemType Directory -Force -Path $Inp | Out-Null }
  $tutti=@(Get-ChildItem -LiteralPath $Inp -File -ErrorAction SilentlyContinue | Where-Object { $est -contains $_.Extension.ToLowerInvariant() } | Sort-Object Name)
  foreach($f in $tutti){ $m=Join-Path (Join-Path $Out (NomeSicuro $f.BaseName)) '_COMPLETATO.txt'; if(-not (Test-Path -LiteralPath $m) -or $Forza){ $lista+=$f } }
  if($lista.Count -eq 0){ Write-Host ('Nessun video nuovo in ' + $Inp + ' (inserisci i file .mp4/.mkv/.mov e rilancia; -Forza per rifare quelli gia fatti).') -ForegroundColor Yellow; return }
}
Write-Host ('Video da processare: ' + $lista.Count) -ForegroundColor Green
$riep=New-Object System.Collections.Generic.List[string]

foreach($v in $lista){
  $nome=NomeSicuro $v.BaseName
  $base=Join-Path $Out $nome; $dFr=Join-Path $base 'frames'; $dTr=Join-Path $base 'trascrizione'; $dRp=Join-Path $base 'report'
  foreach($d in @($dFr,$dTr,$dRp)){ New-Item -ItemType Directory -Force -Path $d | Out-Null }
  $dur=0.0; if(Test-Path -LiteralPath $fp){ $o=(& $fp -v error -show_entries format=duration -of default=nw=1:nk=1 $v.FullName 2>$null | Select-Object -First 1); [void][double]::TryParse(("$o").Replace(',','.'),[Globalization.NumberStyles]::Float,$Inv,[ref]$dur) }
  Write-Host ''; Write-Host ('=== ' + $v.Name + ' | ' + [Math]::Round($v.Length/1MB) + ' MB | durata ' + (Tc $dur) + ' ===') -ForegroundColor Cyan

  # fotogrammi: uno ogni $Passo secondi, qualita alta (testi e numeri delle option chain). frame_0000 = 0 s, frame_NNNN = NNNN x Passo secondi.
  $okFr=Join-Path $dFr '_OK.txt'; $frOk=$false
  $pf=$null; $nFrPrima=@(Get-ChildItem -LiteralPath $dFr -Filter 'frame_*.jpg' -ErrorAction SilentlyContinue).Count
  if($NoFoto){ Write-Host 'Fotogrammi: saltati (-NoFoto).' -ForegroundColor Yellow }
  elseif($nFrPrima -gt 0 -and (Test-Path -LiteralPath $okFr) -and -not $Forza){ Write-Host ('Fotogrammi: gia presenti (' + $nFrPrima + '), salto (usa -Forza per rifarli).') -ForegroundColor Yellow; $frOk=$true }
  else {
    Get-ChildItem -LiteralPath $dFr -Filter 'frame_*.jpg' -ErrorAction SilentlyContinue | Remove-Item -Force -ErrorAction SilentlyContinue
    Remove-Item -LiteralPath $okFr -Force -ErrorAction SilentlyContinue
    Remove-Item -LiteralPath (Join-Path $base '_COMPLETATO.txt') -Force -ErrorAction SilentlyContinue
    $fps=(1.0/$Passo).ToString('0.####',$Inv)
    $a='-y -loglevel error -i "' + $v.FullName + '" -vf "fps=' + $fps + ':round=up" -q:v 2 -start_number 0 "' + (Join-Path $dFr 'frame_%04d.jpg') + '"'
    $pf=Start-Process -FilePath $ff -ArgumentList $a -NoNewWindow -PassThru
    $null=$pf.Handle   # senza questa riga Windows PowerShell 5.1 non restituisce ExitCode
    Write-Host ('Fotogrammi: estrazione avviata in background (fps=' + $fps + ') in ' + $dFr) -ForegroundColor Green }

  # audio WAV 16 kHz mono + trascrizione
  $wav=Join-Path $dTr 'audio.wav'; $trOk=$false
  if($NoTesto){ Write-Host 'Trascrizione: saltata (-NoTesto).' -ForegroundColor Yellow; $trOk=Test-Path -LiteralPath (Join-Path $dTr 'trascrizione.txt') }
  elseif((Test-Path -LiteralPath (Join-Path $dTr 'trascrizione.txt')) -and -not $Forza){ Write-Host 'Trascrizione: gia presente, salto (usa -Forza per rifarla).' -ForegroundColor Yellow; $trOk=$true }
  else {
    & $ff -y -loglevel error -nostdin -i $v.FullName -vn -ac 1 -ar 16000 -c:a pcm_s16le $wav
    if(-not (Test-Path -LiteralPath $wav) -or (Get-Item -LiteralPath $wav).Length -lt 64000){ Write-Host 'Audio: non riesco a estrarlo (il video ha una traccia audio?).' -ForegroundColor Red }
    else {
      Write-Host ('Audio: estratto in ' + $wav) -ForegroundColor Green
      if($pyOk){ Write-Host 'Trascrizione: parto (da pochi minuti a un paio d ore, dipende da durata e GPU)...' -ForegroundColor Green
        & $py $PyScript $wav $dTr $Modello $Lingua ($Passo.ToString($Inv))
        $trOk=(Test-Path -LiteralPath (Join-Path $dTr 'trascrizione.txt'))
        if(-not $trOk){ Write-Host 'Trascrizione non riuscita: guarda i messaggi sopra.' -ForegroundColor Red } }
      else { Write-Host 'Trascrizione saltata: manca Python / faster-whisper (comandi sopra). Rilancia dopo averli installati.' -ForegroundColor Yellow } } }

  # attendo i fotogrammi
  if($pf){ Write-Host 'Attendo la fine dei fotogrammi...' -ForegroundColor Yellow; $pf.WaitForExit()
    if($pf.ExitCode -eq 0){ Set-Content -LiteralPath $okFr -Value 'ok' -Encoding UTF8; $frOk=$true }
    else { Write-Host 'Fotogrammi: ffmpeg ha segnalato un errore, questo video resta INCOMPLETO.' -ForegroundColor Red } }
  $nFr=@(Get-ChildItem -LiteralPath $dFr -Filter 'frame_*.jpg' -ErrorAction SilentlyContinue).Count
  $fileTr=Join-Path $dTr 'trascrizione.txt'

  # scheda informativa + marcatore di completamento
  $info=@('Video: ' + $v.FullName,'Durata: ' + (Tc $dur),'Fotogrammi: ' + $nFr + ' in ' + $dFr + ' (uno ogni ' + $Passo + ' s: frame_NNNN = secondo NNNN x ' + $Passo + '; frame_0000 = 00:00:00)','Trascrizione: ' + $(if($trOk){ $fileTr }else{ 'NON presente' }),'Elaborata il ' + (Get-Date).ToString('yyyy-MM-dd HH:mm'))
  Set-Content -LiteralPath (Join-Path $base 'INFO.txt') -Value $info -Encoding UTF8
  $completo=(($NoFoto -or ($frOk -and $nFr -gt 0)) -and ($NoTesto -or $trOk))
  if($completo){ Set-Content -LiteralPath (Join-Path $base '_COMPLETATO.txt') -Value ((Get-Date).ToString('yyyy-MM-dd HH:mm')) -Encoding UTF8 }
  $riep.Add('  ' + $nome + ' | durata ' + (Tc $dur) + ' | fotogrammi ' + $nFr + ' | trascrizione: ' + $(if($trOk){ $fileTr }else{ 'no' }) + $(if($completo){ '' }else{ ' | INCOMPLETA' }))
}

# --- 3) riepilogo
Write-Host ''; Write-Host '================ RIEPILOGO ================' -ForegroundColor Black -BackgroundColor Yellow
$riep | ForEach-Object { Write-Host $_ -ForegroundColor Green }
if($lista.Count -gt 0){ $ult=NomeSicuro $lista[-1].BaseName; Write-Host ''; Write-Host ('Cartella pronta per l analisi: output_analisi\' + $ult) -ForegroundColor Cyan
  Write-Host ('Ora chiedimi: "Analizza la live ' + $ult + '"') -ForegroundColor Cyan }
