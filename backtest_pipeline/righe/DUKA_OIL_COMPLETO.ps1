# MARCATORE_DUKA_OIL_COMPLETO_v1
# Scarica TUTTO lo storico M1 (bid) del WTI (Light Sweet Crude Oil, lightcmdusd) da Dukascopy (2012-2026, anno per anno) con dukascopy-node
# e lo copia in Common\Files come OILD_<anno>.csv (il file che legge ABTG_ImportM1NY v1.03 col flag d). Con MT5 aperto o chiuso, indifferente.
# Solo download in cartelle proprie: non tocca MT5, nessun ordine. ASCII only.
$ErrorActionPreference = 'Continue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$res = Join-Path $env:USERPROFILE 'Desktop\ABTG_RISULTATI'
New-Item -ItemType Directory -Force -Path $res | Out-Null
$work = Join-Path $env:USERPROFILE 'ABTG_DUKA'
New-Item -ItemType Directory -Force -Path $work | Out-Null
$out = Join-Path $res ('DUKA_OIL_COMPLETO_' + $stamp)
New-Item -ItemType Directory -Force -Path $out | Out-Null
$log = Join-Path $out 'LOG.txt'
Start-Transcript -Path $log -Force | Out-Null
$S = New-Object System.Collections.Generic.List[string]
function Say([string]$m){ $S.Add($m); Write-Host $m }

function Refresh-Path { $env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User') }
function Have([string]$n){ return [bool](Get-Command $n -ErrorAction SilentlyContinue) }

Say ('DUKA OIL (WTI) ' + (Get-Date) + ' su ' + $env:COMPUTERNAME)

# ---- Node.js ----
if(-not (Have 'node')){ Refresh-Path }
if(-not (Have 'node')){
  Write-Host 'Node.js non trovato.' -ForegroundColor Yellow
  if(Have 'winget'){
    $a = Read-Host 'Installo Node.js LTS con winget (serve una volta sola)? s/n'
    if($a -eq 's'){
      winget install --id OpenJS.NodeJS.LTS -e --accept-package-agreements --accept-source-agreements
      Refresh-Path
    }
  }
}
if(-not (Have 'node')){
  Say 'Node.js ancora assente: chiudi PowerShell, riaprilo e rilancia la stessa riga (oppure installa Node.js LTS da nodejs.org).'
  Stop-Transcript | Out-Null
  return
}
Say ('node ' + (& node -v))

# ---- dukascopy-node ----
Set-Location $work
if(-not (Test-Path -LiteralPath (Join-Path $work 'package.json'))){
  '{"name":"abtg-duka","version":"1.0.0","private":true}' | Set-Content -Encoding ASCII -LiteralPath (Join-Path $work 'package.json')
}
& npm.cmd install dukascopy-node --no-audit --no-fund 2>&1 | Out-Host
$cli = Join-Path $work 'node_modules\.bin\dukascopy-node.cmd'
$pk = Join-Path $work 'node_modules\dukascopy-node'
if(-not (Test-Path -LiteralPath $cli)){
  Say 'dukascopy-node NON installato (npm install fallito): vedi LOG.txt.'
  Stop-Transcript | Out-Null
  $zip0 = Join-Path $res ('DUKA_OIL_COMPLETO_' + $stamp + '.zip')
  Compress-Archive -Path (Join-Path $out '*') -DestinationPath $zip0 -Force
  Write-Host ('FILE DA ALLEGARE: ' + $zip0) -ForegroundColor Black -BackgroundColor Yellow
  Start-Process explorer.exe ('/select,"' + $zip0 + '"')
  return
}
try { Say ('dukascopy-node ' + ((Get-Content -Raw -LiteralPath (Join-Path $pk 'package.json') | ConvertFrom-Json).version)) } catch {}

# ---- funzione di download ----
function Duka([string]$id,[string]$from,[string]$to,[string]$tf,[string]$price,[string]$tag){
  $d = Join-Path $out ('dl_' + $tag)
  New-Item -ItemType Directory -Force -Path $d | Out-Null
  $variants = @(
    @('-i',$id,'-from',$from,'-to',$to,'-t',$tf,'-p',$price,'-f','csv','-v','true','-dir',$d,'--silent'),
    @('-i',$id,'-from',$from,'-to',$to,'-t',$tf,'-p',$price,'-f','csv','-v','true','-dir',$d),
    @('-i',$id,'-from',$from,'-to',$to,'-t',$tf,'-p',$price,'-f','csv','-dir',$d)
  )
  $file = $null; $o = ''
  foreach($a in $variants){
    $o = (& $cli @a 2>&1 | Out-String)
    $f = Get-ChildItem -LiteralPath $d -Filter *.csv -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime | Select-Object -Last 1
    if(-not $f){
      $dd = Join-Path $work 'download'
      if(Test-Path -LiteralPath $dd){
        $f2 = Get-ChildItem -LiteralPath $dd -Filter *.csv -File -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -gt (Get-Date).AddMinutes(-2) } | Sort-Object LastWriteTime | Select-Object -Last 1
        if($f2){ Move-Item -LiteralPath $f2.FullName -Destination $d -Force; $f = Get-ChildItem -LiteralPath $d -Filter *.csv -File | Select-Object -Last 1 }
      }
    }
    if($f){ $file = $f.FullName; break }
  }
  $rows = 0
  if($file){ $rows = [Math]::Max(0, ([IO.File]::ReadAllLines($file).Count - 1)) }
  if(-not $file -or $rows -le 0){
    $t = $o.Trim(); if($t.Length -gt 400){ $t = $t.Substring(0,400) }
    Write-Host ('   [' + $tag + '] nessun dato. Uscita CLI: ' + $t)
  }
  return [pscustomobject]@{ ok = ($file -and $rows -gt 0); file = $file; rows = $rows }
}

function Ts([string]$ms){ return [DateTimeOffset]::FromUnixTimeMilliseconds([int64]$ms).UtcDateTime }


$id = 'lightcmdusd'
$cf = Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files'
New-Item -ItemType Directory -Force -Path $cf | Out-Null
Say ('Strumento: ' + $id + ' | M1 bid per anno (2012-2026); destinazione ' + $cf + '  (OILD_<anno>.csv)')
$tot = 0
$tab = New-Object System.Collections.Generic.List[string]
$tab.Add('anno;righe;prima_ts_utc;ultima_ts_utc;primo_open;ultimo_close;rend_pct')
foreach($y in 2012..2026){
  $from = ($y.ToString() + '-01-01'); $to = ($y.ToString() + '-12-31'); if($y -eq 2026){ $to = '2026-12-25' }
  Write-Host ('Scarico ' + $y + ' ...')
  $dest = Join-Path $cf ('OILD_' + $y + '.csv')
  $r = Duka $id $from $to 'm1' 'bid' ('O' + $y)
  $rows = 0
  if($r.ok){
    Copy-Item -LiteralPath $r.file -Destination $dest -Force
    $rows = $r.rows
  } else {
    Say ('  ' + $y + ': nessun dato intero anno, riprovo a trimestri')
    $q = @(@('01-01','03-31'),@('04-01','06-30'),@('07-01','09-30'),@('10-01','12-31'))
    $parts = New-Object System.Collections.Generic.List[string]
    for($i=0; $i -lt 4; $i++){
      $qf = ($y.ToString() + '-' + $q[$i][0]); $qt = ($y.ToString() + '-' + $q[$i][1])
      if($y -eq 2026 -and $i -eq 3){ $qt = '2026-12-25' }
      $rq = Duka $id $qf $qt 'm1' 'bid' ('O' + $y + 'Q' + ($i+1))
      if($rq.ok){ $parts.Add($rq.file); $rows += $rq.rows }
    }
    if($parts.Count -gt 0){
      $first = $true
      $sw = New-Object System.IO.StreamWriter($dest, $false, (New-Object System.Text.UTF8Encoding($false)))
      try {
        foreach($pf in $parts){
          $lines = [IO.File]::ReadAllLines($pf)
          for($k = 0; $k -lt $lines.Count; $k++){ if($k -eq 0 -and -not $first){ continue }; $sw.WriteLine($lines[$k]) }
          $first = $false
        }
      } finally { $sw.Close() }
    }
  }
  if($rows -gt 0 -and (Test-Path -LiteralPath $dest)){
    $l1 = Get-Content -LiteralPath $dest -TotalCount 2
    $l9 = Get-Content -LiteralPath $dest -Tail 1
    $a = ([string]$l1[1]).Split(','); $b = ([string]$l9).Split(',')
    $o1 = [double]::Parse($a[1], [Globalization.CultureInfo]::InvariantCulture)
    $c9 = [double]::Parse($b[4], [Globalization.CultureInfo]::InvariantCulture)
    $pct = 0; if($o1 -ne 0){ $pct = [Math]::Round(($c9 / $o1 - 1) * 100, 1) }
    $tab.Add($y.ToString() + ';' + $rows + ';' + (Ts $a[0]).ToString('yyyy-MM-dd HH:mm') + ';' + (Ts $b[0]).ToString('yyyy-MM-dd HH:mm') + ';' + $o1.ToString([Globalization.CultureInfo]::InvariantCulture) + ';' + $c9.ToString([Globalization.CultureInfo]::InvariantCulture) + ';' + $pct.ToString([Globalization.CultureInfo]::InvariantCulture))
    $tot += $rows
    Say ('  ' + $y + ': ' + $rows + ' righe -> ' + $dest)
  } else {
    $tab.Add($y.ToString() + ';0;;;;;')
    Say ('  ' + $y + ': NESSUN DATO')
  }
}
Say ('Totale righe M1: ' + $tot)
Remove-Item -Recurse -Force -LiteralPath (Get-ChildItem -LiteralPath $out -Directory | Where-Object { $_.Name -like 'dl_*' } | ForEach-Object { $_.FullName }) -ErrorAction SilentlyContinue

$tab | Set-Content -Encoding ASCII -LiteralPath (Join-Path $out 'ANNI.csv')
$S | Set-Content -Encoding UTF8 -LiteralPath (Join-Path $out 'RIEPILOGO.txt')
Stop-Transcript | Out-Null
$zip = Join-Path $res ('DUKA_OIL_COMPLETO_' + $stamp + '.zip')
Compress-Archive -Path (Join-Path $out '*') -DestinationPath $zip -Force
$mb = [Math]::Round((Get-Item -LiteralPath $zip).Length / 1MB, 2)
Write-Host ''
Write-Host ('FILE DA ALLEGARE: ' + $zip + '  (' + $mb + ' MB)') -ForegroundColor Black -BackgroundColor Yellow
Write-Host ('Contiene RIEPILOGO.txt, ANNI.csv (righe, prima/ultima barra, rendimento di ogni anno) e LOG.txt. I dati (OILD_<anno>.csv) restano in ' + $cf + ' per il passo successivo.')
Start-Process explorer.exe ('/select,"' + $zip + '"')
