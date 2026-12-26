# MARCATORE_IDX_GIORNALIERO_v1
# SOLA LETTURA dei dati: legge i file IDX_<TAG>_<anno>.csv (DAX, DOW, NDX, SPX; M1 Dukascopy scaricati da DUKA_INDICI_COMPLETO, in Common\Files)
# e ne ricava un riassunto GIORNALIERO (UTC): data, righe, prima e ultima barra, open/high/low/close. Crea uno zip piccolo in Desktop\ABTG_RISULTATI.
# Non tocca MT5 ne i file originali. Con MT5 aperto o chiuso, indifferente. Serve Python 3 (il launcher py o python).
$ErrorActionPreference='Continue'; $INV=[Globalization.CultureInfo]::InvariantCulture
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
function Fermo($m){ Write-Host ''; Write-Host ('FERMO: ' + $m) -ForegroundColor Red; return }
$PYPIN='b56cac62aaddc12354ea267d5e6822822fd99456'; $PYSHA='5F33F2BC9426455FD24C952CA8ACBBEDA306A5B1D5F1955DDF3CD99471FB78EF'
$cf=Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files'
$n=@(Get-ChildItem -LiteralPath $cf -Filter 'IDX_*_*.csv' -File -ErrorAction SilentlyContinue).Count
if($n -eq 0){ Fermo ('non trovo IDX_<TAG>_<anno>.csv in ' + $cf + ': sono i file della riga DUKA_INDICI_COMPLETO; se sono su un altro PC lancia la riga li.'); return }
Write-Host ('File IDX trovati: ' + $n) -ForegroundColor Green
$py=$null
foreach($c in @('py','python','python3')){ $g=Get-Command $c -ErrorAction SilentlyContinue; if($g){ $py=$g.Source; break } }
if(-not $py){ Fermo 'Python non trovato (py/python).'; return }
$stamp=(Get-Date).ToString('yyyyMMdd_HHmmss',$INV)
$W=Join-Path $env:TEMP ('idx_giorn_' + $stamp); New-Item -ItemType Directory -Force -Path $W | Out-Null
$script=Join-Path $W 'idx_giornaliero.py'
irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PYPIN + '/backtest_pipeline/idx_giornaliero.py?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $script
$H=(Get-FileHash -LiteralPath $script -Algorithm SHA256).Hash.ToUpperInvariant()
if($H -ne $PYSHA){ Fermo ('SHA256 dello script diverso: ' + $H); return }
$out=Join-Path $W 'out'
if((Split-Path $py -Leaf) -ieq 'py.exe'){ & $py -3 -I $script $cf $out 2>&1 | ForEach-Object { Write-Host $_ } } else { & $py -I $script $cf $out 2>&1 | ForEach-Object { Write-Host $_ } }
$files=@(Get-ChildItem -LiteralPath $out -Filter 'IDX_GIORNALIERO_*.csv' -File -ErrorAction SilentlyContinue)
if($files.Count -eq 0){ Fermo 'nessun file prodotto.'; return }
$desk=[Environment]::GetFolderPath('Desktop'); $od=Join-Path $desk 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$zip=Join-Path $od ('IDX_GIORNALIERO_' + $stamp + '.zip')
Compress-Archive -Path ($files | ForEach-Object { $_.FullName }) -DestinationPath $zip -Force
$mb=[math]::Round((Get-Item -LiteralPath $zip).Length/1MB,2)
Write-Host ''
Write-Host ('FILE DA ALLEGARE: ' + $zip + '  (' + $mb + ' MB)') -ForegroundColor Black -BackgroundColor Yellow
Start-Process explorer.exe -ArgumentList ('/select,"' + $zip + '"')
