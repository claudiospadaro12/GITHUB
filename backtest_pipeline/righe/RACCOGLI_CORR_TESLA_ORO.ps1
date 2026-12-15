# MARCATORE_RACCOGLI_CORR_TESLA_ORO_v1
# SOLA LETTURA sugli zip dei risultati (Desktop\ABTG_RISULTATI): copia in UNO zip leggero solo i report del tester che servono per la correlazione dei tre EA Tesla con le gambe oro e con gli EA nostri. Non apre ne modifica gli zip originali, non tocca MT5, ordini o terminali.
$ErrorActionPreference='Continue'
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'
if(-not (Test-Path -LiteralPath $od)){ Write-Host ('MI FERMO: non trovo ' + $od) -ForegroundColor Red; return }
$stamp=(Get-Date).ToString('yyyyMMdd_HHmm')
$outZip=Join-Path $od ('CORR_TESLA_ORO_' + $stamp + '.zip')
$outTxt=Join-Path $od ('CORR_TESLA_ORO_' + $stamp + '_ELENCO.txt')
$elenco=New-Object System.Collections.Generic.List[string]
function Dire($testo,$col){ $script:elenco.Add($testo); Write-Host $testo -ForegroundColor $col }
function LeggiVoce($voce){ $flusso=$voce.Open(); try{ $mem=New-Object IO.MemoryStream; $flusso.CopyTo($mem); return ,$mem.ToArray() } finally { $flusso.Dispose() } }
$arch=[IO.Compression.ZipFile]::Open($outZip,'Create')
$script:copiati=0; $script:byteTot=[int64]0
function Aggiungi($nomeVoce,$dati){ $ev=$script:arch.CreateEntry($nomeVoce,[IO.Compression.CompressionLevel]::Optimal); $fl=$ev.Open(); try{ $fl.Write($dati,0,$dati.Length) } finally { $fl.Dispose() }; $script:copiati++; $script:byteTot+=$dati.Length }
function EstraiHtm($voce,$prefisso){
  # voce = file .htm diretto oppure zip interno (un livello) con dentro i .htm
  $nomeN=($voce.FullName -replace '\\','/'); $n=0
  if($nomeN -match '(?i)\.html?$'){ if($voce.Length -le 40MB){ Aggiungi ($prefisso + '/' + $nomeN) (LeggiVoce $voce); $n++ } }
  elseif($nomeN -match '(?i)\.zip$'){ $dati=LeggiVoce $voce; $ms=New-Object IO.MemoryStream(,$dati)
    try{ $inn=New-Object IO.Compression.ZipArchive($ms,[IO.Compression.ZipArchiveMode]::Read)
      foreach($iv in $inn.Entries){ $nn=($iv.FullName -replace '\\','/'); if($nn -match '(?i)\.html?$' -and $iv.Length -le 40MB){ Aggiungi ($prefisso + '/' + ($nomeN -replace '(?i)\.zip$','') + '/' + $nn) (LeggiVoce $iv); $n++ } }
      $inn.Dispose() } catch { Dire ('  zip interno non leggibile: ' + $nomeN) Yellow } }
  return $n }
Dire ('RACCOLTA REPORT PER LA CORRELAZIONE TESLA - ORO  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) Cyan
# A) zip di test con i job (cartelle) che servono: gambe oro e YenZoe, finestra 2020-26, versione con chiusura del venerdi
$BLOCCHI=@(
 @{lab='R25 GoldenCla/Max/Tommy/Lory/Niky/Emily (MEDIO con venerdi)'; zip='ANNO_ORO_GRADINI_UBSR25_*.zip'; sigla='UBSR25'; jobs=@('T02B','T04B','T06B','T08B','T10B','T12B')},
 @{lab='R27 YenZoe (MEDIO con venerdi, 2020-26)';                      zip='ANNO_ORO_GRADINI_UBSR27_*.zip'; sigla='UBSR27'; jobs=@('MEDIOFW2')},
 @{lab='R37 ArtuGolden/ZoeGoldie/StefyGold/GoldHarbor/MaxGold/ClauOro (MEDIO con venerdi)'; zip='ANNO_ORO_GRADINI_UBSR37_*.zip'; sigla='UBSR37'; jobs=@('S1MB','S2MB','S3MB','S4MB','S5MB','S6MB')})
foreach($b in $BLOCCHI){
  Dire '' White; Dire ('[' + $b.lab + ']') Cyan
  $zs=@(Get-ChildItem -LiteralPath $od -Filter $b.zip -File -ErrorAction SilentlyContinue | Sort-Object Name)
  if($zs.Count -eq 0){ Dire ('  NON TROVATO nessuno zip ' + $b.zip + ' in ' + $od) Red; continue }
  $trovati=@{}
  foreach($z in $zs){ Dire ('  zip: ' + $z.Name + '  (' + [math]::Round($z.Length/1MB,1) + ' MB)') Gray
    try{ $az=[IO.Compression.ZipFile]::OpenRead($z.FullName)
      foreach($voce in $az.Entries){ $nomeV=($voce.FullName -replace '\\','/')
        $mj=[regex]::Match($nomeV,'(' + $b.sigla + '_([A-Z0-9]+)_M\d_\d+_\d+)')
        if(-not $mj.Success){ continue }
        $jid=$mj.Groups[2].Value; if($b.jobs -notcontains $jid){ continue }
        $q=EstraiHtm $voce $b.sigla; if($q -gt 0){ $trovati[$jid]=$true } }
      $az.Dispose() } catch { Dire ('  ERRORE nel leggere ' + $z.Name + ': ' + $_.Exception.Message) Red } }
  foreach($j in $b.jobs){ if($trovati.ContainsKey($j)){ Dire ('  [OK]   job ' + $j) Green } else { Dire ('  [MANCA] job ' + $j + ' (nessun report .htm trovato)') Red } }
}
# B) gli EA nostri (Zoe, Artu, ClauBigben, GoldichiClau): zip di test piccoli, si prendono tutti i report .htm
Dire '' White; Dire '[EA nostri: zip di test (tutti i report .htm)]' Cyan
$NOSTRI=@(
 @{lab='GoldenArtu v1.03 (tick 2024-26)';  pat='GOLDENARTU_20261201_131027*.zip'},
 @{lab='GoldichiClau v3.10 (tick/1 minuto)'; pat='ICHIMOKUVEN_20261202_213517*.zip'},
 @{lab='ClauBigben/RSIPB GBPUSD (tester)';   pat='EAF_RUN_m6_gbpusd_h_*.zip'},
 @{lab='GoldenZoe (pilota EAF)';             pat='EAF_RUN_pilota1_*.zip'})
foreach($nz in $NOSTRI){
  $zs=@(Get-ChildItem -LiteralPath $od -Filter $nz.pat -File -ErrorAction SilentlyContinue | Sort-Object Name)
  if($zs.Count -eq 0){ Dire ('  [MANCA] ' + $nz.lab + ': nessuno zip ' + $nz.pat) Yellow; continue }
  foreach($z in $zs){ $tot=0
    try{ $az=[IO.Compression.ZipFile]::OpenRead($z.FullName)
      foreach($voce in $az.Entries){ $tot+=EstraiHtm $voce ('EA_' + [IO.Path]::GetFileNameWithoutExtension($z.Name)) }
      $az.Dispose() } catch { Dire ('  ERRORE nel leggere ' + $z.Name + ': ' + $_.Exception.Message) Red }
    Dire ('  ' + $(if($tot -gt 0){'[OK]   '}else{'[VUOTO]'}) + ' ' + $nz.lab + ': ' + $z.Name + ' -> ' + $tot + ' report') $(if($tot -gt 0){'Green'}else{'Yellow'}) }
}
$arch.Dispose()
Dire '' White
$dim=[math]::Round((Get-Item -LiteralPath $outZip).Length/1MB,1)
Dire ('Report copiati: ' + $script:copiati + '   dimensione dello zip prodotto: ' + $dim + ' MB') White
if($script:copiati -eq 0){ Dire 'NESSUN report copiato: controlla che gli zip siano in Desktop\ABTG_RISULTATI e rilancia.' Red }
if($dim -gt 28){ Dire 'Lo zip supera 28 MB: se non riesci ad allegarlo dimmelo e lo divido in due.' Yellow }
Set-Content -LiteralPath $outTxt -Value $elenco -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (2 file)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $outZip -ForegroundColor Black -BackgroundColor Yellow
Write-Host $outTxt -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $outZip + '"') }catch{}
