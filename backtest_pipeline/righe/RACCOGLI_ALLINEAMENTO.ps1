# MARCATORE_RACCOGLI_ALLINEAMENTO_v1
# SOLA LETTURA sugli zip dei risultati (Desktop\ABTG_RISULTATI): copia in uno o piu zip leggeri TUTTI i report .htm del tester dei round che servono per allineare gli anni testati degli EA (PF per anno e per regime). Non apre ne modifica gli zip originali, non tocca MT5, ordini o terminali.
$ErrorActionPreference='Continue'
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'
if(-not (Test-Path -LiteralPath $od)){ Write-Host ('MI FERMO: non trovo ' + $od) -ForegroundColor Red; return }
$stamp=(Get-Date).ToString('yyyyMMdd_HHmm')
$outTxt=Join-Path $od ('ALLINEA_REPORT_' + $stamp + '_ELENCO.txt')
$elenco=New-Object System.Collections.Generic.List[string]
$script:zipsOut=New-Object System.Collections.Generic.List[string]
$script:arch=$null; $script:parte=0; $script:byteParte=[int64]0; $script:copiati=0
function Dire($testo,$col){ $script:elenco.Add($testo); Write-Host $testo -ForegroundColor $col }
function LeggiVoce($voce){ $flusso=$voce.Open(); try{ $mem=New-Object IO.MemoryStream; $flusso.CopyTo($mem); return ,$mem.ToArray() } finally { $flusso.Dispose() } }
function ApriParte(){
  if($null -ne $script:arch){ $script:arch.Dispose() }
  $script:parte++
  $nomeZip=Join-Path $od ('ALLINEA_REPORT_' + $stamp + '_P' + $script:parte + '.zip')
  $script:zipsOut.Add($nomeZip)
  $script:arch=[IO.Compression.ZipFile]::Open($nomeZip,'Create')
  $script:byteParte=[int64]0 }
function Aggiungi($nomeVoce,$dati){
  if($null -eq $script:arch -or $script:byteParte -gt 100MB){ ApriParte }
  $ev=$script:arch.CreateEntry($nomeVoce,[IO.Compression.CompressionLevel]::Optimal); $fl=$ev.Open()
  try{ $fl.Write($dati,0,$dati.Length) } finally { $fl.Dispose() }
  $script:copiati++; $script:byteParte+=$dati.Length }
function EstraiHtm($voce,$prefisso){
  # voce = file .htm diretto oppure zip interno (un livello) con dentro i .htm
  $nomeN=($voce.FullName -replace '\\','/'); $n=0
  if($nomeN -match '(?i)\.html?$'){ if($voce.Length -le 40MB){ Aggiungi ($prefisso + '/' + $nomeN) (LeggiVoce $voce); $n++ } }
  elseif($nomeN -match '(?i)\.zip$'){ $dati=LeggiVoce $voce; $ms=New-Object IO.MemoryStream(,$dati)
    try{ $inn=New-Object IO.Compression.ZipArchive($ms,[IO.Compression.ZipArchiveMode]::Read)
      foreach($iv in $inn.Entries){ $nn=($iv.FullName -replace '\\','/'); if($nn -match '(?i)\.html?$' -and $iv.Length -le 40MB){ Aggiungi ($prefisso + '/' + ($nomeN -replace '(?i)\.zip$','') + '/' + $nn) (LeggiVoce $iv); $n++ } }
      $inn.Dispose() } catch { Dire ('  zip interno non leggibile: ' + $nomeN) Yellow } }
  return $n }
Dire ('RACCOLTA REPORT PER L ALLINEAMENTO DEGLI ANNI TESTATI  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) Cyan
# A) round con i set nostri: si prendono TUTTI i report .htm di ogni zip del round
$ROUND=@(
 @{n=20; lab='R20 sei Golden v1 su 7 anni di regime (2013, 2015, 2018, 2020, 2021, 2022, 2025)'},
 @{n=25; lab='R25 Golden Cla/Max/Tommy/Lory/Niky/Emily (2013-15 e 2020-26, venerdi)'},
 @{n=27; lab='R27 YenZoe (USDJPY D1, 2013-19 e 2020-26)'},
 @{n=29; lab='R29 DowCla (Dow 2020-26)'},
 @{n=33; lab='R33 NasLory (2024-26 e tick)'},
 @{n=37; lab='R37 ArtuGolden/ZoeGoldie/StefyGold/GoldHarbor/MaxGold/ClauOro (2013-15 e 2020-26)'},
 @{n=38; lab='R38 GinoLeoPro/Rush, ReapKiraGold, TommyPhantom, MaxBotOro (anni interi)'},
 @{n=44; lab='R44 NasLory su storico importato 2013-22'},
 @{n=45; lab='R45 TommyPhantom e MaxBotOro v2 (anni interi)'},
 @{n=46; lab='R46 MaxBotOro v3'},
 @{n=49; lab='R49 ZoeNikkey (2024-26)'},
 @{n=58; lab='R58 LoryXau / EmilyXau (2013-15 e 2020-26)'},
 @{n=63; lab='R63 ScalpTommy v2 (2020-26)'},
 @{n=67; lab='R67 Tesla PROP (2021-26)'},
 @{n=68; lab='R68 Tesla MEDIO/ALTO (2021-26)'},
 @{n=70; lab='R70 GoldenEmily (trailing TP, 2013-15 e 2020-26)'},
 @{n=72; lab='R72 Tesla con spread reale (2021-26)'})
foreach($b in $ROUND){
  Dire '' White; Dire ('[' + $b.lab + ']') Cyan
  $zs=@(Get-ChildItem -LiteralPath $od -Filter ('ANNO_ORO_GRADINI_UBSR' + $b.n + '_*.zip') -File -ErrorAction SilentlyContinue | Sort-Object Name)
  if($zs.Count -eq 0){ Dire ('  [MANCA] nessuno zip ANNO_ORO_GRADINI_UBSR' + $b.n + '_*.zip in ' + $od) Red; continue }
  foreach($z in $zs){ $tot=0
    try{ $az=[IO.Compression.ZipFile]::OpenRead($z.FullName)
      foreach($voce in $az.Entries){ $tot+=EstraiHtm $voce ('R' + $b.n) }
      $az.Dispose() } catch { Dire ('  ERRORE nel leggere ' + $z.Name + ': ' + $_.Exception.Message) Red }
    Dire ('  ' + $(if($tot -gt 0){'[OK]    '}else{'[VUOTO] '}) + $z.Name + ' (' + [math]::Round($z.Length/1MB,1) + ' MB) -> ' + $tot + ' report') $(if($tot -gt 0){'Green'}else{'Yellow'}) }
}
# B) gli EA nostri scritti da zero: zip di test (tutti i report .htm)
Dire '' White; Dire '[EA nostri da zero: zip di test]' Cyan
$NOSTRI=@(
 @{lab='GoldenArtu (tutte le corse)';           pat='GOLDENARTU_*.zip'},
 @{lab='GoldichiClau / Ichimoku (tutte le corse)'; pat='ICHIMOKU*.zip'},
 @{lab='ClauBigben / RSIPB e GoldenZoe (corse Factory)'; pat='EAF_RUN_*.zip'},
 @{lab='Easy Trend';                            pat='EASYTREND_*.zip'})
foreach($nz in $NOSTRI){
  $zs=@(Get-ChildItem -LiteralPath $od -Filter $nz.pat -File -ErrorAction SilentlyContinue | Sort-Object Name)
  if($zs.Count -eq 0){ Dire ('  [MANCA] ' + $nz.lab + ': nessuno zip ' + $nz.pat) Yellow; continue }
  foreach($z in $zs){ $tot=0
    try{ $az=[IO.Compression.ZipFile]::OpenRead($z.FullName)
      foreach($voce in $az.Entries){ $tot+=EstraiHtm $voce ('EA_' + [IO.Path]::GetFileNameWithoutExtension($z.Name)) }
      $az.Dispose() } catch { Dire ('  ERRORE nel leggere ' + $z.Name + ': ' + $_.Exception.Message) Red }
    Dire ('  ' + $(if($tot -gt 0){'[OK]    '}else{'[VUOTO] '}) + $nz.lab + ': ' + $z.Name + ' -> ' + $tot + ' report') $(if($tot -gt 0){'Green'}else{'Yellow'}) }
}
if($null -ne $script:arch){ $script:arch.Dispose() }
Dire '' White
Dire ('Report copiati: ' + $script:copiati + '   zip prodotti: ' + $script:zipsOut.Count) White
if($script:copiati -eq 0){ Dire 'NESSUN report copiato: controlla che gli zip siano in Desktop\ABTG_RISULTATI e rilancia.' Red }
$tot=0; foreach($zz in $script:zipsOut){ $mb=[math]::Round((Get-Item -LiteralPath $zz).Length/1MB,1); $tot+=$mb; Dire ('  ' + $zz + '  (' + $mb + ' MB)') Gray; if($mb -gt 28){ Dire '  ATTENZIONE: questa parte supera 28 MB: se non riesci ad allegarla dimmelo e la divido.' Yellow } }
if($tot -gt 0 -and ($script:zipsOut.Count -gt 0)){ Dire ('Totale: ' + $tot + ' MB (si allegano tutte le parti)') White }
Set-Content -LiteralPath $outTxt -Value $elenco -Encoding UTF8
Write-Host ''
Write-Host ('##########  FILE DA ALLEGARE ALLA CHAT (' + ($script:zipsOut.Count + 1) + ' file)  ##########') -ForegroundColor Black -BackgroundColor Yellow
foreach($zz in $script:zipsOut){ Write-Host $zz -ForegroundColor Black -BackgroundColor Yellow }
Write-Host $outTxt -ForegroundColor Black -BackgroundColor Yellow
try{ if($script:zipsOut.Count -gt 0){ Start-Process explorer.exe -ArgumentList ('/select,"' + $script:zipsOut[0] + '"') } else { Start-Process explorer.exe -ArgumentList ('/select,"' + $outTxt + '"') } }catch{}
