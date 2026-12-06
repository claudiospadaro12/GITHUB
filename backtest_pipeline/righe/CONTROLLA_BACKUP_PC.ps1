# MARCATORE_CONTROLLA_BACKUP_PC_v1
# CONTROLLO DI SOLA LETTURA: il PC desktop e salvato su OneDrive? Cosa andrebbe perso se il PC si rompesse?
# NON modifica, NON sposta, NON cancella niente; nessun ordine; non apre MT5. Scrive solo il report in Desktop\ABTG_RISULTATI\BACKUP_CONTROLLO_<data>.txt
# Controlla: processo OneDrive, account OneDrive (email MASCHERATA), cartelle Desktop/Documenti/Immagini (se sono dentro OneDrive),
# poi per ogni cartella importante (Desktop, risultati, dati e codice di tutti i terminali MT5, cartelle C:\MT5_*, video delle live) dice se e DENTRO
# OneDrive o SOLO SUL PC, quanti file e quanti MB, e quanti file sono "solo online". Non legge lo stato di sincronizzazione dei singoli file.
# ASCII PURO (PS 5.1 legge i .ps1 come ANSI).
$ErrorActionPreference = 'Continue'
$out = Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'
New-Item -ItemType Directory -Force -Path $out | Out-Null
$stamp = (Get-Date).ToString('yyyyMMdd_HHmm')
$f = Join-Path $out ('BACKUP_CONTROLLO_' + $stamp + '.txt')
$L = New-Object System.Collections.Generic.List[string]
$script:SOLOPC = New-Object System.Collections.Generic.List[string]
function W($s) { $L.Add([string]$s); Write-Host $s }
W ('CONTROLLO BACKUP PC - ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + ' - PC ' + $env:COMPUTERNAME + ' - utente ' + $env:USERNAME)
if ($env:COMPUTERNAME -ne 'DESKTOP-H4D7CAJ') { W 'ATTENZIONE: questo non e DESKTOP-H4D7CAJ: il controllo vale per QUESTO computer.' }
W ''
W '== 1. ONEDRIVE: programma e account =='
$p = Get-Process -Name OneDrive -ErrorAction SilentlyContinue
if ($p) { W ('  OneDrive IN ESECUZIONE: ' + (@($p)[0].Path)) } else { W '  OneDrive NON in esecuzione (o non installato): se non gira, non sta salvando niente.' }
$roots = New-Object System.Collections.Generic.List[string]
foreach ($e in @($env:OneDrive, $env:OneDriveConsumer, $env:OneDriveCommercial)) { if ($e) { $roots.Add($e) } }
$accs = @(Get-ChildItem 'HKCU:\Software\Microsoft\OneDrive\Accounts' -ErrorAction SilentlyContinue)
if ($accs.Count -eq 0) { W '  Nessun account OneDrive configurato per questo utente.' }
foreach ($a in $accs) {
  $ap = Get-ItemProperty -LiteralPath $a.PSPath -ErrorAction SilentlyContinue
  $em = [string]$ap.UserEmail; $mask = '(non letta)'
  if ($em -match '^(.{0,2}).*@(.+)$') { $mask = $Matches[1] + '***@' + $Matches[2] }
  W ('  Account ' + $a.PSChildName + ' | email ' + $mask + ' | cartella ' + $ap.UserFolder)
  if ($ap.UserFolder) { $roots.Add([string]$ap.UserFolder) }
}
$script:ODROOTS = @($roots | Select-Object -Unique)
W ('  Radici OneDrive trovate: ' + ($script:ODROOTS -join ' ; '))
function InOD($path) {
  foreach ($r in $script:ODROOTS) { if ($r -and $path.StartsWith($r.TrimEnd('\'), [StringComparison]::OrdinalIgnoreCase)) { return $true } }
  return $false
}
W ''
W '== 2. CARTELLE DI WINDOWS (Desktop / Documenti / Immagini) =='
$us = Get-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders' -ErrorAction SilentlyContinue
$kf = @(@('Desktop', [Environment]::GetFolderPath('Desktop')), @('Documenti', [Environment]::GetFolderPath('MyDocuments')), @('Immagini', [Environment]::GetFolderPath('MyPictures')))
foreach ($k in $kf) { W ('  ' + $(if (InOD $k[1]) { '[IN ONEDRIVE]' } else { '[SOLO SUL PC]' }) + ' ' + $k[0] + ' -> ' + $k[1]) }
if ($us) { W ('  (registro) Desktop = ' + [Environment]::ExpandEnvironmentVariables([string]$us.Desktop)) }
$desktopOD = InOD ([Environment]::GetFolderPath('Desktop'))
W ''
W '== 3. CARTELLE IMPORTANTI (dentro OneDrive o solo sul PC; file e MB) =='
function Misura($path, $et) {
  if (-not (Test-Path -LiteralPath $path)) { W ('  [NON TROVATA] ' + $et + ' | ' + $path); return }
  $fl = @(Get-ChildItem -LiteralPath $path -Recurse -File -Force -ErrorAction SilentlyContinue)
  $sz = ($fl | Measure-Object Length -Sum).Sum; if (-not $sz) { $sz = 0 }
  $od = InOD $path
  $onl = @($fl | Where-Object { (([int64]$_.Attributes -band 0x400000) -ne 0) -or (([int64]$_.Attributes -band 0x40000) -ne 0) }).Count
  $tag = '[SOLO SUL PC]'; if ($od) { $tag = '[IN ONEDRIVE]' }
  $extra = ''; if ($od -and $onl -gt 0) { $extra = ' | ' + $onl + ' file SOLO ONLINE (non sul PC)' }
  W ('  ' + $tag + ' ' + $et + ' | ' + $fl.Count + ' file | ' + [math]::Round($sz / 1MB, 1) + ' MB | ' + $path + $extra)
  if (-not $od) { $script:SOLOPC.Add($et + ' = ' + $path) }
}
$desk = [Environment]::GetFolderPath('Desktop')
Misura $desk 'Desktop (tutto)'
Misura (Join-Path $desk 'ABTG_RISULTATI') 'Desktop\ABTG_RISULTATI (zip e report dei test)'
Misura (Join-Path $desk 'ABTG_LIVE_TESTI') 'Desktop\ABTG_LIVE_TESTI (trascrizioni delle live)'
Misura ([Environment]::GetFolderPath('MyDocuments')) 'Documenti'
Misura (Join-Path $env:USERPROFILE 'Downloads') 'Download'
foreach ($lp in @('F:\LIVE EMILIANO', 'F:\LIVE PAOLO')) { Misura $lp ('Video ' + $lp) }
W ''
W '== 4. TERMINALI MT5: codice, indicatori, preset, profili (qui ci sono i tuoi file importanti) =='
$base = Join-Path $env:APPDATA 'MetaQuotes\Terminal'
foreach ($d in @(Get-ChildItem -LiteralPath $base -Directory -ErrorAction SilentlyContinue)) {
  if ($d.Name -eq 'Common') { Misura (Join-Path $d.FullName 'Files') 'Common\Files (diari, calendari, CSV degli EA)'; continue }
  $orig = ''
  try { $orig = ((Get-Content -LiteralPath (Join-Path $d.FullName 'origin.txt') -Raw -Encoding Unicode) -replace "[\r\n\0]", '').Trim() } catch { }
  $nm = $d.Name; if ($nm.Length -gt 8) { $nm = $nm.Substring(0, 8) }
  W ('  Terminale ' + $nm + ' (installazione: ' + $orig + ')')
  foreach ($sub in @('MQL5\Experts', 'MQL5\Indicators', 'MQL5\Scripts', 'MQL5\Include', 'MQL5\Presets', 'Profiles')) { Misura (Join-Path $d.FullName $sub) ('    ' + $sub + ' [' + $nm + ']') }
}
W ''
W '== 5. TERMINALI PORTATILI E CARTELLE C:\MT5_* / FTMO / FundedNext =='
$cand = @()
foreach ($flt in @('MT5*', 'FTMO*', 'Funded*')) { $cand += @(Get-ChildItem -LiteralPath 'C:\' -Directory -Filter $flt -ErrorAction SilentlyContinue) }
foreach ($c in ($cand | Select-Object -Unique)) {
  W ('  Cartella ' + $c.FullName)
  foreach ($sub in @('MQL5\Experts', 'MQL5\Indicators', 'MQL5\Scripts', 'MQL5\Include', 'MQL5\Presets', 'Profiles', 'MQL5\Files')) {
    $pp = Join-Path $c.FullName $sub
    if (Test-Path -LiteralPath $pp) { Misura $pp ('    ' + $c.Name + '\' + $sub) }
  }
}
W ''
W '== 6. ALTRI SERVIZI CLOUD (cartelle trovate) =='
$altri = 0
foreach ($cp in @((Join-Path $env:USERPROFILE 'Dropbox'), (Join-Path $env:USERPROFILE 'Google Drive'), 'G:\My Drive', (Join-Path $env:USERPROFILE 'iCloudDrive'), (Join-Path $env:USERPROFILE 'Nextcloud'))) {
  if (Test-Path -LiteralPath $cp) { W ('  trovata: ' + $cp); $altri++ }
}
if ($altri -eq 0) { W '  nessuna cartella Dropbox / Google Drive / iCloud / Nextcloud trovata.' }
W ''
W '== RIEPILOGO =='
if ($desktopOD) { W '  Il DESKTOP e dentro OneDrive: i file sul Desktop sono sincronizzati SE OneDrive e in stato "Aggiornato" (controlla l icona nuvola in basso a destra: nessun errore, nessuna pausa).' } else { W '  Il DESKTOP NON e dentro OneDrive: i file sul Desktop NON sono salvati su OneDrive.' }
W '  Cartelle controllate che NON sono in OneDrive (se il PC si rompe si perdono, a meno di altri backup):'
if ($script:SOLOPC.Count -eq 0) { W '    nessuna.' } else { foreach ($s in $script:SOLOPC) { W ('    - ' + $s) } }
W '  Ricorda: GitHub salva il repository (codice, righe, report), NON la cartella dati dei tuoi terminali MT5 ne i video ne i file del Desktop. I file scaricati dall area clienti (EA, set, zip di Wim) vanno riscaricati dal sito; le licenze dell Optimizer sono legate al PC.'
Set-Content -LiteralPath $f -Value ($L -join "`r`n") -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (report del controllo backup)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $f -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $f + '"') } catch { }
