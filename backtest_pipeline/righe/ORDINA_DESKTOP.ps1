# MARCATORE_ORDINA_DESKTOP_v2
# Riordino del Desktop del PC dei backtest: SOLO SPOSTAMENTI (nessuna cancellazione), tutto dentro Desktop\ABTG_ORDINE, con registro per tornare indietro.
# Modi (variabile d'ambiente ORDINA_MODO, prima del lancio): PIANO (predefinito: non sposta niente, scrive il piano), APPLICA, ANNULLA.
$ErrorActionPreference='Continue'
$modo=$env:ORDINA_MODO; if(-not $modo){ $modo='PIANO' }; $modo=$modo.ToUpperInvariant()
if($modo -notin @('PIANO','APPLICA','ANNULLA')){ Write-Host ('MI FERMO: ORDINA_MODO "' + $modo + '" non valido (PIANO, APPLICA, ANNULLA)') -ForegroundColor Red; return }
$desk=[Environment]::GetFolderPath('Desktop'); $base=Join-Path $desk 'ABTG_ORDINE'; $outRis=Join-Path $desk 'ABTG_RISULTATI'
$stamp=(Get-Date).ToString('yyyyMMdd_HHmm'); $minRecenti=120
Write-Host ('RIORDINO DESKTOP  modo ' + $modo + '   ' + $desk) -ForegroundColor Cyan
New-Item -ItemType Directory -Force -Path $outRis | Out-Null
if($modo -eq 'ANNULLA'){
  $logs=@(Get-ChildItem -LiteralPath $base -Filter 'ORDINE_LOG_*.csv' -File -ErrorAction SilentlyContinue | Sort-Object Name)
  if($logs.Count -eq 0){ Write-Host 'Nessun registro ORDINE_LOG_*.csv da annullare.' -ForegroundColor Yellow; return }
  $ult=$logs[$logs.Count-1]; Write-Host ('Annullo l ultimo registro: ' + $ult.Name) -ForegroundColor Cyan
  $righe=@(Import-Csv -LiteralPath $ult.FullName -Delimiter ';' | Where-Object { $_.esito -eq 'SPOSTATO' }); [array]::Reverse($righe); $ok=0; $ko=0
  foreach($r1 in $righe){ if((Test-Path -LiteralPath $r1.a) -and -not (Test-Path -LiteralPath $r1.da)){ try{ Move-Item -LiteralPath $r1.a -Destination $r1.da -ErrorAction Stop; $ok++ }catch{ $ko++; Write-Host ('  non riportato: ' + $r1.a + ' (' + $_.Exception.Message + ')') -ForegroundColor Yellow } } else { $ko++ } }
  Write-Host ('Riportati al posto originale: ' + $ok + '   non riportati: ' + $ko) -ForegroundColor Green
  return }
# --- classificazione dei soli elementi in cima al Desktop (file e cartelle), niente scansione del contenuto
$protetti='^(terminal64\.exe|metaeditor64\.exe|metatester64\.exe|metaeditor\.ini|MQL5|Config|Bases|Profiles|Tester|logs|Sounds|Terminal|Presets|origin\.txt|uninstall\.exe|MetaTrader.*|.*\.dll|.*\.dat|desktop\.ini|ANNO80K.*|\$RECYCLE\.BIN|System Volume Information|.*\.lnk)$'
$reZenit='(?i)(zenit|aquaservice|clienti|colorific|resina|cro\.mia|nominativ|camera commercio|mail merge|pronto_stampa|presentazione modificata)'
$reVideoCorsi='(?i)^(VIDEO_|CONTROL_DECK_VIDEO|CERCA_VIDEO|POINT BREAK|WIM PROF)'
$reGuardian='(?i)^(GUARDIAN_|INSTALLAZIONI|OTTIMIZZATORE)'
$reBatch='(?i)^(BREAKOUT_BATCH|BREAKOUT_FINALISTI|DISEGNO3_BATCH|ARCHIVIO_TEST|CERCA_EXCEL|DASHBORD)'
$reEA='(?i)(_EA\b|EA_|expert|robot|scalper|ultimate_breakout|golden|zoe|artu|bigben|goldichi|dowcla|naslory|yenzoe|reaper|phantom|goldbot|guardian|festivi|manager|PosManager)'
$extZip=@('.zip','.rar','.7z'); $extMq=@('.mq5','.mq4','.ex5','.ex4','.mqh'); $extSet=@('.set','.ini','.chr','.tpl')
$extDoc=@('.pdf','.doc','.docx','.xls','.xlsx','.rtf','.ppt','.pptx','.odt','.md','.html','.htm','.txt'); $extCsv=@('.csv','.xml','.xla'); $extScr=@('.ps1','.py','.js','.bat','.cmd')
$extImg=@('.png','.jpg','.jpeg','.gif','.bmp','.webp'); $extVid=@('.mp4','.mkv','.avi','.mov','.srt'); $extPrg=@('.exe','.msi')
$reCartZip='(?i)^(ANNO|UBS|EXPORT|DUKA|IMPORT|LIVE|TG_|STORICO|CORR|COPERTURA|FTMO_|BACKUP|CONTROLLO|PETROLIO|BTC|TSLA|XAG|RISULT)|\d{8}[_-]\d{3,6}'
$elementi=@(Get-ChildItem -LiteralPath $desk -Force -ErrorAction SilentlyContinue)
$nomiZip=@{}; foreach($z in $elementi){ if(-not $z.PSIsContainer -and $extZip -contains $z.Extension.ToLowerInvariant()){ $nomiZip[[IO.Path]::GetFileNameWithoutExtension($z.Name).ToLowerInvariant()]=$true } }
$piano=New-Object System.Collections.Generic.List[object]
foreach($e1 in $elementi){
  $nm=$e1.Name; $ext=$e1.Extension.ToLowerInvariant(); $cat=''; $perche=''
  if($nm -match $protetti){ $cat='LASCIATO'; $perche='protetto (sistema, terminale, risultati o collegamento)' }
  elseif($e1.PSIsContainer -and $nm -match '^ABTG_'){ $cat='LASCIATO'; $perche='cartella di output delle righe ABTG (i backup e le righe la usano)' }
  elseif(((Get-Date)-$e1.LastWriteTime).TotalMinutes -lt $minRecenti){ $cat='LASCIATO'; $perche='modificato negli ultimi ' + $minRecenti + ' minuti (forse in uso)' }
  elseif($nm -match $reZenit){ $cat='12_Lavoro_Zenit_e_clienti'; $perche='lavoro Zenit/clienti (non trading)' }
  elseif($e1.PSIsContainer){
    if($nomiZip.ContainsKey($nm.ToLowerInvariant())){ $cat='04_Cartelle_da_zip'; $perche='esiste uno zip con lo stesso nome' }
    elseif($nm -match $reCartZip){ $cat='04_Cartelle_da_zip'; $perche='nome da risultato/estrazione' }
    elseif($nm -match '(?i)^indicat'){ $cat='01_Indicatori'; $perche='cartella degli indicatori' }
    elseif($nm -match $reVideoCorsi){ $cat='13_Video_corsi_e_materiali'; $perche='video/corsi/materiali' }
    elseif($nm -match $reGuardian){ $cat='14_Guardian_e_installazioni'; $perche='Guardian/installazioni' }
    elseif($nm -match $reBatch){ $cat='15_Batch_e_test_vecchi'; $perche='batch e test vecchi' }
    else { $cat='LASCIATO'; $perche='cartella non riconosciuta: non la tocco' } }
  elseif($extZip -contains $ext){ $cat='03_ZIP'; $perche='archivio' }
  elseif($ext -eq '.pine'){ $cat='01_Indicatori'; $perche='indicatore TradingView' }
  elseif($extMq -contains $ext){ if($nm -match $reEA){ $cat='02_EA_e_script'; $perche='EA o script MQL (nome)' } else { $cat='01_Indicatori'; $perche='indicatore MQL (predefinito)' } }
  elseif($extSet -contains $ext){ $cat='07_Set_e_configurazioni'; $perche='set/configurazione' }
  elseif($extCsv -contains $ext){ $cat='06_Dati_CSV_e_report'; $perche='dati/report' }
  elseif($extScr -contains $ext){ $cat='08_Script_e_righe'; $perche='script' }
  elseif($extDoc -contains $ext){ if($ext -eq '.txt' -and $nm -match '^(RIGA_|XAG_|FTMO_|.*_CHECK_|.*_CONTROLLO_)'){ $cat='08_Script_e_righe'; $perche='riga o referto' } else { $cat='05_Documenti'; $perche='documento' } }
  elseif($extImg -contains $ext){ $cat='09_Immagini'; $perche='immagine' }
  elseif($extVid -contains $ext){ $cat='10_Video_e_sottotitoli'; $perche='video' }
  elseif($extPrg -contains $ext){ $cat='11_Programmi_e_installer'; $perche='programma/installer' }
  else { $cat='LASCIATO'; $perche='tipo non riconosciuto' }
  $mb=''; if(-not $e1.PSIsContainer){ $mb=[math]::Round($e1.Length/1MB,2) }
  $piano.Add([pscustomobject]@{nome=$nm;tipo=$(if($e1.PSIsContainer){'cartella'}else{'file'});mb=$mb;modificato=$e1.LastWriteTime.ToString('yyyy-MM-dd HH:mm');categoria=$cat;motivo=$perche;percorso=$e1.FullName}) }
$gruppi=$piano | Group-Object categoria | Sort-Object Name
Write-Host ''; Write-Host ('Elementi in cima al Desktop: ' + $piano.Count) -ForegroundColor White
foreach($g1 in $gruppi){ $col=$(if($g1.Name -eq 'LASCIATO'){'Gray'}else{'Green'}); Write-Host ('  ' + $g1.Name.PadRight(28) + $g1.Count) -ForegroundColor $col }
$pianoCsv=Join-Path $outRis ('ORDINA_DESKTOP_PIANO_' + $stamp + '.csv')
$piano | Sort-Object categoria,nome | Export-Csv -LiteralPath $pianoCsv -Delimiter ';' -NoTypeInformation -Encoding UTF8
if($modo -eq 'PIANO'){
  Write-Host ''; Write-Host 'ESEMPI per categoria (primi 6):' -ForegroundColor Cyan
  foreach($g2 in $gruppi){ if($g2.Name -ne 'LASCIATO'){ Write-Host ('  [' + $g2.Name + ']') -ForegroundColor Cyan; foreach($x in ($g2.Group | Select-Object -First 6)){ Write-Host ('     ' + $x.nome) -ForegroundColor Gray } } }
  $non=@($piano | Where-Object { $_.categoria -eq 'LASCIATO' -and $_.motivo -match 'non riconosc' } | Select-Object -First 25)
  if($non.Count -gt 0){ Write-Host ''; Write-Host 'LASCIATI AL LORO POSTO perche non riconosciuti (primi 25):' -ForegroundColor Yellow; foreach($x in $non){ Write-Host ('     ' + $x.nome + '   (' + $x.tipo + ')') -ForegroundColor Yellow } }
  Write-Host ''; Write-Host 'NIENTE E STATO SPOSTATO (modo PIANO). Se il piano ti va bene rilancia la STESSA riga cosi:' -ForegroundColor Cyan
  Write-Host '   $env:ORDINA_MODO=''APPLICA''; <la riga>' -ForegroundColor Cyan
  Write-Host 'Per tornare indietro: $env:ORDINA_MODO=''ANNULLA''; <la riga>' -ForegroundColor Cyan
  Write-Host ''; Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (piano del riordino)  ##########' -ForegroundColor Black -BackgroundColor Yellow
  Write-Host $pianoCsv -ForegroundColor Black -BackgroundColor Yellow
  try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $pianoCsv + '"') }catch{}
  return }
# --- APPLICA: solo spostamenti, registro in ABTG_ORDINE
New-Item -ItemType Directory -Force -Path $base | Out-Null
$logCsv=Join-Path $base ('ORDINE_LOG_' + $stamp + '.csv'); Add-Content -LiteralPath $logCsv -Value 'da;a;esito' -Encoding UTF8
$sp=0; $er=0
foreach($x in ($piano | Where-Object { $_.categoria -ne 'LASCIATO' })){
  $cartDest=Join-Path $base $x.categoria; New-Item -ItemType Directory -Force -Path $cartDest | Out-Null
  $dest=Join-Path $cartDest $x.nome; $k=1; while(Test-Path -LiteralPath $dest){ $dest=Join-Path $cartDest ([IO.Path]::GetFileNameWithoutExtension($x.nome) + '_dup' + $k + [IO.Path]::GetExtension($x.nome)); $k++ }
  try{ Move-Item -LiteralPath $x.percorso -Destination $dest -ErrorAction Stop; $sp++; Add-Content -LiteralPath $logCsv -Value ($x.percorso + ';' + $dest + ';SPOSTATO') -Encoding UTF8 }
  catch{ $er++; Add-Content -LiteralPath $logCsv -Value ($x.percorso + ';' + $dest + ';ERRORE ' + ($_.Exception.Message -replace ';',',')) -Encoding UTF8; Write-Host ('  NON spostato: ' + $x.nome + ' (' + $_.Exception.Message + ')') -ForegroundColor Yellow } }
Write-Host ''; Write-Host ('SPOSTATI: ' + $sp + '   errori/non spostati: ' + $er + '   cartella: ' + $base) -ForegroundColor Green
Write-Host 'Le righe di test trovano i set zip anche nelle sottocartelle (fino a 3 livelli): ABTG_ORDINE\03_ZIP va bene. Se una riga dice "non trovo" un file, dimmelo o lancia ANNULLA.' -ForegroundColor Cyan
Write-Host ''; Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (registro del riordino)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $logCsv -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $logCsv + '"') }catch{}
