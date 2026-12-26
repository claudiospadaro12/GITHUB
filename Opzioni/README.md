# Opzioni - analisi delle live di trading in opzioni

Pipeline: video -> un fotogramma ogni 2 secondi + audio WAV + trascrizione italiana con timestamp -> analisi di Claude (report, playbook).

## Cartelle
| Cartella | Contenuto |
|---|---|
| `video_input/` | qui metti i file `.mp4` / `.mkv` / `.mov` delle live |
| `output_analisi/<nome_live>/frames/` | `frame_0000.jpg`, `frame_0001.jpg`... (`frame_NNNN` = secondo NNNN x 2) |
| `output_analisi/<nome_live>/trascrizione/` | `trascrizione.txt` (con `[HH:MM:SS \| frame_NNNN]`), `trascrizione.srt`, `segmenti_dubbi.csv`, `audio.wav` |
| `output_analisi/<nome_live>/report/` | il report Markdown che scrive Claude |
| `scripts/` | `analizza_live.ps1` (pipeline), `trascrivi.py` (trascrizione) |
| `playbook/` | `regole_estratte.md`, `checklist_operativa.md`, `glossario.md` |
| `diario_operazioni/` | `diario_TEMPLATE.csv` (simulazioni e trade reali) |

## Prima volta (una sola volta, se mancano)
Lo script controlla da solo e ti stampa il comando esatto se manca qualcosa. I comandi sono:
```powershell
winget install --id Gyan.FFmpeg -e            # ffmpeg (poi chiudi e riapri PowerShell)
winget install --id Python.Python.3.12 -e     # Python 3.12 (Whisper non ha ancora pacchetti per le versioni piu recenti)
py -3.12 -m pip install faster-whisper        # trascrizione
```

## Processare una nuova live
```powershell
cd <percorso della repository>\Opzioni
copy "C:\percorso\della\live.mp4" .\video_input\

# tutti i video NUOVI in video_input\
powershell -ExecutionPolicy Bypass -File .\scripts\analizza_live.ps1

# oppure tutti i video NUOVI di una cartella a scelta (senza copiarli)
powershell -ExecutionPolicy Bypass -File .\scripts\analizza_live.ps1 -Cartella "C:\percorso\delle\live"

# oppure UN solo video
powershell -ExecutionPolicy Bypass -File .\scripts\analizza_live.ps1 -Video "C:\percorso\della\live.mp4"
```
Opzioni utili: `-Modello small` (piu veloce, meno preciso; di default `medium` su CPU, `large-v3` con GPU Nvidia), `-NoTesto` (solo fotogrammi), `-NoFoto` (solo trascrizione), `-Forza` (rifa tutto). Un video gia completato viene saltato.

A fine corsa lo script mostra: numero di fotogrammi, durata, percorso della trascrizione e nome della cartella pronta per l'analisi. Spazio: circa 0,5 GB di fotogrammi per ora di video.

## Chiedermi l'analisi
Scrivimi, per esempio:
> Analizza la live `<nome_cartella>` in `output_analisi` e scrivi il report in `report/`.

Leggo trascrizione e fotogrammi incrociando i secondi, scrivo il report e aggiorno `playbook/regole_estratte.md`. Se lavori con Claude in cloud (che non vede il tuo PC), allega `trascrizione.txt` e i fotogrammi dei minuti che contano (o uno zip della cartella della live): i video, i fotogrammi e l'audio non vanno su GitHub (`.gitignore`).
