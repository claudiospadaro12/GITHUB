# MARCATORE_YT_TESTI_FOTOGRAMMI_v1
# Scarica la trascrizione (sottotitoli) e il video di alcuni link YouTube e estrae
# un fotogramma ogni 3 secondi. Solo copie locali sul PC: non tocca MetaTrader.
$ErrorActionPreference = 'Continue'
$ProgressPreference = 'SilentlyContinue'

$Urls = @(
 'https://www.youtube.com/watch?v=5zJIWf5EzPI',
 'https://www.youtube.com/watch?v=EG4yKGT7DEc',
 'https://www.youtube.com/watch?v=sNe7hv5ln-4',
 'https://www.youtube.com/watch?v=LwHYIyPx_2Y',
 'https://www.youtube.com/watch?v=yt4jPGafmeY',
 'https://www.youtube.com/watch?v=44zHZkALel0',
 'https://www.youtube.com/watch?v=3-_3qPDdifA',
 'https://www.youtube.com/watch?v=7A9O15nq5Yw'
)
$Passo = 3
$Desk = [Environment]::GetFolderPath('Desktop')
$Base = Join-Path $Desk 'ABTG_YT'
$Ris  = Join-Path $Desk 'ABTG_RISULTATI'
New-Item -ItemType Directory -Force -Path $Base | Out-Null
New-Item -ItemType Directory -Force -Path $Ris | Out-Null

function Aggiorna-Path {
  $pm = [Environment]::GetEnvironmentVariable('Path','Machine')
  $pu = [Environment]::GetEnvironmentVariable('Path','User')
  $env:Path = $pm + ';' + $pu
}
function Ha([string]$nome) { return [bool](Get-Command $nome -ErrorAction SilentlyContinue) }

if(-not (Ha 'yt-dlp')){
  Write-Host 'Installo yt-dlp con winget...'
  winget install --id yt-dlp.yt-dlp -e --accept-package-agreements --accept-source-agreements
  Aggiorna-Path
}
if(-not (Ha 'ffmpeg')){
  Write-Host 'Installo ffmpeg con winget...'
  winget install --id Gyan.FFmpeg -e --accept-package-agreements --accept-source-agreements
  Aggiorna-Path
}
if(-not ((Ha 'yt-dlp') -and (Ha 'ffmpeg'))){
  Write-Host 'yt-dlp o ffmpeg non risultano installati: chiudi e riapri PowerShell e rilancia la riga.' -ForegroundColor Red
  return
}
& yt-dlp -U 2>$null | Out-Null

# elenco degli ID (doppioni e parametri &t= eliminati)
$ids = @()
foreach($link in $Urls){
  if($link -match '(?:v=|youtu\.be/)([A-Za-z0-9_-]{11})'){
    $vid = $Matches[1]
    if($ids -notcontains $vid){ $ids += $vid }
  }
}
Write-Host ('Video da elaborare: ' + $ids.Count)

function Pulisci-Srt([string]$file, [string]$dest) {
  $righe = Get-Content -LiteralPath $file -Encoding UTF8
  $uscita = New-Object System.Collections.Generic.List[string]
  $ora = '00:00:00'
  $ultimo = ''
  foreach($riga in $righe){
    if($riga -match '^(\d{2}):(\d{2}):(\d{2})[,.]\d{3}\s+-->'){
      $ora = ('{0}:{1}:{2}' -f $Matches[1], $Matches[2], $Matches[3])
      continue
    }
    if(($riga -match '^\d+$') -or ($riga.Trim() -eq '')){ continue }
    $testo = ($riga -replace '<[^>]+>', '').Trim()
    if(($testo -eq '') -or ($testo -eq $ultimo)){ continue }
    $uscita.Add('[' + $ora + '] ' + $testo)
    $ultimo = $testo
  }
  Set-Content -LiteralPath $dest -Value $uscita -Encoding UTF8
}

$riepilogo = New-Object System.Collections.Generic.List[string]
$riepilogo.Add('id;titolo;durata;sottotitoli;video;fotogrammi')

foreach($id in $ids){
  $url = 'https://www.youtube.com/watch?v=' + $id
  $dir = Join-Path $Base $id
  $cartellaFrame = Join-Path $dir 'frames'
  New-Item -ItemType Directory -Force -Path $cartellaFrame | Out-Null
  Write-Host ('=== ' + $id)

  $titolo = (& yt-dlp --no-playlist --get-title $url 2>$null | Select-Object -First 1)
  $durata = (& yt-dlp --no-playlist --get-duration $url 2>$null | Select-Object -First 1)

  # 1) trascrizione
  $sottotitoli = @(Get-ChildItem -LiteralPath $dir -Filter '*.srt' -ErrorAction SilentlyContinue)
  if($sottotitoli.Count -eq 0){
    & yt-dlp --no-playlist --skip-download --write-subs --write-auto-subs --sub-langs 'it.*,en.*' --convert-subs srt -o (Join-Path $dir '%(id)s') $url
    $sottotitoli = @(Get-ChildItem -LiteralPath $dir -Filter '*.srt' -ErrorAction SilentlyContinue)
  }
  foreach($s in $sottotitoli){
    Pulisci-Srt $s.FullName ($s.FullName -replace '\.srt$', '.txt')
  }

  # 2) video fino a 720p (basta per leggere le schermate)
  $mp4 = Join-Path $dir 'video.mp4'
  if(-not (Test-Path -LiteralPath $mp4)){
    & yt-dlp --no-playlist -f 'bv*[height<=720]+ba/b[height<=720]/b' --merge-output-format mp4 -o $mp4 $url
  }

  # 3) un fotogramma ogni 3 secondi: frame_0000 = secondo 0, frame_NNNN = secondo NNNN x 3
  $nFrame = @(Get-ChildItem -LiteralPath $cartellaFrame -Filter 'frame_*.jpg' -ErrorAction SilentlyContinue).Count
  if((Test-Path -LiteralPath $mp4) -and ($nFrame -eq 0)){
    & ffmpeg -hide_banner -loglevel error -i $mp4 -vf ('fps=1/' + $Passo + ',scale=1280:-2') -start_number 0 -q:v 4 (Join-Path $cartellaFrame 'frame_%04d.jpg')
    $nFrame = @(Get-ChildItem -LiteralPath $cartellaFrame -Filter 'frame_*.jpg' -ErrorAction SilentlyContinue).Count
  }
  $okVideo = Test-Path -LiteralPath $mp4
  $riga = ($id + ';"' + $titolo + '";' + $durata + ';' + $sottotitoli.Count + ';' + $okVideo + ';' + $nFrame)
  $riepilogo.Add($riga)
  Write-Host ('   sottotitoli: ' + $sottotitoli.Count + '   video: ' + $okVideo + '   fotogrammi: ' + $nFrame)
}

$fileRiep = Join-Path $Base 'YT_RIEPILOGO.csv'
Set-Content -LiteralPath $fileRiep -Value $riepilogo -Encoding UTF8

# zip leggero: solo trascrizioni + riepilogo (fotogrammi e video restano sul PC)
$stamp = Get-Date -Format 'yyyyMMdd_HHmm'
$stage = Join-Path $env:TEMP ('yt_stage_' + $stamp)
New-Item -ItemType Directory -Force -Path $stage | Out-Null
Copy-Item -LiteralPath $fileRiep -Destination $stage
foreach($id in $ids){
  $dir = Join-Path $Base $id
  $dest = Join-Path $stage $id
  New-Item -ItemType Directory -Force -Path $dest | Out-Null
  Get-ChildItem -LiteralPath $dir -File -ErrorAction SilentlyContinue | Where-Object { $_.Extension -in '.srt', '.txt' } | Copy-Item -Destination $dest
}
$zip = Join-Path $Ris ('YT_TESTI_' + $stamp + '.zip')
Compress-Archive -Path (Join-Path $stage '*') -DestinationPath $zip -Force
Remove-Item -LiteralPath $stage -Recurse -Force -ErrorAction SilentlyContinue

Write-Host ''
Write-Host 'File prodotti:'
Write-Host ('  video e fotogrammi: ' + $Base + '\<id>\video.mp4 e \frames')
Write-Host ('  riepilogo: ' + $fileRiep)
Write-Host ('  ALLEGA QUESTO ZIP (trascrizioni + riepilogo): ' + $zip)
Write-Host ''
Write-Host $zip -ForegroundColor Black -BackgroundColor Yellow
explorer.exe /select,"$zip"
