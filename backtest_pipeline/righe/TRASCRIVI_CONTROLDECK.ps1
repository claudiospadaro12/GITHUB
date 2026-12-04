# MARCATORE_CONTROLDECK_TESTO_v1
# Trascrive in TESTO i 4 video della formazione Control Deck (zip o cartella sul Desktop, nome con 'control'). Whisper locale, nessun upload. Riprende da dove si era fermato. Non tocca MT5, conti, VPS.
param([string]$Modello='auto',[double]$MaxOre=0,[switch]$SoloZip,[string]$RootE='')
$ErrorActionPreference='Continue'
$desk=[Environment]::GetFolderPath('Desktop'); $out=Join-Path $desk 'ABTG_CONTROLDECK_TESTI'; New-Item -ItemType Directory -Force -Path $out | Out-Null
function Fai-Zip { $rd=Join-Path $desk 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $rd | Out-Null; $z=Join-Path $rd ('CONTROLDECK_TESTI_' + (Get-Date -Format 'yyyyMMdd_HHmm') + '.zip'); Compress-Archive -Path (Join-Path $out '*') -DestinationPath $z -Force; Write-Host ''; Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow; Write-Host $z -ForegroundColor Black -BackgroundColor Yellow; Write-Host ('(Resta sul PC: ' + $out + ' con un .txt e un .srt per ogni video)') -ForegroundColor Black -BackgroundColor Yellow; try { Start-Process explorer.exe -ArgumentList ('/select,"' + $z + '"') } catch { } }
if($SoloZip){ Fai-Zip; return }
if(-not $RootE){ $it=Get-ChildItem $desk -Force | Where-Object { $_.Name -match 'control' -and $_.Name -notmatch '^ABTG_|TESTI|^CONTROL_DECK_VIDEO$' -and ($_.PSIsContainer -or $_.Extension -eq '.zip') } | Sort-Object LastWriteTime -Descending | Select-Object -First 1
  if(-not $it){ Write-Host 'MI FERMO: sul Desktop non trovo uno zip o una cartella con control nel nome. Elenco zip/cartelle del Desktop:' -ForegroundColor Red; Get-ChildItem $desk | Select-Object Name; return }
  if($it.PSIsContainer){ $RootE=$it.FullName } else { $RootE=Join-Path $desk 'CONTROL_DECK_VIDEO'; if(-not (Get-ChildItem -LiteralPath $RootE -Filter *.mp4 -Recurse -ErrorAction SilentlyContinue)){ Write-Host ('Estraggo ' + $it.Name + ' (circa 385 MB)...') -ForegroundColor Yellow; Expand-Archive -LiteralPath $it.FullName -DestinationPath $RootE -Force }
    $m=Get-ChildItem -LiteralPath $RootE -Filter *.mp4 -Recurse | Select-Object -First 1; if($m){ $RootE=$m.DirectoryName } } }
if(-not (Test-Path -LiteralPath $RootE)){ Write-Host ('MI FERMO: cartella non trovata: ' + $RootE) -ForegroundColor Red; return }
Write-Host ('Video in: ' + $RootE) -ForegroundColor Green
# 1) Python 3.10-3.13 (Whisper non ha ancora le ruote per la 3.14)
function Trova-Py { foreach($v in @('3.12','3.13','3.11','3.10')){ $n=$v.Replace('.',''); foreach($c in @((Join-Path $env:LOCALAPPDATA ('Programs\Python\Python' + $n + '\python.exe')),(Join-Path $env:ProgramFiles ('Python' + $n + '\python.exe')))){ if(Test-Path -LiteralPath $c){ return $c } } if(Get-Command py -ErrorAction SilentlyContinue){ $t=& py ('-' + $v) -c "import sys;print(sys.executable)" 2>$null; if($LASTEXITCODE -eq 0 -and $t){ return ($t | Select-Object -First 1) } } } return $null }
$py=Trova-Py
if(-not $py){ Write-Host 'Python 3.12 non trovato: lo installo con winget (circa 1 minuto)...' -ForegroundColor Yellow; winget install --id Python.Python.3.12 -e --silent --accept-package-agreements --accept-source-agreements; $py=Trova-Py }
if(-not $py){ Write-Host 'MI FERMO: Python 3.12 non installato. Lancia: winget install Python.Python.3.12  poi chiudi e riapri PowerShell e rilancia la riga.' -ForegroundColor Red; return }
Write-Host ('Python: ' + $py) -ForegroundColor Green
& $py -c "import faster_whisper" 2>$null
if($LASTEXITCODE -ne 0){ Write-Host 'Installo faster-whisper (pip, circa 200 MB)...' -ForegroundColor Yellow; & $py -m pip install --quiet --upgrade pip; & $py -m pip install --quiet faster-whisper; & $py -c "import faster_whisper" 2>$null; if($LASTEXITCODE -ne 0){ Write-Host 'MI FERMO: faster-whisper non si installa. Mandami lo screenshot.' -ForegroundColor Red; return } }
# 2) il programma di trascrizione
$pyf=Join-Path $out 'trascrivi_controldeck.py'
$code=@'
import sys, os, re, time, csv, subprocess, datetime, argparse, ctypes
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('--modello', default='auto'); ap.add_argument('--max-ore', type=float, default=0); ap.add_argument('--root', action='append')
a = ap.parse_args()
try: ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)
except Exception: pass
def tc(t): t = int(t); return '%02d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60)
files = []
for root in a.root:
    tag = os.path.basename(root.rstrip('\\')).replace('LIVE ', '').strip()
    for n in os.listdir(root):
        if not n.lower().endswith('.mp4'): continue
        p = os.path.join(root, n); sz = os.path.getsize(p)
        if sz < 30 * 1024 * 1024: continue
        if not n.lower().endswith('_fixed.mp4') and os.path.exists(os.path.join(root, n[:-4] + '_fixed.mp4')): continue
        m = re.search(r'20\d\d-\d\d-\d\d', n)
        d = m.group(0) if m else datetime.date.fromtimestamp(os.path.getmtime(p)).isoformat()
        prio = 0 if re.search(r'pianifica|workshop|webinar|era dei mercato|super emiliano', n, re.I) else 1
        lab = tag + '_' + re.sub(r'[^A-Za-z0-9]+', '_', os.path.splitext(n)[0]).strip('_')[:80]
        files.append(dict(p=p, n=n, sz=sz, date=d, prio=prio, lab=lab, tag=tag))
files.sort(key=lambda x: (x['prio'], x['date'], x['tag']))
from faster_whisper import WhisperModel
def mk(dev):
    if dev == 'cuda': nm = a.modello if a.modello != 'auto' else 'medium'; return WhisperModel(nm, device='cuda', compute_type='float16'), 'cuda', nm
    nm = a.modello if a.modello != 'auto' else 'small'; return WhisperModel(nm, device='cpu', compute_type='int8'), 'cpu', nm
def audio(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-nostdin', '-i', p, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True)
    if r.returncode != 0 or len(r.stdout) < 64000: raise RuntimeError('ffmpeg: ' + r.stderr.decode('utf-8', 'replace')[-200:])
    return np.frombuffer(r.stdout, dtype=np.float32)
dev = 'cpu'
try:
    if subprocess.run(['nvidia-smi'], capture_output=True).returncode == 0: dev = 'cuda'
except Exception: pass
try: model, dev, nm = mk(dev)
except Exception as e:
    print('GPU non utilizzabile (%s): uso la CPU' % str(e)[:80]); model, dev, nm = mk('cpu')
print('Modello %s su %s. File da fare: %d' % (nm, dev, len(files)))
prog = os.path.join(a.out, 'progresso.csv'); err = os.path.join(a.out, 'errori.txt')
if not os.path.exists(prog): open(prog, 'w', encoding='utf-8').write('file,durata_min,secondi,volte_tempo_reale,modello,dispositivo\n')
if os.path.exists(err): os.replace(err, err + '.vecchio')
consec = 0
t0 = time.time(); done_n = 0; done_mb = 0.0; done_s = 0.0
tot_mb = sum(f['sz'] for f in files) / 1048576.0
for k, f in enumerate(files, 1):
    txt = os.path.join(a.out, f['lab'] + '.txt')
    if os.path.exists(txt): continue
    if a.max_ore and (time.time() - t0) / 3600.0 > a.max_ore: print('Limite di ore raggiunto: mi fermo (rilancia la riga per continuare).'); break
    print('\n[%d/%d] %s (%d MB)' % (k, len(files), f['n'], f['sz'] // 1048576))
    s0 = time.time()
    for tentativo in (1, 2):
        try:
            segs = []
            a16 = audio(f['p'])
            it, info = model.transcribe(a16, language='it', vad_filter=True, beam_size=(5 if dev == 'cuda' else 1), condition_on_previous_text=False)
            ultimo = 0
            for s in it:
                segs.append((s.start, s.end, s.text.strip()))
                if s.end - ultimo > 600: ultimo = s.end; print('  %s di %s' % (tc(s.end), tc(info.duration)), flush=True)
            break
        except Exception as e:
            msg = str(e)
            if tentativo == 1 and dev == 'cuda' and re.search(r'cuda|cublas|cudnn', msg, re.I):
                print('  GPU in errore: passo alla CPU'); model, dev, nm = mk('cpu'); continue
            open(err, 'a', encoding='utf-8').write('%s | %s\n' % (f['n'], msg[:300])); print('  ERRORE: %s' % msg[:120]); segs = None; break
    if segs is None:
        consec += 1
        if consec >= 3: print('\nMI FERMO: 3 errori di fila, c e un problema generale. Guarda errori.txt e mandami lo screenshot.'); break
        continue
    consec = 0
    dur = info.duration; sec = time.time() - s0
    with open(os.path.join(a.out, f['lab'] + '.srt'), 'w', encoding='utf-8') as fh:
        for i, (s, e, t) in enumerate(segs, 1): fh.write('%d\n%s,000 --> %s,000\n%s\n\n' % (i, tc(s), tc(e), t))
    tmp = txt + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as fh:
        fh.write('# %s | durata %s | registrata %s\n' % (f['n'], tc(dur), f['date']))
        for s, e, t in segs: fh.write('[%s] %s\n' % (tc(s), t))
    os.replace(tmp, txt)
    with open(prog, 'a', encoding='utf-8') as fh: fh.write('"%s",%.1f,%.0f,%.2f,%s,%s\n' % (f['n'], dur / 60.0, sec, dur / max(sec, 1), nm, dev))
    done_n += 1; done_mb += f['sz'] / 1048576.0; done_s += sec
    resto_mb = sum(x['sz'] for x in files[k:] if not os.path.exists(os.path.join(a.out, x['lab'] + '.txt'))) / 1048576.0
    print('  fatto in %.0f min (%.1fx il tempo reale). Restano circa %.1f GB: stima %.1f ore' % (sec / 60.0, dur / max(sec, 1), resto_mb / 1024.0, resto_mb * (done_s / done_mb) / 3600.0))
print('\nFINITO o fermato: %d file trascritti in questa corsa.' % done_n)
'@
Set-Content -LiteralPath $pyf -Value $code -Encoding UTF8
Write-Host 'Parto. Puoi chiudere la finestra quando vuoi: rilanciando la riga riprende dai file non ancora fatti.' -ForegroundColor Green
$arg=@($pyf,$out,'--modello',$Modello,'--root',$RootE); if($MaxOre -gt 0){ $arg += @('--max-ore',$MaxOre) }
& $py @arg
Fai-Zip
