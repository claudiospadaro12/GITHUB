# FOTOGRAMMI_LIVE_MIRATI v1.00 - SOLA LETTURA sui video delle live di Emiliano: estrae 4 fotogrammi (foglio 2x2) per ogni finestra segnalata dall'ondata 2 e li zippa.
$ErrorActionPreference = 'Continue'
function Norm($s){ ($s.ToLowerInvariant() -replace '[^a-z0-9]','') }
# chiave = data+ora d'inizio del file video (senza millisecondi), start/end = tempo del video, etichetta
$W = @(
 @('20260717152500','00:04:06','00:06:53','01_ORB_NASDAQ_1715_a'),
 @('20260717152500','00:30:42','00:32:40','02_ORB_NASDAQ_1715_b'),
 @('20260718233928','00:10:37','00:14:23','03_APERTURA_NASDAQ_a'),
 @('20260718233928','00:56:27','00:58:28','04_APERTURA_NASDAQ_ORB_VWAP_stop_target50'),
 @('20260824083000','00:45:57','00:51:15','05_ORB_DAX_0900_0915'),
 @('20260824083000','00:27:26','00:28:28','06_DOJI_reversal'),
 @('20260720083042','01:09:55','01:20:44','07_ORB_DAX_volumi_BE_media200'),
 @('20260720083042','00:31:17','00:35:12','08_stop_meta_canale_ATR'),
 @('20261127083000','01:03:32','01:04:04','09_TABELLA_TF_ORB_ingresso'),
 @('20261127083000','00:07:33','00:11:55','10_linee_maxmin_notte'),
 @('20261123083000','01:25:23','01:30:27','11_ORB_15min_volumi_M5'),
 @('20260918083000','00:52:14','00:59:26','12_ORB_volumi_VWAP_37punti'),
 @('20260513083231','00:46:06','00:49:28','13_ORB_prima_quarta_candela'),
 @('20260513083231','00:40:26','00:40:37','14_pendente_3pip_valute'),
 @('20260515085744','00:54:46','00:57:04','15_ORB_20aprile'),
 @('20260930083000','01:32:15','01:35:24','16_ESEMPIO_COMPLETO_pendente_TP31_SL'),
 @('20260629083015','00:40:33','00:46:37','17_DAX_ordini_10punti_obiettivo20'),
 @('20260925083000','00:40:47','00:41:05','18_stop_in_pari_20_punti_50pct'),
 @('20261014083000','00:09:16','00:18:06','19_apertura_retest'),
 @('20261014083000','01:28:00','01:30:15','20_trailing_stop_in_pari'),
 @('20260417083609','00:35:25','00:41:42','21_bandicam_17_04_notte'),
 @('20260420083815','01:04:30','01:05:30','22_bandicam_20_04_ORB_rotto'),
 @('20260420083815','01:15:45','01:25:00','23_bandicam_20_04_ORB')
)
Write-Host 'FOTOGRAMMI LIVE MIRATI: sola lettura, nessun video viene modificato.' -ForegroundColor Cyan
$ff = (Get-Command ffmpeg -ErrorAction SilentlyContinue).Source
if(-not $ff){ $c = @(Get-ChildItem -Path "$env:LOCALAPPDATA\Microsoft\WinGet\Packages","C:\ffmpeg","C:\Program Files\ffmpeg" -Recurse -Filter ffmpeg.exe -ErrorAction SilentlyContinue | Select-Object -First 1); if($c.Count){ $ff = $c[0].FullName } }
if(-not $ff){ Write-Host 'MI FERMO: ffmpeg non trovato (winget install Gyan.FFmpeg). Nessun file toccato.' -ForegroundColor Red; return }
Write-Host ('ffmpeg: ' + $ff)
$radici = @()
if($env:LIVE_VIDEO_DIR){ $radici += $env:LIVE_VIDEO_DIR } else { $radici += @('F:\LIVE EMILIANO','F:\LIVE PAOLO',"$env:USERPROFILE\Desktop","$env:USERPROFILE\Videos") }
$radici = $radici | Where-Object { Test-Path -LiteralPath $_ }
$video = @(); foreach($r in $radici){ $video += @(Get-ChildItem -LiteralPath $r -Recurse -File -ErrorAction SilentlyContinue | Where-Object { $_.Extension -match '^\.(mp4|mov|mkv|webm|m4v|avi)$' }) }
Write-Host ('Video visti: ' + $video.Count + ' in ' + ($radici -join ' ; '))
if($video.Count -eq 0){ Write-Host 'NESSUN video trovato: imposta $env:LIVE_VIDEO_DIR con la cartella delle live e rilancia.' -ForegroundColor Red; return }
$stamp = Get-Date -Format 'yyyyMMdd_HHmm'
$out = Join-Path $env:USERPROFILE ('Desktop\ABTG_RISULTATI\LIVE_FOTOGRAMMI_' + $stamp)
New-Item -ItemType Directory -Force -Path $out | Out-Null
function Sec($t){ $p = $t.Split(':'); [int]$p[0]*3600 + [int]$p[1]*60 + [int]$p[2] }
$indice = New-Object System.Collections.Generic.List[string]
$ok = 0
foreach($w in $W){
  $m = @($video | Where-Object { (Norm $_.BaseName).Contains($w[0]) } | Select-Object -First 1)
  if(-not $m.Count){ Write-Host ('NON TROVATO video ' + $w[0] + ' per ' + $w[3]) -ForegroundColor Yellow; $indice.Add($w[3] + ': VIDEO NON TROVATO (chiave ' + $w[0] + ')'); continue }
  $v = $m[0]
  $s = Sec $w[1]; $e = Sec $w[2]
  if(($e - $s) -lt 60){ $s = [Math]::Max(0, $s - 20); $e = $s + 60 }
  $dur = $e - $s; $step = [int][Math]::Ceiling($dur / 4.0)
  $jpg = Join-Path $out ($w[3] + '.jpg')
  & $ff -y -loglevel error -ss $s -t $dur -i $v.FullName -vf ("fps=1/" + $step + ",scale=960:-2,tile=2x2") -frames:v 1 -q:v 4 $jpg
  if(Test-Path -LiteralPath $jpg){ $ok++; $indice.Add($w[3] + ' | ' + $v.Name + ' | da ' + $w[1] + ' a ' + $w[2] + ' | 4 fotogrammi, uno ogni ' + $step + ' s (sinistra-destra, alto-basso)'); Write-Host ('OK ' + $w[3]) -ForegroundColor Green }
  else { $indice.Add($w[3] + ': ffmpeg non ha prodotto il foglio'); Write-Host ('ERRORE ' + $w[3]) -ForegroundColor Red }
}
$indice | Set-Content -LiteralPath (Join-Path $out 'INDICE.txt') -Encoding UTF8
if($ok -eq 0){ Write-Host 'Nessun foglio prodotto: guarda sopra i messaggi.' -ForegroundColor Red; return }
$zip = Join-Path $env:USERPROFILE ('Desktop\ABTG_RISULTATI\LIVE_FOTOGRAMMI_' + $stamp + '.zip')
Compress-Archive -Path (Join-Path $out '*') -DestinationPath $zip -Force
$mb = [Math]::Round((Get-Item $zip).Length/1MB,1)
Write-Host ('FINITO: ' + $ok + ' fogli su ' + $W.Count + ', zip ' + $mb + ' MB.' + $(if($mb -gt 30){' SOPRA 30 MB: dimmelo, divido lo zip.'}else{''})) -ForegroundColor Green
Write-Host '--- FILE DA ALLEGARE ---' -ForegroundColor Yellow
Write-Host $zip -ForegroundColor Black -BackgroundColor Yellow
explorer.exe /select,"$zip"
