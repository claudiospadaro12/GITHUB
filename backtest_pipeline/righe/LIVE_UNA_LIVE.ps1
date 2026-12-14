# MARCATORE_LIVE_SINGOLA_v1
# LIVE_UNA_LIVE v1.00 - SOLA LETTURA su UN video: trascrizione (Whisper locale) + fotogrammi ogni 3 secondi + panoramica leggera. Non modifica il video, non tocca MT5, conti, VPS.
# Uso normale: cerca in F:\ il video il cui nome contiene -Cerca (default 'bardolla'), estrae i fotogrammi (uno ogni -Passo secondi) in una cartella sul Desktop, trascrive, fa i fogli di panoramica e zippa SOLO testo + panoramica (leggero).
# Uso 'da-a': -Da 00:10:00 -A 00:20:00 produce solo fogli 3x3 (9 fotogrammi ogni 3 s) di quell'intervallo, da mandare alla chat.
param([string]$Cerca='bardolla',[string]$Radice='F:\',[string]$Modello='auto',[int]$Passo=3,[string]$Da='',[string]$A='',[switch]$NoTesto,[switch]$NoFoto)
$ErrorActionPreference='Continue'
function Norm($s){ ($s.ToLowerInvariant() -replace '[^a-z0-9]','') }
function Sec($t){ $p=$t.Split(':'); if($p.Count -eq 3){ [int]$p[0]*3600+[int]$p[1]*60+[int]$p[2] } elseif($p.Count -eq 2){ [int]$p[0]*60+[int]$p[1] } else { [int]$p[0] } }
function Tc($s){ $s=[int]$s; ('{0:00}:{1:00}:{2:00}' -f [Math]::Floor($s/3600),[Math]::Floor(($s%3600)/60),($s%60)) }
Write-Host 'LIVE_UNA_LIVE: sola lettura, il video non viene modificato.' -ForegroundColor Cyan
# --- ffmpeg / ffprobe
$ff=(Get-Command ffmpeg -ErrorAction SilentlyContinue).Source
if(-not $ff){ $c=@(Get-ChildItem -Path "$env:LOCALAPPDATA\Microsoft\WinGet\Packages",'C:\ffmpeg','C:\Program Files\ffmpeg' -Recurse -Filter ffmpeg.exe -ErrorAction SilentlyContinue | Select-Object -First 1); if($c.Count){ $ff=$c[0].FullName } }
if(-not $ff){ Write-Host 'MI FERMO: ffmpeg non trovato (winget install Gyan.FFmpeg, poi riapri PowerShell). Nessun file toccato.' -ForegroundColor Red; return }
$fp=Join-Path (Split-Path $ff) 'ffprobe.exe'; if(-not (Test-Path -LiteralPath $fp)){ $g=(Get-Command ffprobe -ErrorAction SilentlyContinue).Source; if($g){ $fp=$g } }
# --- il video
if(-not (Test-Path -LiteralPath $Radice)){ Write-Host ('MI FERMO: cartella non trovata: ' + $Radice + ' (il disco F: e collegato?)') -ForegroundColor Red; return }
$key=Norm $Cerca
$cand=@(); foreach($r in @((Join-Path $Radice 'LIVE PAOLO'),$Radice)){ if(Test-Path -LiteralPath $r){ $cand=@(Get-ChildItem -LiteralPath $r -Recurse -File -ErrorAction SilentlyContinue | Where-Object { $_.Extension -match '^\.(mp4|mov|mkv|webm|m4v|avi)$' -and (Norm $_.BaseName).Contains($key) }); if($cand.Count){ break } } }
if(-not $cand.Count){ Write-Host ('NESSUN video con "' + $Cerca + '" nel nome in ' + $Radice + '. Rilancia con -Cerca "parte del nome".') -ForegroundColor Red; return }
$fx=@($cand | Where-Object { $_.BaseName -match '_fixed$' }); $nf=@($cand | Where-Object { $_.BaseName -notmatch '_fixed$' })
$sel=@(); foreach($x in $nf){ if(-not ($fx | Where-Object { $_.BaseName -eq ($x.BaseName + '_fixed') })){ $sel += $x } }; $sel += $fx
if($sel.Count -gt 1){ $pref=@($sel | Where-Object { (Norm $_.BaseName).Contains('paolo') }); if($pref.Count -eq 1){ $sel=$pref } }
if($sel.Count -ne 1){ Write-Host 'MI FERMO: trovati piu video, serve un nome piu preciso (-Cerca):' -ForegroundColor Red; $sel | ForEach-Object { Write-Host ('  ' + $_.FullName + '  (' + [Math]::Round($_.Length/1MB) + ' MB)') }; return }
$v=$sel[0]
$dur=0; if(Test-Path -LiteralPath $fp){ $d=(& $fp -v error -show_entries format=duration -of default=nw=1:nk=1 $v.FullName 2>$null | Select-Object -First 1); [double]::TryParse(("$d").Replace(',','.'),[Globalization.NumberStyles]::Float,[Globalization.CultureInfo]::InvariantCulture,[ref]$dur) | Out-Null }
Write-Host ('Video: ' + $v.FullName + ' | ' + [Math]::Round($v.Length/1MB) + ' MB | durata ' + (Tc $dur)) -ForegroundColor Green
$desk=[Environment]::GetFolderPath('Desktop'); $nome=($Cerca.ToUpper() -replace '[^A-Z0-9]',''); $out=Join-Path $desk ('ABTG_LIVE_' + $nome); New-Item -ItemType Directory -Force -Path $out | Out-Null
$rd=Join-Path $desk 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $rd | Out-Null; $stamp=Get-Date -Format 'yyyyMMdd_HHmm'
function Giallo($z){ Write-Host ''; Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow; Write-Host $z -ForegroundColor Black -BackgroundColor Yellow; try { Start-Process explorer.exe -ArgumentList ('/select,"' + $z + '"') } catch { } }
# --- modo DA-A: solo fogli 3x3 dell'intervallo
if($Da -ne '' -and $A -ne ''){
  $s=Sec $Da; $e=Sec $A; if($e -le $s){ Write-Host 'MI FERMO: -A deve essere dopo -Da.' -ForegroundColor Red; return }
  $fd=Join-Path $out ('fogli_' + ($Da -replace ':','') + '_' + ($A -replace ':','')); New-Item -ItemType Directory -Force -Path $fd | Out-Null
  Get-ChildItem -LiteralPath $fd -Filter *.jpg -ErrorAction SilentlyContinue | Remove-Item -Force -ErrorAction SilentlyContinue
  & $ff -y -loglevel error -ss $s -t ($e-$s) -i $v.FullName -vf ('fps=1/' + $Passo + ',scale=640:-2,tile=3x3') -q:v 4 (Join-Path $fd 'foglio_%03d.jpg')
  $n=@(Get-ChildItem -LiteralPath $fd -Filter *.jpg).Count
  if($n -eq 0){ Write-Host 'ffmpeg non ha prodotto fogli: guarda i messaggi sopra.' -ForegroundColor Red; return }
  $ind=@('Video: ' + $v.Name,'Intervallo ' + $Da + ' - ' + $A + ', un fotogramma ogni ' + $Passo + ' s, 9 per foglio (sinistra-destra, alto-basso): ogni foglio copre ' + (9*$Passo) + ' s.','foglio_001 parte a ' + $Da + '; il foglio N parte a ' + $Da + ' + (N-1) x ' + (9*$Passo) + ' s.')
  $ind | Set-Content -LiteralPath (Join-Path $fd 'INDICE.txt') -Encoding UTF8
  $z=Join-Path $rd ('LIVE_' + $nome + '_FOGLI_' + ($Da -replace ':','') + '_' + $stamp + '.zip'); Compress-Archive -Path (Join-Path $fd '*') -DestinationPath $z -Force
  $mb=[Math]::Round((Get-Item $z).Length/1MB,1); Write-Host ('FINITO: ' + $n + ' fogli, zip ' + $mb + ' MB.' + $(if($mb -gt 30){' SOPRA 30 MB: dimmelo, divido lo zip.'}else{''})) -ForegroundColor Green; Giallo $z; return
}
# --- 1) fotogrammi ogni $Passo secondi, in background, nella cartella locale
$fr=Join-Path $out 'fotogrammi'; $pf=$null
if(-not $NoFoto){
  New-Item -ItemType Directory -Force -Path $fr | Out-Null
  $args1='-y -loglevel error -i "' + $v.FullName + '" -vf fps=1/' + $Passo + ',scale=960:-2 -q:v 5 -start_number 0 "' + (Join-Path $fr 'f_%05d.jpg') + '"'
  $pf=Start-Process -FilePath $ff -ArgumentList $args1 -NoNewWindow -PassThru
  Write-Host ('Fotogrammi: parto in background (uno ogni ' + $Passo + ' s) in ' + $fr + ' (f_00000 = 0 s, f_NNNNN = NNNNN x ' + $Passo + ' s).') -ForegroundColor Green
}
# --- 2) trascrizione
if(-not $NoTesto){
  function Trova-Py { foreach($vv in @('3.12','3.13','3.11','3.10')){ $n=$vv.Replace('.',''); foreach($c in @((Join-Path $env:LOCALAPPDATA ('Programs\Python\Python' + $n + '\python.exe')),(Join-Path $env:ProgramFiles ('Python' + $n + '\python.exe')))){ if(Test-Path -LiteralPath $c){ return $c } } if(Get-Command py -ErrorAction SilentlyContinue){ $t=& py ('-' + $vv) -c "import sys;print(sys.executable)" 2>$null; if($LASTEXITCODE -eq 0 -and $t){ return ($t | Select-Object -First 1) } } } return $null }
  $py=Trova-Py
  if(-not $py){ Write-Host 'Python 3.12 non trovato: lo installo con winget (circa 1 minuto)...' -ForegroundColor Yellow; winget install --id Python.Python.3.12 -e --silent --accept-package-agreements --accept-source-agreements; $py=Trova-Py }
  if(-not $py){ Write-Host 'Python 3.12 non installato: salto la trascrizione (lancia: winget install Python.Python.3.12, riapri PowerShell e rilancia con -NoFoto).' -ForegroundColor Red }
  else {
    & $py -c "import faster_whisper" 2>$null
    if($LASTEXITCODE -ne 0){ Write-Host 'Installo faster-whisper (pip, circa 200 MB)...' -ForegroundColor Yellow; & $py -m pip install --quiet --upgrade pip; & $py -m pip install --quiet faster-whisper }
    $pyf=Join-Path $out 'trascrivi_una.py'
    $code=@'
import sys, os, time, subprocess, ctypes
import numpy as np
video, out, modello = sys.argv[1], sys.argv[2], sys.argv[3]
try: ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)
except Exception: pass
def tc(t): t = int(t); return '%02d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60)
from faster_whisper import WhisperModel
dev = 'cpu'
try:
    if subprocess.run(['nvidia-smi'], capture_output=True).returncode == 0: dev = 'cuda'
except Exception: pass
def mk(d):
    if d == 'cuda': nm = modello if modello != 'auto' else 'medium'; return WhisperModel(nm, device='cuda', compute_type='float16'), 'cuda', nm
    nm = modello if modello != 'auto' else 'small'; return WhisperModel(nm, device='cpu', compute_type='int8'), 'cpu', nm
try: model, dev, nm = mk(dev)
except Exception as e:
    print('GPU non utilizzabile (%s): uso la CPU' % str(e)[:80]); model, dev, nm = mk('cpu')
print('Modello %s su %s' % (nm, dev), flush=True)
r = subprocess.run(['ffmpeg', '-v', 'error', '-nostdin', '-i', video, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True)
if r.returncode != 0 or len(r.stdout) < 64000: print('ERRORE audio: ' + r.stderr.decode('utf-8', 'replace')[-200:]); sys.exit(1)
a16 = np.frombuffer(r.stdout, dtype=np.float32)
prompt = 'Live di trading in italiano. Termini: Parabolic SAR, SAR, Stop and Reverse, Bardolla, ABTG, EA, Expert Advisor, MetaTrader, medie mobili, EMA, take profit, stop loss, breakout, DAX, Nasdaq, oro, XAUUSD, candela, pip, punti.'
t0 = time.time()
it, info = model.transcribe(a16, language='it', vad_filter=True, beam_size=(5 if dev == 'cuda' else 1), condition_on_previous_text=False, initial_prompt=prompt)
segs = []; ultimo = 0
for s in it:
    segs.append((s.start, s.end, s.text.strip()))
    if s.end - ultimo > 300: ultimo = s.end; print('  %s di %s (%.0f min trascorsi)' % (tc(s.end), tc(info.duration), (time.time() - t0) / 60), flush=True)
with open(os.path.join(out, 'trascrizione.srt'), 'w', encoding='utf-8') as fh:
    for i, (s, e, t) in enumerate(segs, 1): fh.write('%d\n%s,000 --> %s,000\n%s\n\n' % (i, tc(s), tc(e), t))
with open(os.path.join(out, 'trascrizione.txt'), 'w', encoding='utf-8') as fh:
    fh.write('# %s | durata %s | modello %s su %s\n' % (os.path.basename(video), tc(info.duration), nm, dev))
    for s, e, t in segs: fh.write('[%s] %s\n' % (tc(s), t))
print('Trascrizione finita in %.0f min: %d segmenti.' % ((time.time() - t0) / 60, len(segs)))
'@
    Set-Content -LiteralPath $pyf -Value $code -Encoding UTF8
    Write-Host 'Trascrizione: parto (puo richiedere da pochi minuti a un paio di ore, dipende dalla durata e dalla GPU).' -ForegroundColor Green
    & $py $pyf $v.FullName $out $Modello
  }
}
# --- 3) attendo i fotogrammi e preparo la panoramica (un fotogramma ogni 30 s, 12 per foglio = 6 minuti a foglio)
$nfr=0
if($pf){ Write-Host 'Attendo la fine dei fotogrammi...' -ForegroundColor Yellow; $pf.WaitForExit(); $nfr=@(Get-ChildItem -LiteralPath $fr -Filter f_*.jpg -ErrorAction SilentlyContinue).Count; Write-Host ('Fotogrammi estratti: ' + $nfr) -ForegroundColor Green }
$pan=Join-Path $out 'panoramica'
if($nfr -gt 0){
  New-Item -ItemType Directory -Force -Path $pan | Out-Null; Get-ChildItem -LiteralPath $pan -Filter *.jpg -ErrorAction SilentlyContinue | Remove-Item -Force -ErrorAction SilentlyContinue
  $k=[int][Math]::Max(1,[Math]::Round(30/$Passo))
  & $ff -y -loglevel error -framerate 1 -i (Join-Path $fr 'f_%05d.jpg') -vf ('fps=1/' + $k + ',scale=480:-2,tile=4x3') -q:v 4 (Join-Path $pan 'pan_%03d.jpg')
}
$npan=@(Get-ChildItem -LiteralPath $pan -Filter *.jpg -ErrorAction SilentlyContinue).Count
$ind=@('Video: ' + $v.FullName,'Durata: ' + (Tc $dur),'Fotogrammi: ' + $nfr + ' in ' + $fr + ' (uno ogni ' + $Passo + ' s; f_NNNNN = secondo NNNNN x ' + $Passo + ')','Panoramica: ' + $npan + ' fogli in ' + $pan + ': un fotogramma ogni ' + (30) + ' s, 12 per foglio (sinistra-destra, alto-basso) = 6 minuti a foglio; pan_001 = 00:00-06:00, pan_002 = 06:00-12:00, ecc.','Per i minuti importanti rilancia la riga con -Da hh:mm:ss -A hh:mm:ss: fogli 3x3 ogni ' + $Passo + ' s.')
$ind | Set-Content -LiteralPath (Join-Path $out 'INDICE.txt') -Encoding UTF8
$tmp=Join-Path $env:TEMP ('zip_' + $nome + '_' + $stamp); New-Item -ItemType Directory -Force -Path $tmp | Out-Null
foreach($f in @('trascrizione.txt','trascrizione.srt','INDICE.txt')){ $p=Join-Path $out $f; if(Test-Path -LiteralPath $p){ Copy-Item -LiteralPath $p -Destination $tmp -Force } }
if($npan -gt 0){ Copy-Item -LiteralPath $pan -Destination (Join-Path $tmp 'panoramica') -Recurse -Force }
$z=Join-Path $rd ('LIVE_' + $nome + '_' + $stamp + '.zip'); Compress-Archive -Path (Join-Path $tmp '*') -DestinationPath $z -Force; Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue
$mb=[Math]::Round((Get-Item $z).Length/1MB,1)
Write-Host ('FINITO. Zip ' + $mb + ' MB (trascrizione + panoramica).' + $(if($mb -gt 30){' SOPRA 30 MB: dimmelo, divido lo zip.'}else{''})) -ForegroundColor Green
Write-Host ('Resta sul PC (non allegare): ' + $fr + ' con tutti i fotogrammi, uno ogni ' + $Passo + ' s.') -ForegroundColor Green
Giallo $z
