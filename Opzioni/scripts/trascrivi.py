# trascrivi.py - trascrizione in italiano con timestamp (faster-whisper) di un file WAV 16 kHz mono.
# Uso: python trascrivi.py <audio.wav> <cartella_trascrizione> <modello|auto> <lingua> <passo_fotogrammi_s>
# Scrive: trascrizione.txt ([HH:MM:SS | frame_NNNN] testo), trascrizione.srt, segmenti_dubbi.csv.
import sys, os, time, csv, wave, subprocess
import numpy as np

wav, out, modello, lingua, passo = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5])

def tc(t):
    t = int(t)
    return '%02d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60)

def srt_tc(t):
    ms = int(round(t * 1000))
    return '%02d:%02d:%02d,%03d' % (ms // 3600000, ms % 3600000 // 60000, ms % 60000 // 1000, ms % 1000)

def frame(t):
    return 'frame_%04d' % int(t // passo)

try:
    import ctypes
    ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)   # evita lo standby durante la trascrizione
except Exception:
    pass

from faster_whisper import WhisperModel

dev = 'cpu'
try:
    if subprocess.run(['nvidia-smi'], capture_output=True).returncode == 0:
        dev = 'cuda'
except Exception:
    pass

def crea(d):
    if d == 'cuda':
        nm = modello if modello != 'auto' else 'large-v3'
        return WhisperModel(nm, device='cuda', compute_type='float16'), 'cuda', nm
    nm = modello if modello != 'auto' else 'medium'
    return WhisperModel(nm, device='cpu', compute_type='int8'), 'cpu', nm

try:
    model, dev, nm = crea(dev)
except Exception as e:
    print('GPU non utilizzabile (%s): uso la CPU' % str(e)[:80])
    model, dev, nm = crea('cpu')
print('Modello %s su %s' % (nm, dev), flush=True)

# lettura diretta del WAV (16 kHz, mono, PCM 16 bit): nessuna dipendenza da PyAV
with wave.open(wav, 'rb') as w:
    if w.getframerate() != 16000 or w.getnchannels() != 1 or w.getsampwidth() != 2:
        print('ERRORE: il WAV deve essere 16 kHz mono 16 bit')
        sys.exit(1)
    audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
if len(audio) < 16000:
    print('ERRORE: audio vuoto o troppo corto')
    sys.exit(1)

prompt = ('Live di trading in opzioni, in italiano. Termini: opzioni, call, put, strike, scadenza, DTE, premio, '
          'delta, gamma, theta, vega, volatilita implicita, IV, IV Rank, VIX, SPX, SPY, QQQ, 0DTE, '
          'credit spread, debit spread, vertical, iron condor, iron butterfly, butterfly, straddle, strangle, '
          'calendar, diagonal, covered call, cash secured put, wheel, rolling, assegnazione, margine, '
          'open interest, bid, ask, mid, limit order, stop loss, break even, probabilita di profitto, massima perdita.')
t0 = time.time()
it, info = model.transcribe(audio, language=lingua, vad_filter=True, beam_size=5,
                            condition_on_previous_text=False, initial_prompt=prompt)
segs = []
ultimo = 0
for s in it:
    dub = (s.avg_logprob < -1.0) or (s.no_speech_prob > 0.6) or (s.compression_ratio > 2.4)
    segs.append((s.start, s.end, s.text.strip(), s.avg_logprob, s.no_speech_prob, s.compression_ratio, dub))
    if s.end - ultimo > 300:
        ultimo = s.end
        print('  %s di %s (%.0f min trascorsi)' % (tc(s.end), tc(info.duration), (time.time() - t0) / 60), flush=True)

with open(os.path.join(out, 'trascrizione.srt'), 'w', encoding='utf-8') as fh:
    for i, x in enumerate(segs, 1):
        fh.write('%d\n%s --> %s\n%s\n\n' % (i, srt_tc(x[0]), srt_tc(x[1]), x[2]))
with open(os.path.join(out, 'trascrizione.txt'), 'w', encoding='utf-8') as fh:
    fh.write('# durata %s | modello %s su %s | un fotogramma ogni %g s: frame_NNNN = secondo NNNN x %g | [dubbio] = da riascoltare\n' % (tc(info.duration), nm, dev, passo, passo))
    for x in segs:
        fh.write('[%s | %s] %s%s\n' % (tc(x[0]), frame(x[0]), x[2], ' [dubbio]' if x[6] else ''))
nd = 0
with open(os.path.join(out, 'segmenti_dubbi.csv'), 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh, delimiter=';')
    w.writerow(['inizio', 'frame', 'fine', 'avg_logprob', 'no_speech', 'compressione', 'testo'])
    for x in segs:
        if x[6]:
            nd += 1
            w.writerow([tc(x[0]), frame(x[0]), tc(x[1]), '%.2f' % x[3], '%.2f' % x[4], '%.2f' % x[5], x[2]])
print('Trascrizione finita in %.0f min: %d segmenti, %d dubbi.' % ((time.time() - t0) / 60, len(segs), nd))
