# MARCATORE_DUKA_TSLA_PROVA_v1
# Prova di download TSLA da Dukascopy con dukascopy-node (npm). Solo download in cartelle proprie:
# non tocca MT5, non tocca terminali, non apre ordini. ASCII only.
#  - 1 mese M1 (bid e ask) 15/11-15/12/2026 per il confronto con l'export FTMO del 10-14/12
#  - sonde di disponibilita: 1 settimana M1 a inizio febbraio di ogni anno 2012-2025
#  - finestre degli split (agosto 2020 e agosto 2022) in D1 per vedere se i prezzi sono aggiustati
$ErrorActionPreference = 'Continue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$res = Join-Path $env:USERPROFILE 'Desktop\ABTG_RISULTATI'
New-Item -ItemType Directory -Force -Path $res | Out-Null
$work = Join-Path $env:USERPROFILE 'ABTG_DUKA'
New-Item -ItemType Directory -Force -Path $work | Out-Null
$out = Join-Path $res ('DUKA_TSLA_' + $stamp)
New-Item -ItemType Directory -Force -Path $out | Out-Null
$log = Join-Path $out 'LOG.txt'
Start-Transcript -Path $log -Force | Out-Null
$S = New-Object System.Collections.Generic.List[string]
function Say([string]$m){ $S.Add($m); Write-Host $m }

function Refresh-Path { $env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User') }
function Have([string]$n){ return [bool](Get-Command $n -ErrorAction SilentlyContinue) }

Say ('DUKA TSLA PROVA ' + (Get-Date) + ' su ' + $env:COMPUTERNAME)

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
  $zip0 = Join-Path $res ('DUKA_TSLA_' + $stamp + '.zip')
  Compress-Archive -Path (Join-Path $out '*') -DestinationPath $zip0 -Force
  Write-Host ('FILE DA ALLEGARE: ' + $zip0) -ForegroundColor Black -BackgroundColor Yellow
  Start-Process explorer.exe ('/select,"' + $zip0 + '"')
  return
}
try { Say ('dukascopy-node ' + ((Get-Content -Raw -LiteralPath (Join-Path $pk 'package.json') | ConvertFrom-Json).version)) } catch {}

# ---- ricerca dell'id di TSLA dentro il pacchetto ----
$ricerca = Join-Path $out 'ricerca_id_tsla.txt'
$hits = Get-ChildItem -LiteralPath $pk -Recurse -File -ErrorAction SilentlyContinue | Where-Object { $_.Extension -in '.js','.json','.cjs','.mjs','.ts' } | Select-String -Pattern '[A-Za-z0-9_.\-]*tsla[A-Za-z0-9_.\-]*' -AllMatches -ErrorAction SilentlyContinue
$tok = New-Object System.Collections.Generic.List[string]
$righe = New-Object System.Collections.Generic.List[string]
foreach($h in $hits){
  foreach($m in $h.Matches){ $tok.Add($m.Value) }
  if($righe.Count -lt 60){
    $ln = $h.Line; if($ln.Length -gt 300){ $ln = $ln.Substring(0,300) }
    $righe.Add(($h.Path.Replace($work,'') + ':' + $h.LineNumber + ': ' + $ln))
  }
}
$righe | Set-Content -Encoding UTF8 -LiteralPath $ricerca
$cand = @($tok | Where-Object { $_ -cmatch '^[a-z0-9_.\-]+$' } | Sort-Object -Unique)
foreach($g in @('tslaususd','tslausususd','tslausd','tsla.us')){ if($cand -notcontains $g){ $cand += $g } }
Say ('Candidati id TSLA: ' + ($cand -join ', '))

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

# ---- 1) scelta dell'id con il mese principale (bid) ----
$id = $null; $mainBid = $null
foreach($c in $cand){
  Write-Host ('Provo id: ' + $c)
  $r = Duka $c '2026-11-15' '2026-12-15' 'm1' 'bid' 'MESE_bid'
  if($r.ok){ $id = $c; $mainBid = $r; break }
}
if(-not $id){
  Say 'NESSUN id di TSLA ha dato dati: guarda ricerca_id_tsla.txt e LOG.txt (li leggo io).'
} else {
  Say ('ID TSLA FUNZIONANTE: ' + $id + ' (righe M1 bid del mese: ' + $mainBid.rows + ')')
  $mainAsk = Duka $id '2026-11-15' '2026-12-15' 'm1' 'ask' 'MESE_ask'
  # riassunto del mese
  $rows = Import-Csv -LiteralPath $mainBid.file
  if($rows.Count -gt 0){
    $p = @($rows[0].PSObject.Properties.Name)
    Say ('Colonne CSV: ' + ($p -join ','))
    $t0 = Ts $rows[0].($p[0]); $t1 = Ts $rows[$rows.Count-1].($p[0])
    Say ('Primo minuto UTC: ' + $t0.ToString('yyyy-MM-dd HH:mm') + ' | ultimo: ' + $t1.ToString('yyyy-MM-dd HH:mm'))
    $days = @{}; $minTod = 99999; $maxTod = -1; $lo = 1e9; $hi = 0
    foreach($r in $rows){
      $t = Ts $r.($p[0]); $days[$t.ToString('yyyy-MM-dd')] = 1
      $tod = $t.Hour*60 + $t.Minute; if($tod -lt $minTod){ $minTod = $tod }; if($tod -gt $maxTod){ $maxTod = $tod }
      $l = [double]::Parse($r.($p[3]), [Globalization.CultureInfo]::InvariantCulture); $h = [double]::Parse($r.($p[2]), [Globalization.CultureInfo]::InvariantCulture)
      if($l -lt $lo){ $lo = $l }; if($h -gt $hi){ $hi = $h }
    }
    Say ('Giorni con dati: ' + $days.Count + ' | ora UTC piu presto: ' + ('{0:00}:{1:00}' -f [int][Math]::Floor($minTod/60), ($minTod % 60)) + ' | piu tardi: ' + ('{0:00}:{1:00}' -f [int][Math]::Floor($maxTod/60), ($maxTod % 60)))
    Say ('Prezzo minimo ' + $lo + ' massimo ' + $hi)
    $f12 = $rows | Where-Object { (Ts $_.($p[0])).ToString('yyyy-MM-dd') -in @('2026-12-10','2026-12-11','2026-12-14') }
    Say ('Righe nei 3 giorni dell export FTMO (10, 11, 14/12): ' + @($f12).Count)
  }
  if($mainAsk.ok){
    $bd = @{}
    foreach($r in (Import-Csv -LiteralPath $mainBid.file)){ $pp = @($r.PSObject.Properties.Name); $bd[$r.($pp[0])] = [double]::Parse($r.($pp[4]), [Globalization.CultureInfo]::InvariantCulture) }
    $sp = New-Object System.Collections.Generic.List[double]
    foreach($r in (Import-Csv -LiteralPath $mainAsk.file)){ $pp = @($r.PSObject.Properties.Name); $k = $r.($pp[0]); if($bd.ContainsKey($k)){ $sp.Add([double]::Parse($r.($pp[4]), [Globalization.CultureInfo]::InvariantCulture) - $bd[$k]) } }
    if($sp.Count -gt 0){
      $ss = @($sp | Sort-Object)
      Say ('Spread ask-bid (close M1) su ' + $ss.Count + ' minuti: mediana ' + $ss[[int]($ss.Count/2)] + ' | minimo ' + $ss[0] + ' | massimo ' + $ss[$ss.Count-1])
    }
  }

  # ---- 2) sonde di disponibilita per anno ----
  Say ''
  Say 'Sonde di disponibilita (1 settimana M1 bid, inizio febbraio):'
  foreach($y in 2012..2025){
    $r = Duka $id ($y.ToString() + '-02-02') ($y.ToString() + '-02-09') 'm1' 'bid' ('Y' + $y)
    if($r.ok){
      $rr = Import-Csv -LiteralPath $r.file; $pp = @($rr[0].PSObject.Properties.Name)
      $a = Ts $rr[0].($pp[0])
      Say ('  ' + $y + ': ' + $r.rows + ' righe, primo ' + $a.ToString('yyyy-MM-dd HH:mm') + ' UTC, primo prezzo ' + $rr[0].($pp[1]))
    } else { Say ('  ' + $y + ': nessun dato') }
  }

  # ---- 3) finestre degli split (D1) ----
  Say ''
  Say 'Finestre degli split (D1 bid): chiusure giornaliere'
  $wins = @(@('2020-08-24','2020-09-04','SPLIT2020'), @('2022-08-22','2022-08-31','SPLIT2022'))
  foreach($w in $wins){
    $r = Duka $id $w[0] $w[1] 'd1' 'bid' $w[2]
    if($r.ok){
      $rr = Import-Csv -LiteralPath $r.file; $pp = @($rr[0].PSObject.Properties.Name)
      Say ('  ' + $w[2] + ':')
      foreach($x in $rr){ Say ('     ' + (Ts $x.($pp[0])).ToString('yyyy-MM-dd') + ' close ' + $x.($pp[4])) }
    } else { Say ('  ' + $w[2] + ': nessun dato') }
  }
}

$S | Set-Content -Encoding UTF8 -LiteralPath (Join-Path $out 'RIEPILOGO.txt')
Stop-Transcript | Out-Null
$zip = Join-Path $res ('DUKA_TSLA_' + $stamp + '.zip')
Compress-Archive -Path (Join-Path $out '*') -DestinationPath $zip -Force
Write-Host ''
Write-Host ('FILE DA ALLEGARE: ' + $zip) -ForegroundColor Black -BackgroundColor Yellow
Write-Host ('Contiene: RIEPILOGO.txt, LOG.txt, ricerca_id_tsla.txt e le cartelle dl_* con i CSV scaricati')
Start-Process explorer.exe ('/select,"' + $zip + '"')
