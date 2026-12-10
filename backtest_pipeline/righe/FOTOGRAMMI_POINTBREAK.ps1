# FOTOGRAMMI_POINTBREAK v1.00 - SOLA LETTURA sui video: cerca i 6 video Point Break, estrae fogli di fotogrammi (2x2) con ffmpeg e li zippa.
$ErrorActionPreference = 'Continue'
function Norm($s){ ($s.ToLowerInvariant() -replace '[^a-z0-9]','') }
$chiavi = @(
 @{k='tipresentocristianbertacchi'; n='01_PRESENTAZIONE'; step=30},
 @{k='lastrategiapointbreak';      n='02_STRATEGIA';     step=20},
 @{k='i6patterndellapointbreak';   n='03_PATTERN';       step=10},
 @{k='puntidiingressoestoploss';   n='04_INGRESSO_STOP'; step=10},
 @{k='ilsettingdellapiattaforma';  n='05_SETTING';       step=15},
 @{k='ilbacktestdellastrategia';   n='06_BACKTEST';      step=10}
)
Write-Host 'FOTOGRAMMI POINT BREAK: sola lettura, nessun file dei video viene modificato.' -ForegroundColor Cyan
$ff = (Get-Command ffmpeg -ErrorAction SilentlyContinue).Source
if(-not $ff){ $c = @(Get-ChildItem -Path "$env:LOCALAPPDATA\Microsoft\WinGet\Packages","C:\ffmpeg","C:\Program Files\ffmpeg" -Recurse -Filter ffmpeg.exe -ErrorAction SilentlyContinue | Select-Object -First 1); if($c.Count){ $ff = $c[0].FullName } }
if(-not $ff){ Write-Host 'MI FERMO: ffmpeg non trovato (winget install Gyan.FFmpeg). Nessun file toccato.' -ForegroundColor Red; return }
$fp = Join-Path (Split-Path $ff) 'ffprobe.exe'
Write-Host ('ffmpeg: ' + $ff)
$radici = @()
if($env:PB_VIDEO_DIR){ $radici += $env:PB_VIDEO_DIR } else { $radici += @("$env:USERPROFILE\Desktop","$env:USERPROFILE\Downloads","$env:USERPROFILE\Documents","$env:USERPROFILE\Videos","$env:USERPROFILE\OneDrive","D:\","E:\","F:\") }
$radici = $radici | Where-Object { Test-Path -LiteralPath $_ }
$video = @(); foreach($r in $radici){ $video += @(Get-ChildItem -LiteralPath $r -Recurse -File -ErrorAction SilentlyContinue | Where-Object { $_.Extension -match '^\.(mp4|mov|mkv|webm|m4v|avi)$' }) }
Write-Host ('Video visti: ' + $video.Count)
$stamp = Get-Date -Format 'yyyyMMdd_HHmm'
$out = Join-Path $env:USERPROFILE ('Desktop\ABTG_RISULTATI\POINTBREAK_FOTOGRAMMI_' + $stamp)
New-Item -ItemType Directory -Force -Path $out | Out-Null
$indice = New-Object System.Collections.Generic.List[string]
$trovati = 0
foreach($c in $chiavi){
  $m = @($video | Where-Object { $bn = (Norm $_.BaseName); $bn.Contains($c.k) -or ($bn.Length -gt 12 -and $c.k.Contains($bn)) } | Select-Object -First 1)
  if(-not $m.Count){ Write-Host ('NON TROVATO: ' + $c.n) -ForegroundColor Yellow; $indice.Add($c.n + ': NON TROVATO'); continue }
  $v = $m[0]; $trovati++
  $dur = 0.0
  if(Test-Path $fp){ $d = & $fp -v error -show_entries format=duration -of default=nw=1:nk=1 $v.FullName 2>$null; [double]::TryParse(($d | Select-Object -First 1), [Globalization.NumberStyles]::Float, [Globalization.CultureInfo]::InvariantCulture, [ref]$dur) | Out-Null }
  $step = [int]$c.step; if($dur -gt 0){ $step = [Math]::Max($step, [int][Math]::Ceiling($dur / 40.0)) }
  Write-Host ($c.n + ': ' + $v.FullName + ' | durata s ' + [int]$dur + ' | un fotogramma ogni ' + $step + ' s') -ForegroundColor Green
  $pat = Join-Path $out ($c.n + '_foglio_%02d.jpg')
  & $ff -y -loglevel error -i $v.FullName -vf ("fps=1/" + $step + ",scale=960:-2,tile=2x2") -q:v 4 $pat
  $fogli = @(Get-ChildItem -LiteralPath $out -Filter ($c.n + '_foglio_*.jpg') | Sort-Object Name)
  $indice.Add($c.n + ' | file ' + $v.Name + ' | durata s ' + [int]$dur + ' | passo s ' + $step + ' | fogli ' + $fogli.Count + ' | ogni foglio = 4 fotogrammi (sinistra-destra, alto-basso): il foglio k parte al secondo (k-1)*4*passo')
}
$indice | Set-Content -LiteralPath (Join-Path $out 'INDICE.txt') -Encoding UTF8
if($trovati -eq 0){
  Write-Host 'NESSUN video trovato con i nomi delle 6 lezioni. Elenco dei 25 video piu recenti, mandami questo elenco o il percorso (poi: $env:PB_VIDEO_DIR=percorso e rilancia):' -ForegroundColor Red
  $video | Sort-Object LastWriteTime -Descending | Select-Object -First 25 | ForEach-Object { Write-Host ($_.FullName) }
  return
}
$zip = Join-Path $env:USERPROFILE ('Desktop\ABTG_RISULTATI\POINTBREAK_FOTOGRAMMI_' + $stamp + '.zip')
Compress-Archive -Path (Join-Path $out '*') -DestinationPath $zip -Force
$mb = [Math]::Round((Get-Item $zip).Length/1MB,1)
Write-Host ('FINITO: ' + $trovati + ' video su 6, zip ' + $mb + ' MB.' + $(if($mb -gt 30){' SOPRA 30 MB: usa la riga che divide lo zip.'}else{''})) -ForegroundColor Green
Write-Host '--- FILE DA ALLEGARE ---' -ForegroundColor Yellow
Write-Host $zip -ForegroundColor Black -BackgroundColor Yellow
explorer.exe /select,"$zip"
