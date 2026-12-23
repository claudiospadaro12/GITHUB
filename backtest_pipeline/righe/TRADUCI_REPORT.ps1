# MARCATORE_TRADUCI_REPORT_v2
# SOLA LETTURA degli zip dei round: estrae i report .htm dei set MEDIO nostri e ne scrive una COPIA con le etichette in inglese
# (per importarli nel Portfolio dell'UBS Optimizer). Non tocca MT5, non lancia tester, non modifica gli zip originali.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression.FileSystem
function Trova-Py { foreach($v in @('3.12','3.13','3.11','3.10')){ $n=$v.Replace('.',''); foreach($c in @((Join-Path $env:LOCALAPPDATA ('Programs\Python\Python' + $n + '\python.exe')),(Join-Path $env:ProgramFiles ('Python' + $n + '\python.exe')))){ if(Test-Path -LiteralPath $c){ return $c } } if(Get-Command py -ErrorAction SilentlyContinue){ $t=& py ('-' + $v) -c "import sys;print(sys.executable)" 2>$null; if($LASTEXITCODE -eq 0 -and $t){ return ($t | Select-Object -First 1) } } } return $null }
$py = Trova-Py
if(-not $py){ Write-Host 'MI FERMO: Python non trovato (serve 3.10-3.13). Nessun file toccato.' -ForegroundColor Red; return }
$desk = [Environment]::GetFolderPath('Desktop')
$ris = Join-Path $desk 'ABTG_RISULTATI'
New-Item -ItemType Directory -Force -Path $ris | Out-Null
$stamp = (Get-Date).ToString('yyyyMMdd_HHmm')
$work = Join-Path $env:TEMP ('abtg_traduci_' + $stamp)
$out = Join-Path $work 'REPORT_EN'
New-Item -ItemType Directory -Force -Path $out | Out-Null
$trp = Join-Path $work 'mt5_report_to_english.py'
irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + 'ba4f0c1a5e23cba7f0833492961ca70e55ad8c9f' + '/backtest_pipeline/mt5_report_to_english.py?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $trp
$hx = (Get-FileHash -LiteralPath $trp -Algorithm SHA256).Hash.ToUpperInvariant()
if($hx -ne 'BCEA05EADC8F0EF203FD7BCC514335660257FE0D984455A4EBBA4CD310CB02C1'){ throw ('Traduttore con SHA256 diverso: ' + $hx + ' (atteso ' + 'BCEA05EADC8F0EF203FD7BCC514335660257FE0D984455A4EBBA4CD310CB02C1' + '). Non si parte.') }
# round -> job id da tradurre (set MEDIO nostri, finestre lunghe con venerdi + tick dove esiste)
$SEL = @{
 '25' = @('T02B','T04B','T06B','T08B','T10B','T12B');
 '27' = @('MEDIOFW2','MEDIOFT1');
 '29' = @('MEDIOF60','MEDIOF60T');
 '33' = @('MEDIOFW','MEDIOFT');
 '37' = @('S1MB','S2MB','S3MB','S4MB','S5MB','S6MB','S3MT');
 '63' = @('MEDIOFW1','MEDIOFW2','MEDIOFT');
 '70' = @('C0B','C0T') }
$roots = @($ris, $desk, (Join-Path $env:USERPROFILE 'Downloads'), (Join-Path $env:USERPROFILE 'Documents'), (Join-Path $desk 'ABTG_ORDINE')) | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -Unique
$zips = @(); foreach($r in $roots){ $zips += @(Get-ChildItem -Path $r -Recurse -Depth 4 -File -Include 'ANNO_ORO_GRADINI_UBSR*.zip','GOLDENARTU_*.zip','ICHIMOKUVEN_*.zip','EAF_RUN_*.zip' -ErrorAction SilentlyContinue) }
$zips = @($zips | Sort-Object FullName -Unique)
Write-Host ('Zip trovati: ' + $zips.Count) -ForegroundColor Cyan
$elenco = New-Object System.Collections.Generic.List[string]; $elenco.Add('file;origine_zip;round;job;anno_o_nota')
$fatti = @{}
$rxJob = '^UBSR(\d+)_([A-Za-z0-9]+)_M\d_\d+_(\d{4})$'
function Estrai-Htm($zipObj, $round, $job, $anno, $zname, $cartella) {
  foreach($e in $zipObj.Entries){ $n = $e.FullName -replace '\\','/'; if($cartella -and (('/' + $n + '/').IndexOf('/' + $cartella + '/') -lt 0)){ continue }; if($n.ToLower().EndsWith('.htm') -and $n.ToLower().Contains('/report/')){
      $nm = 'R' + $round + '_' + $job + '_' + $anno + '.htm'; $tmp = Join-Path $work ('x_' + $nm)
      [IO.Compression.ZipFileExtensions]::ExtractToFile($e, $tmp, $true)
      & $py -I $trp $tmp (Join-Path $out $nm)
      if(Test-Path -LiteralPath (Join-Path $out $nm)){ $script:elenco.Add($nm + ';' + $zname + ';R' + $round + ';' + $job + ';' + $anno); $script:fatti['R' + $round + '_' + $job] = 1 }
      Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue; return } }
}
foreach($z in $zips){
  $nomeZ = $z.Name
  try { $za = [IO.Compression.ZipFile]::OpenRead($z.FullName) } catch { Write-Host ('Non apro ' + $nomeZ + ': ' + $_.Exception.Message) -ForegroundColor Yellow; continue }
  try {
    if($nomeZ -like 'ANNO_ORO_GRADINI_UBSR*'){
      foreach($e in $za.Entries){ $segs = ($e.FullName -replace '\\','/').Split('/'); $job = $null; foreach($s in $segs){ if($s -match $rxJob){ $job = $s; break } }
        if(-not $job){ continue }; $m = [regex]::Match($job,$rxJob); $round = $m.Groups[1].Value; $jid = $m.Groups[2].Value; $anno = $m.Groups[3].Value
        if(-not $SEL.ContainsKey($round)){ continue }; if($SEL[$round] -notcontains $jid){ continue }; if($fatti.ContainsKey('R' + $round + '_' + $jid)){ continue }
        $n = ($e.FullName -replace '\\','/').ToLower()
        if($n.EndsWith('.zip') -and ($n.Split('/').Count -le 3)){
          $tz = Join-Path $work ('in_' + $round + '_' + $jid + '.zip'); [IO.Compression.ZipFileExtensions]::ExtractToFile($e, $tz, $true)
          $zi = [IO.Compression.ZipFile]::OpenRead($tz); try { Estrai-Htm $zi $round $jid $anno $nomeZ $null } finally { $zi.Dispose() }; Remove-Item -LiteralPath $tz -Force -ErrorAction SilentlyContinue
        } elseif($n.EndsWith('.htm') -and $n.Contains('/report/')){ Estrai-Htm $za $round $jid $anno $nomeZ $job }
      }
    } else {
      foreach($e in $za.Entries){ $n = ($e.FullName -replace '\\','/'); if($n.ToLower().EndsWith('.htm')){
          $nm = 'OWN_' + ($nomeZ -replace '\.zip$','') + '_' + (($n.Split('/') | Select-Object -Last 1) -replace '[^A-Za-z0-9_.-]','_'); $tmp = Join-Path $work ('x_' + $nm)
          [IO.Compression.ZipFileExtensions]::ExtractToFile($e, $tmp, $true); & $py -I $trp $tmp (Join-Path $out $nm)
          if(Test-Path -LiteralPath (Join-Path $out $nm)){ $elenco.Add($nm + ';' + $nomeZ + ';OWN;;' + $n) }; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue } }
    }
  } finally { $za.Dispose() }
}
$cnt = @(Get-ChildItem -LiteralPath $out -Filter *.htm).Count
if($cnt -eq 0){ Write-Host 'Nessun report trovato: controlla che gli zip dei round (ANNO_ORO_GRADINI_UBSR25/27/29/33/37/63/70...) siano sul Desktop o in ABTG_RISULTATI. Nessun file prodotto.' -ForegroundColor Red; return }
$elenco | Set-Content -LiteralPath (Join-Path $out 'ELENCO_REPORT_EN.csv') -Encoding UTF8
$dest = Join-Path $ris ('REPORT_EN_' + $stamp + '.zip')
Compress-Archive -Path (Join-Path $out '*') -DestinationPath $dest -Force
$mb = [math]::Round((Get-Item -LiteralPath $dest).Length / 1MB, 1)
$mancanti = @(); foreach($rk in $SEL.Keys){ $trov = $false; foreach($fk in $fatti.Keys){ if($fk.StartsWith('R' + $rk + '_')){ $trov = $true } }; if(-not $trov){ $mancanti += ('R' + $rk) } }
Write-Host ('Report tradotti: ' + $cnt + '. Round senza nessun report trovato: ' + $(if($mancanti.Count){ $mancanti -join ', ' } else { 'nessuno' }) + '. Zip ' + $mb + ' MB.') -ForegroundColor Green
if($mb -gt 25){ Write-Host 'ATTENZIONE: lo zip supera 25 MB: dimmelo e ti preparo la riga che lo divide a pezzi.' -ForegroundColor Yellow }
Write-Host ('FILE DA ALLEGARE (o da importare nell UBS Optimizer: Portfolio > Importa i report dei backtest di MT5, dopo aver estratto lo zip): ' + $dest) -ForegroundColor Black -BackgroundColor Yellow
Start-Process explorer.exe ('/select,"' + $dest + '"')
Remove-Item -LiteralPath $work -Recurse -Force -ErrorAction SilentlyContinue
