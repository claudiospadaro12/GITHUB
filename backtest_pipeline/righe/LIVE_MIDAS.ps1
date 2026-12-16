# MARCATORE_LIVE_MIDAS_v1
# LIVE_MIDAS v1.00 - SOLA LETTURA su UN video (la live Midas del 10/12/2026 sul Desktop): trascrizione accurata (Whisper locale, vocabolario di trading, segmenti dubbi segnalati) + fotogrammi ogni 2 secondi + panoramica leggera. Non modifica il video, non tocca MT5, conti, VPS.
# Uso normale: cerca sul Desktop (e Video/Download) il video con '10.Dicembre' nel nome o data 10/12/2026 o 'midas' nel nome (oppure -Video "percorso"), estrae i fotogrammi (uno ogni -Passo secondi) in una cartella sul Desktop, trascrive, fa i fogli di panoramica e zippa SOLO testo + panoramica (leggero).
# Uso 'da-a': -Da 00:10:00 -A 00:20:00 produce solo fogli 3x3 (9 fotogrammi ogni 3 s) di quell'intervallo, da mandare alla chat.
param([string]$Video='',[string]$Cerca='midas',[string]$Data='2026-12-10',[string]$Radice='',[string]$Modello='auto',[int]$Passo=2,[string]$Da='',[string]$A='',[switch]$NoTesto,[switch]$NoFoto)
$ErrorActionPreference='Continue'
function Norm($s){ ($s.ToLowerInvariant() -replace '[^a-z0-9]','') }
function Sec($t){ $p=$t.Split(':'); if($p.Count -eq 3){ [int]$p[0]*3600+[int]$p[1]*60+[int]$p[2] } elseif($p.Count -eq 2){ [int]$p[0]*60+[int]$p[1] } else { [int]$p[0] } }
function Tc($s){ $s=[int]$s; ('{0:00}:{1:00}:{2:00}' -f [Math]::Floor($s/3600),[Math]::Floor(($s%3600)/60),($s%60)) }
Write-Host 'LIVE_MIDAS: sola lettura, il video non viene modificato.' -ForegroundColor Cyan
# --- ffmpeg / ffprobe
$ff=(Get-Command ffmpeg -ErrorAction SilentlyContinue).Source
if(-not $ff){ $c=@(Get-ChildItem -Path "$env:LOCALAPPDATA\Microsoft\WinGet\Packages",'C:\ffmpeg','C:\Program Files\ffmpeg' -Recurse -Filter ffmpeg.exe -ErrorAction SilentlyContinue | Select-Object -First 1); if($c.Count){ $ff=$c[0].FullName } }
if(-not $ff){ Write-Host 'MI FERMO: ffmpeg non trovato (winget install Gyan.FFmpeg, poi riapri PowerShell). Nessun file toccato.' -ForegroundColor Red; return }
$fp=Join-Path (Split-Path $ff) 'ffprobe.exe'; if(-not (Test-Path -LiteralPath $fp)){ $g=(Get-Command ffprobe -ErrorAction SilentlyContinue).Source; if($g){ $fp=$g } }
# --- il video
$desk=[Environment]::GetFolderPath('Desktop')
if($Video -ne ''){
  if(-not (Test-Path -LiteralPath $Video)){ Write-Host ('MI FERMO: file non trovato: ' + $Video) -ForegroundColor Red; return }
  $v=Get-Item -LiteralPath $Video
} else {
  $roots=@(); if($Radice -ne ''){ $roots=@($Radice) } else { $roots=@($desk,(Join-Path $env:USERPROFILE 'Videos'),(Join-Path $env:USERPROFILE 'Downloads')) }
  $dd=[datetime]::ParseExact($Data,'yyyy-MM-dd',[Globalization.CultureInfo]::InvariantCulture)
  $pat=@($dd.ToString('yyyy-MM-dd'),$dd.ToString('yyyyMMdd'),$dd.ToString('dd-MM-yyyy'),$dd.ToString('dd_MM_yyyy'),$dd.ToString('yyyy.MM.dd'),$dd.ToString('yyyy_MM_dd'))
  $all=@(); foreach($r in $roots){ if(Test-Path -LiteralPath $r){ $all += @(Get-ChildItem -LiteralPath $r -Recurse -Depth 4 -File -ErrorAction SilentlyContinue | Where-Object { $_.Extension -match '^\.(mp4|mov|mkv|webm|m4v|avi)$' -and $_.FullName -notmatch 'ABTG_LIVE_|ABTG_MIDAS|ABTG_RISULTATI|\\fotogrammi\\' }) } }
  $all=@($all | Sort-Object FullName -Unique)
  $fx=@($all | Where-Object { $_.BaseName -match '_fixed$' }); $sel=@(); foreach($x in $all){ if($x.BaseName -notmatch '_fixed$' -and ($fx | Where-Object { $_.BaseName -eq ($x.BaseName + '_fixed') })){ continue }; $sel += $x }
  $key=Norm $Cerca
  $pn=@($sel | Where-Object { $nn=(Norm $_.BaseName); $nn.Contains($key) -or $nn.Contains('mida') })
  $pd=@($sel | Where-Object { $f=$_; $f.BaseName -match '(^|[^0-9])10[\s._-]*dicembre' -or ($pat | Where-Object { $f.BaseName.Contains($_) }).Count -gt 0 -or $f.LastWriteTime.Date -eq $dd.Date -or $f.CreationTime.Date -eq $dd.Date })
  $both=@($pn | Where-Object { $f=$_; $pd | Where-Object { $_.FullName -eq $f.FullName } })
  $v=$null
  if($both.Count -eq 1){ $v=$both[0] } elseif($pn.Count -eq 1){ $v=$pn[0] } elseif($pn.Count -eq 0 -and $pd.Count -eq 1){ $v=$pd[0] }
  if(-not $v){
    Write-Host ('MI FERMO: non riesco a scegliere da sola il video (nome "' + $Cerca + '" / data ' + $Data + '). Candidati:') -ForegroundColor Red
    $show=@($both + $pn + $pd | Sort-Object FullName -Unique); if(-not $show.Count){ $show=@($sel | Sort-Object LastWriteTime -Descending | Select-Object -First 15) }
    $show | ForEach-Object { Write-Host ('  ' + $_.FullName + '  (' + [Math]::Round($_.Length/1MB) + ' MB, ' + $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm') + ')') }
    Write-Host 'Rilancia indicando il file: la riga accetta -Video "percorso completo" (copialo dall elenco sopra).' -ForegroundColor Yellow; return
  }
}
$dur=0; if(Test-Path -LiteralPath $fp){ $d=(& $fp -v error -show_entries format=duration -of default=nw=1:nk=1 $v.FullName 2>$null | Select-Object -First 1); [double]::TryParse(("$d").Replace(',','.'),[Globalization.NumberStyles]::Float,[Globalization.CultureInfo]::InvariantCulture,[ref]$dur) | Out-Null }
Write-Host ('Video: ' + $v.FullName + ' | ' + [Math]::Round($v.Length/1MB) + ' MB | durata ' + (Tc $dur)) -ForegroundColor Green
$nome='MIDAS'; $out=Join-Path $desk ('ABTG_LIVE_' + $nome); New-Item -ItemType Directory -Force -Path $out | Out-Null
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
  $args1='-y -loglevel error -i "' + $v.FullName + '" -vf fps=1/' + $Passo + ',scale=1280:-2 -q:v 4 -start_number 0 "' + (Join-Path $fr 'f_%05d.jpg') + '"'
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
import sys, os, time, subprocess, ctypes, csv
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
    if d == 'cuda': nm = modello if modello != 'auto' else 'large-v3'; return WhisperModel(nm, device='cuda', compute_type='float16'), 'cuda', nm
    nm = modello if modello != 'auto' else 'medium'; return WhisperModel(nm, device='cpu', compute_type='int8'), 'cpu', nm
try: model, dev, nm = mk(dev)
except Exception as e:
    print('GPU non utilizzabile (%s): uso la CPU' % str(e)[:80]); model, dev, nm = mk('cpu')
print('Modello %s su %s' % (nm, dev), flush=True)
r = subprocess.run(['ffmpeg', '-v', 'error', '-nostdin', '-i', video, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True)
if r.returncode != 0 or len(r.stdout) < 64000: print('ERRORE audio: ' + r.stderr.decode('utf-8', 'replace')[-200:]); sys.exit(1)
a16 = np.frombuffer(r.stdout, dtype=np.float32)
prompt = 'Live di trading in italiano sulla strategia Midas (o Mida). Termini: Midas, Mida, DAX, Nasdaq, S&P 500, Dow Jones, oro, XAUUSD, EURUSD, ORB, VWAP, Bulge, Breaking Band, media mobile, EMA, Supertrend, ATR, stop loss, take profit, break even, trailing, pip, punti, candela, timeframe, M1, M5, M15, H1, H4, apertura, chiusura, range, massimo, minimo, ordine pendente, buy stop, sell stop, MetaTrader, Expert Advisor.'
t0 = time.time()
it, info = model.transcribe(a16, language='it', vad_filter=True, beam_size=5, condition_on_previous_text=False, initial_prompt=prompt)
segs = []; ultimo = 0
for s in it:
    dub = (s.avg_logprob < -1.0) or (s.no_speech_prob > 0.6) or (s.compression_ratio > 2.4)
    segs.append((s.start, s.end, s.text.strip(), s.avg_logprob, s.no_speech_prob, s.compression_ratio, dub))
    if s.end - ultimo > 300: ultimo = s.end; print('  %s di %s (%.0f min trascorsi)' % (tc(s.end), tc(info.duration), (time.time() - t0) / 60), flush=True)
with open(os.path.join(out, 'trascrizione.srt'), 'w', encoding='utf-8') as fh:
    for i, x in enumerate(segs, 1): fh.write('%d\n%s,000 --> %s,000\n%s\n\n' % (i, tc(x[0]), tc(x[1]), x[2]))
with open(os.path.join(out, 'trascrizione.txt'), 'w', encoding='utf-8') as fh:
    fh.write('# %s | durata %s | modello %s su %s | [dubbio] = segmento da riascoltare\n' % (os.path.basename(video), tc(info.duration), nm, dev))
    for x in segs: fh.write('[%s] %s%s\n' % (tc(x[0]), x[2], ' [dubbio]' if x[6] else ''))
with open(os.path.join(out, 'segmenti_dubbi.csv'), 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh, delimiter=';'); w.writerow(['inizio', 'fine', 'avg_logprob', 'no_speech', 'compressione', 'testo'])
    nd = 0
    for x in segs:
        if x[6]: nd += 1; w.writerow([tc(x[0]), tc(x[1]), '%.2f' % x[3], '%.2f' % x[4], '%.2f' % x[5], x[2]])
print('Trascrizione finita in %.0f min: %d segmenti, %d dubbi.' % ((time.time() - t0) / 60, len(segs), nd))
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
foreach($f in @('trascrizione.txt','trascrizione.srt','segmenti_dubbi.csv','INDICE.txt')){ $p=Join-Path $out $f; if(Test-Path -LiteralPath $p){ Copy-Item -LiteralPath $p -Destination $tmp -Force } }
if($npan -gt 0){ Copy-Item -LiteralPath $pan -Destination (Join-Path $tmp 'panoramica') -Recurse -Force }
$z=Join-Path $rd ('LIVE_' + $nome + '_' + $stamp + '.zip'); Compress-Archive -Path (Join-Path $tmp '*') -DestinationPath $z -Force; Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue
$mb=[Math]::Round((Get-Item $z).Length/1MB,1)
Write-Host ('FINITO. Zip ' + $mb + ' MB (trascrizione + panoramica).' + $(if($mb -gt 30){' SOPRA 30 MB: dimmelo, divido lo zip.'}else{''})) -ForegroundColor Green
Write-Host ('Resta sul PC (non allegare): ' + $fr + ' con tutti i fotogrammi, uno ogni ' + $Passo + ' s.') -ForegroundColor Green
Giallo $z
