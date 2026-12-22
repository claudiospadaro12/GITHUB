# MARCATORE_DUKA_AAPL_COMPLETO_v1
# Scarica TUTTO lo storico M1 (bid) di AAPL da Dukascopy (2016-2026, anno per anno) con dukascopy-node.
# Solo download in cartelle proprie: non tocca MT5, nessun ordine. ASCII only.
$ErrorActionPreference = 'Continue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$res = Join-Path $env:USERPROFILE 'Desktop\ABTG_RISULTATI'
New-Item -ItemType Directory -Force -Path $res | Out-Null
$work = Join-Path $env:USERPROFILE 'ABTG_DUKA'
New-Item -ItemType Directory -Force -Path $work | Out-Null
$out = Join-Path $res ('DUKA_AAPL_COMPLETO_' + $stamp)
New-Item -ItemType Directory -Force -Path $out | Out-Null
$log = Join-Path $out 'LOG.txt'
Start-Transcript -Path $log -Force | Out-Null
$S = New-Object System.Collections.Generic.List[string]
function Say([string]$m){ $S.Add($m); Write-Host $m }

function Refresh-Path { $env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User') }
function Have([string]$n){ return [bool](Get-Command $n -ErrorAction SilentlyContinue) }

Say ('DUKA AAPL PROVA ' + (Get-Date) + ' su ' + $env:COMPUTERNAME)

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
  $zip0 = Join-Path $res ('DUKA_AAPL_COMPLETO_' + $stamp + '.zip')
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


$id = 'aaplususd'
Say ('Strumento: ' + $id + ' | download M1 bid per anno (2016-2026), un file CSV per anno')
$dir = Join-Path $out 'csv'
New-Item -ItemType Directory -Force -Path $dir | Out-Null
$tot = 0
foreach($y in 2016..2026){
  $from = ($y.ToString() + '-01-01'); $to = ($y.ToString() + '-12-31'); if($y -eq 2026){ $to = '2026-12-22' }
  Write-Host ('Scarico ' + $y + ' ...')
  $r = Duka $id $from $to 'm1' 'bid' ('A' + $y)
  if($r.ok){
    Copy-Item -LiteralPath $r.file -Destination (Join-Path $dir ('aapl_m1_bid_' + $y + '.csv')) -Force
    $tot += $r.rows
    Say ('  ' + $y + ': ' + $r.rows + ' righe')
  } else {
    Say ('  ' + $y + ': nessun dato intero anno, riprovo a trimestri')
    $q = @(@('01-01','03-31'),@('04-01','06-30'),@('07-01','09-30'),@('10-01','12-31'))
    $n = 0
    for($i=0; $i -lt 4; $i++){
      $qf = ($y.ToString() + '-' + $q[$i][0]); $qt = ($y.ToString() + '-' + $q[$i][1])
      $rq = Duka $id $qf $qt 'm1' 'bid' ('A' + $y + 'Q' + ($i+1))
      if($rq.ok){ Copy-Item -LiteralPath $rq.file -Destination (Join-Path $dir ('aapl_m1_bid_' + $y + '_Q' + ($i+1) + '.csv')) -Force; $n += $rq.rows; $tot += $rq.rows }
    }
    Say ('  ' + $y + ' a trimestri: ' + $n + ' righe')
  }
}
Say ('Totale righe M1: ' + $tot)
Remove-Item -Recurse -Force -LiteralPath (Get-ChildItem -LiteralPath $out -Directory | Where-Object { $_.Name -like 'dl_*' } | ForEach-Object { $_.FullName }) -ErrorAction SilentlyContinue

$S | Set-Content -Encoding UTF8 -LiteralPath (Join-Path $out 'RIEPILOGO.txt')
Stop-Transcript | Out-Null
$zip = Join-Path $res ('DUKA_AAPL_COMPLETO_' + $stamp + '.zip')
Compress-Archive -Path (Join-Path $out '*') -DestinationPath $zip -Force
$mb = [Math]::Round((Get-Item -LiteralPath $zip).Length / 1MB, 1)
Write-Host ''
Write-Host ('FILE DA ALLEGARE: ' + $zip + '  (' + $mb + ' MB)') -ForegroundColor Black -BackgroundColor Yellow
Write-Host 'Contiene: RIEPILOGO.txt, LOG.txt e la cartella csv con un file M1 per anno'
Start-Process explorer.exe ('/select,"' + $zip + '"')
