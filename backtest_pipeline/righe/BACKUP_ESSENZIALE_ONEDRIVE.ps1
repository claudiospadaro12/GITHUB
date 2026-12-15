# MARCATORE_BACKUP_ESSENZIALE_v2
# COPIA dell'ESSENZIALE dentro OneDrive (cartella OneDrive\ABTG_BACKUP). NON cancella e NON sposta niente (solo copia, mai /MIR).
# Rilanciabile: copia solo i file nuovi o cambiati. Include: MQL5 (EA, indicatori, script, include, preset, librerie, files) e Profiles (layout grafici)
# di TUTTI i terminali MT5 (cartelle dati e portatili), Common\Files, Desktop (solo file sciolti <100 MB + ABTG_LIVE_TESTI + testi/report piccoli di ABTG_RISULTATI).
# NON copia: zip grandi, video, Download, storico dati (lo MISURA soltanto, nel report). Niente password: la cartella config dei terminali NON viene copiata.
# ASCII PURO.
$ErrorActionPreference = 'Continue'
$od = $env:OneDrive; if (-not $od) { $od = $env:OneDriveConsumer }; if (-not $od) { $od = Join-Path $env:USERPROFILE 'OneDrive' }
if (-not (Test-Path -LiteralPath $od)) { throw 'Cartella OneDrive non trovata' }
$dst = Join-Path $od 'ABTG_BACKUP'
New-Item -ItemType Directory -Force -Path $dst | Out-Null
$out = Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'
New-Item -ItemType Directory -Force -Path $out | Out-Null
$f = Join-Path $out ('BACKUP_ESSENZIALE_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt')
$L = New-Object System.Collections.Generic.List[string]
function W($s) { $L.Add([string]$s); Write-Host $s }
function Dim($p) { if (-not (Test-Path -LiteralPath $p)) { return 0 }; $m = (Get-ChildItem -LiteralPath $p -Recurse -File -Force -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum; if ($m) { return $m } else { return 0 } }
$script:NERR = 0
function Copia($src, $d, $extra) {
  if (-not (Test-Path -LiteralPath $src)) { return }
  New-Item -ItemType Directory -Force -Path $d | Out-Null
  $a = @($src, $d, '/E', '/COPY:DAT', '/R:1', '/W:1', '/NFL', '/NDL', '/NJH', '/NJS', '/NP', '/XJ')
  if ($extra) { $a += $extra }
  & robocopy @a | Out-Null
  $rc = $LASTEXITCODE
  $flag = 'ok'; if ($rc -ge 8) { $flag = 'ERRORE rc=' + $rc; $script:NERR++ }
  W ('  [' + $flag + '] ' + $src + '  ->  ' + $d.Substring($dst.Length) + '  (' + [math]::Round((Dim $d) / 1MB, 1) + ' MB totali nella copia)')
}
W ('BACKUP ESSENZIALE -> ' + $dst + ' - ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + ' - PC ' + $env:COMPUTERNAME)
W ''
W '== 1. TERMINALI MT5 (cartelle dati in AppData) =='
$subs = @('MQL5\Experts', 'MQL5\Indicators', 'MQL5\Scripts', 'MQL5\Include', 'MQL5\Presets', 'MQL5\Libraries', 'MQL5\Files', 'Profiles')
$base = Join-Path $env:APPDATA 'MetaQuotes\Terminal'
foreach ($d in @(Get-ChildItem -LiteralPath $base -Directory -ErrorAction SilentlyContinue)) {
  if ($d.Name -eq 'Common' -or $d.Name -eq 'Community' -or $d.Name -eq 'Help') { continue }
  $orig = ''; try { $orig = ((Get-Content -LiteralPath (Join-Path $d.FullName 'origin.txt') -Raw -Encoding Unicode) -replace "[\r\n\0]", '').Trim() } catch { }
  $lab = Split-Path -Leaf $orig; if (-not $lab) { $lab = 'x' }
  $key = ($lab + '_' + $d.Name.Substring(0, 8)) -replace '[^A-Za-z0-9_\-\.]', '_'
  W (' Terminale ' + $key + ' (' + $orig + ')')
  foreach ($s in $subs) { Copia (Join-Path $d.FullName $s) (Join-Path $dst ('Terminali\' + $key + '\' + $s)) $null }
}
W ''
W '== 2. COMMON\FILES (diari, calendari, CSV degli EA, catalogo RM Control Deck) =='
Copia (Join-Path $base 'Common\Files') (Join-Path $dst 'Terminali\Common_Files') $null
W ''
W '== 3. TERMINALI PORTATILI (C:\MT5*, C:\FTMO*, C:\Funded*) =='
$cand = @(); foreach ($flt in @('MT5*', 'FTMO*', 'Funded*')) { $cand += @(Get-ChildItem -LiteralPath 'C:\' -Directory -Filter $flt -ErrorAction SilentlyContinue) }
foreach ($c in ($cand | Select-Object -Unique)) {
  W (' Cartella ' + $c.FullName)
  foreach ($s in $subs) { Copia (Join-Path $c.FullName $s) (Join-Path $dst ('Portatili\' + $c.Name + '\' + $s)) $null }
}
W ''
W '== 4. DESKTOP (solo essenziale) =='
$desk = [Environment]::GetFolderPath('Desktop')
$dd = Join-Path $dst 'Desktop'
New-Item -ItemType Directory -Force -Path (Join-Path $dd '_radice') | Out-Null
& robocopy $desk (Join-Path $dd '_radice') '/COPY:DAT' '/R:1' '/W:1' '/NFL' '/NDL' '/NJH' '/NJS' '/NP' '/MAX:104857600' | Out-Null
W ('  [ok] file sciolti sul Desktop < 100 MB (non le cartelle)  (' + [math]::Round((Dim (Join-Path $dd '_radice')) / 1MB, 1) + ' MB)')
Copia (Join-Path $desk 'ABTG_LIVE_TESTI') (Join-Path $dd 'ABTG_LIVE_TESTI') $null
# v2 (16/12): dopo il riordino del Desktop (ORDINA_DESKTOP) i file sciolti stanno in Desktop\ABTG_ORDINE: copia le sottocartelle utili, solo file < 100 MB, senza video, programmi, cartelle estratte dagli zip, corsi e test vecchi
$ao = Join-Path $desk 'ABTG_ORDINE'
if (Test-Path -LiteralPath $ao) {
  $dao = Join-Path $dd 'ABTG_ORDINE'
  New-Item -ItemType Directory -Force -Path $dao | Out-Null
  & robocopy $ao $dao '/E' '/COPY:DAT' '/R:1' '/W:1' '/NFL' '/NDL' '/NJH' '/NJS' '/NP' '/XJ' '/MAX:104857600' '/XD' '04_Cartelle_da_zip' '10_Video_e_sottotitoli' '11_Programmi_e_installer' '13_Video_corsi_e_materiali' '15_Batch_e_test_vecchi' | Out-Null
  W ('  [ok] Desktop\ABTG_ORDINE: file < 100 MB, senza video/programmi/cartelle da zip/corsi/test vecchi  (' + [math]::Round((Dim $dao) / 1MB, 1) + ' MB)')
}
$ar = Join-Path $desk 'ABTG_RISULTATI'
if (Test-Path -LiteralPath $ar) {
  $da = Join-Path $dd 'ABTG_RISULTATI_testi'
  New-Item -ItemType Directory -Force -Path $da | Out-Null
  & robocopy $ar $da '*.txt' '*.md' '*.csv' '*.set' '*.ps1' '*.ini' '*.pdf' '*.xlsx' '*.log' '/S' '/COPY:DAT' '/R:1' '/W:1' '/NFL' '/NDL' '/NJH' '/NJS' '/NP' '/XJ' '/MAX:3145728' | Out-Null
  W ('  [ok] ABTG_RISULTATI: solo testi/report/set < 3 MB, niente zip  (' + [math]::Round((Dim $da) / 1MB, 1) + ' MB)')
}
W ''
W '== 5. STORICO DATI DEI TERMINALI (solo MISURA, non copiato) =='
foreach ($d in @(Get-ChildItem -LiteralPath $base -Directory -ErrorAction SilentlyContinue)) {
  $cu = Join-Path $d.FullName 'bases\Custom'
  if (Test-Path -LiteralPath $cu) {
    W (' Terminale ' + $d.Name.Substring(0, 8) + ': bases\Custom = ' + [math]::Round((Dim $cu) / 1MB, 0) + ' MB')
    foreach ($sub in @('history', 'ticks')) {
      $sp = Join-Path $cu $sub
      foreach ($sd in @(Get-ChildItem -LiteralPath $sp -Directory -ErrorAction SilentlyContinue)) { W ('     ' + $sub + '\' + $sd.Name + ' = ' + [math]::Round((Dim $sd.FullName) / 1MB, 0) + ' MB') }
    }
  }
}
W ''
W '== RIEPILOGO =='
$tot = Dim $dst
W ('  Copia in ' + $dst + ' = ' + [math]::Round($tot / 1GB, 2) + ' GB, ' + @(Get-ChildItem -LiteralPath $dst -Recurse -File -Force -ErrorAction SilentlyContinue).Count + ' file; errori robocopy: ' + $script:NERR)
W '  Ora OneDrive carica la cartella: aspetta la spunta verde sull icona della nuvola. Nessun file originale e stato toccato.'
W '  Per rifare l aggiornamento basta rilanciare la stessa riga (copia solo il nuovo).'
Set-Content -LiteralPath $f -Value ($L -join "`r`n") -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (report del backup)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $f -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $f + '"') } catch { }
