# MARCATORE_DUKA_INDICI_COMPLETO_v1
# Scarica lo storico M1 (bid) di 4 indici da Dukascopy con dukascopy-node, anno per anno: DAX (deuidxeur, dal 30/09/2013), DOW (usa30idxusd, dal 30/09/2013),
# NDX (usatechidxusd, dal 18/09/2011), SPX (usa500idxusd, dal 18/09/2011), fino al 25/12/2026. Li copia in Common\Files come IDX_<TAG>_<anno>.csv.
# Controlla ogni anno (righe, giorni feriali senza barre, buchi, minuti di picco). Con MT5 aperto o chiuso, indifferente. Riprende da dove si e fermato.
# Solo download in cartelle proprie: non tocca MT5, nessun ordine. ASCII only.
$ErrorActionPreference = 'Continue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$res = Join-Path $env:USERPROFILE 'Desktop\ABTG_RISULTATI'
New-Item -ItemType Directory -Force -Path $res | Out-Null
$work = Join-Path $env:USERPROFILE 'ABTG_DUKA'
New-Item -ItemType Directory -Force -Path $work | Out-Null
$out = Join-Path $res ('DUKA_INDICI_COMPLETO_' + $stamp)
New-Item -ItemType Directory -Force -Path $out | Out-Null
$log = Join-Path $out 'LOG.txt'
Start-Transcript -Path $log -Force | Out-Null
$S = New-Object System.Collections.Generic.List[string]
function Say([string]$m){ $S.Add($m); Write-Host $m }

function Refresh-Path { $env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User') }
function Have([string]$n){ return [bool](Get-Command $n -ErrorAction SilentlyContinue) }

Say ('DUKA INDICI ' + (Get-Date) + ' su ' + $env:COMPUTERNAME)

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
  $zip0 = Join-Path $res ('DUKA_INDICI_COMPLETO_' + $stamp + '.zip')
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


# ---- statistiche veloci per anno (C# compilato al volo; se fallisce, fallback semplice) ----
$csCode = @'
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
public static class AbtgStats
{
    public static string Run(string path)
    {
        CultureInfo ci = CultureInfo.InvariantCulture;
        long rows = 0; long prev = -1; long first = 0; long last = 0;
        int gaps = 0; int pauses = 0; double maxGap = 0.0;
        double o1 = 0.0; double cN = 0.0;
        HashSet<long> wd = new HashSet<long>();
        double[] rng = new double[1440];
        using (StreamReader sr = new StreamReader(path))
        {
            string line;
            while ((line = sr.ReadLine()) != null)
            {
                string[] f = line.Split(',');
                if (f.Length < 5) continue;
                long ts;
                if (!long.TryParse(f[0], NumberStyles.Integer, ci, out ts)) continue;
                double o; double h; double l; double c;
                if (!double.TryParse(f[1], NumberStyles.Float, ci, out o)) continue;
                if (!double.TryParse(f[2], NumberStyles.Float, ci, out h)) continue;
                if (!double.TryParse(f[3], NumberStyles.Float, ci, out l)) continue;
                if (!double.TryParse(f[4], NumberStyles.Float, ci, out c)) continue;
                rows++;
                if (rows == 1) { first = ts; o1 = o; }
                last = ts; cN = c;
                long day = ts / 86400000L;
                long dow = (day + 3L) % 7L;
                if (dow < 5L) wd.Add(day);
                int mod = (int)((ts % 86400000L) / 60000L);
                rng[mod] += (h - l);
                if (prev >= 0)
                {
                    double gh = (ts - prev) / 3600000.0;
                    if (gh > maxGap) maxGap = gh;
                    if (gh >= 30.0) pauses++; else if (gh >= 3.0) gaps++;
                }
                prev = ts;
            }
        }
        string[] tops = new string[3];
        for (int k = 0; k < 3; k++)
        {
            int best = 0; double bv = -1.0;
            for (int m = 0; m < 1440; m++) { if (rng[m] > bv) { bv = rng[m]; best = m; } }
            tops[k] = (best / 60).ToString("00") + ":" + (best % 60).ToString("00");
            rng[best] = -1.0;
        }
        return string.Format(ci, "{0};{1};{2};{3};{4};{5};{6};{7};{8};{9};{10};{11}",
            rows, wd.Count, gaps, pauses, maxGap.ToString("0.0", ci), first, last,
            o1.ToString(ci), cN.ToString(ci), tops[0], tops[1], tops[2]);
    }
}
'@
$useCs = $true
try { Add-Type -TypeDefinition $csCode -Language CSharp -ErrorAction Stop } catch { $useCs = $false; Write-Host ('Statistiche veloci non disponibili (' + $_.Exception.Message + '): uso il metodo semplice.') -ForegroundColor Yellow }

function Ts([string]$ms){ return [DateTimeOffset]::FromUnixTimeMilliseconds([int64]$ms).UtcDateTime }
function WeekdaysBetween([datetime]$d1,[datetime]$d2){
  $n = 0; $cur = $d1
  while($cur -le $d2){ if($cur.DayOfWeek -ne 'Saturday' -and $cur.DayOfWeek -ne 'Sunday'){ $n++ }; $cur = $cur.AddDays(1) }
  return $n
}

# ---- elenco strumenti (ordine di priorita: DAX e DOW non hanno storico lungo altrove) ----
$inst = @(
  @{ tag='DAX'; id='deuidxeur';     start='2013-09-30' },
  @{ tag='DOW'; id='usa30idxusd';   start='2013-09-30' },
  @{ tag='NDX'; id='usatechidxusd'; start='2011-09-18' },
  @{ tag='SPX'; id='usa500idxusd';  start='2011-09-18' }
)
$sel = $env:DUKA_INDICI
if($sel){ $want = @($sel.ToUpper().Split(',') | ForEach-Object { $_.Trim() }); $inst = @($inst | Where-Object { $want -contains $_.tag }) }
$forza = [bool]$env:DUKA_FORZA

$cf = Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files'
New-Item -ItemType Directory -Force -Path $cf | Out-Null
$drv = $env:USERPROFILE.Substring(0,1)
try { $freeGB = [Math]::Round((Get-PSDrive -Name $drv).Free / 1GB, 1); Say ('Spazio libero su ' + $drv + ': ' + $freeGB + ' GB (servono circa 1,5 GB)'); if($freeGB -lt 4){ Say 'Spazio insufficiente: libera almeno 4 GB e rilancia.'; Stop-Transcript | Out-Null; return } } catch {}
Say ('Strumenti: ' + (($inst | ForEach-Object { $_.tag + '=' + $_.id }) -join ', ') + ' | M1 bid per anno; destinazione ' + $cf + '  (IDX_<TAG>_<anno>.csv)')

$tab = New-Object System.Collections.Generic.List[string]
$tab.Add('tag;anno;righe;giorni_feriali_con_dati;feriali_attesi;feriali_senza_barre;buchi_3h_30h;pause_ge30h;gap_max_h;prima_utc;ultima_utc;primo_open;ultimo_close;rend_pct;picco1_utc;picco2_utc;picco3_utc')
$tot = 0
$yesterday = (Get-Date).Date.AddDays(-1)
foreach($ins in $inst){
  $tag = $ins.tag; $id = $ins.id
  $y0 = [int]$ins.start.Substring(0,4)
  Say ('=== ' + $tag + ' (' + $id + ') dal ' + $ins.start + ' ===')
  foreach($y in $y0..2026){
    $from = ($y.ToString() + '-01-01'); $to = ($y.ToString() + '-12-31')
    if($y -eq $y0){ $from = $ins.start }
    if($y -eq 2026){ $to = '2026-12-25' }
    $dest = Join-Path $cf ('IDX_' + $tag + '_' + $y + '.csv')
    $rows = 0
    $have = (Test-Path -LiteralPath $dest) -and ((Get-Item -LiteralPath $dest).Length -gt 5MB) -and (-not $forza)
    if($have){
      Say ('  ' + $tag + ' ' + $y + ': file gia presente, salto lo scarico')
    } else {
      Write-Host ('Scarico ' + $tag + ' ' + $y + ' ...')
      $r = Duka $id $from $to 'm1' 'bid' ($tag + $y)
      if($r.ok){
        Copy-Item -LiteralPath $r.file -Destination $dest -Force
        $rows = $r.rows
      } else {
        Say ('  ' + $tag + ' ' + $y + ': nessun dato intero anno, riprovo a trimestri')
        $q = @(@('01-01','03-31'),@('04-01','06-30'),@('07-01','09-30'),@('10-01','12-31'))
        $parts = New-Object System.Collections.Generic.List[string]
        for($i=0; $i -lt 4; $i++){
          $qf = ($y.ToString() + '-' + $q[$i][0]); $qt = ($y.ToString() + '-' + $q[$i][1])
          if($y -eq $y0 -and $qf -lt $ins.start){ $qf = $ins.start }
          if($qt -lt $qf){ continue }
          if($y -eq 2026 -and $i -eq 3){ $qt = '2026-12-25' }
          $rq = Duka $id $qf $qt 'm1' 'bid' ($tag + $y + 'Q' + ($i+1))
          if($rq.ok){ $parts.Add($rq.file); $rows += $rq.rows }
        }
        if($parts.Count -gt 0){
          $firstPart = $true
          $sw = New-Object System.IO.StreamWriter($dest, $false, (New-Object System.Text.UTF8Encoding($false)))
          try {
            foreach($pf in $parts){
              $lines = [IO.File]::ReadAllLines($pf)
              for($k = 0; $k -lt $lines.Count; $k++){ if($k -eq 0 -and -not $firstPart){ continue }; $sw.WriteLine($lines[$k]) }
              $firstPart = $false
            }
          } finally { $sw.Close() }
        }
      }
      Get-ChildItem -LiteralPath $out -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -like 'dl_*' } | ForEach-Object { Remove-Item -Recurse -Force -LiteralPath $_.FullName -ErrorAction SilentlyContinue }
    }
    if(-not (Test-Path -LiteralPath $dest)){ $tab.Add($tag + ';' + $y + ';0;;;;;;;;;;;;;;'); Say ('  ' + $tag + ' ' + $y + ': NESSUN DATO'); continue }
    $dFrom = [datetime]::ParseExact($from,'yyyy-MM-dd',[Globalization.CultureInfo]::InvariantCulture)
    $dTo = [datetime]::ParseExact($to,'yyyy-MM-dd',[Globalization.CultureInfo]::InvariantCulture)
    if($dTo -gt $yesterday){ $dTo = $yesterday }
    $exp = WeekdaysBetween $dFrom $dTo
    $st = $null
    if($useCs){ try { $st = ([AbtgStats]::Run($dest)).Split(';') } catch { $st = $null } }
    if($null -eq $st){
      $l1 = Get-Content -LiteralPath $dest -TotalCount 2
      $l9 = Get-Content -LiteralPath $dest -Tail 1
      $fa = ([string]$l1[1]).Split(','); $fb = ([string]$l9).Split(',')
      $nr = [IO.File]::ReadAllLines($dest).Count - 1
      $st = @([string]$nr,'','','','',$fa[0],$fb[0],$fa[1],$fb[4],'','','')
    }
    $nrows = [int64]$st[0]
    $tot += $nrows
    $o1v = [double]::Parse($st[7], [Globalization.CultureInfo]::InvariantCulture)
    $c9v = [double]::Parse($st[8], [Globalization.CultureInfo]::InvariantCulture)
    $pct = 0; if($o1v -ne 0){ $pct = [Math]::Round(($c9v / $o1v - 1) * 100, 1) }
    $wdd = $st[1]; $miss = ''
    if($wdd -ne ''){ $miss = [string]($exp - [int]$wdd) }
    $tab.Add($tag + ';' + $y + ';' + $nrows + ';' + $wdd + ';' + $exp + ';' + $miss + ';' + $st[2] + ';' + $st[3] + ';' + $st[4] + ';' + (Ts $st[5]).ToString('yyyy-MM-dd HH:mm') + ';' + (Ts $st[6]).ToString('yyyy-MM-dd HH:mm') + ';' + $st[7] + ';' + $st[8] + ';' + $pct.ToString([Globalization.CultureInfo]::InvariantCulture) + ';' + $st[9] + ';' + $st[10] + ';' + $st[11])
    Say ('  ' + $tag + ' ' + $y + ': ' + $nrows + ' righe, feriali senza barre ' + $miss + ' -> ' + $dest)
  }
}
Say ('Totale righe M1: ' + $tot)

$tab | Set-Content -Encoding ASCII -LiteralPath (Join-Path $out 'ANNI.csv')
$S | Set-Content -Encoding UTF8 -LiteralPath (Join-Path $out 'RIEPILOGO.txt')
Stop-Transcript | Out-Null
$zip = Join-Path $res ('DUKA_INDICI_COMPLETO_' + $stamp + '.zip')
Compress-Archive -Path (Join-Path $out '*') -DestinationPath $zip -Force
$mb = [Math]::Round((Get-Item -LiteralPath $zip).Length / 1MB, 2)
Write-Host ''
Write-Host ('FILE DA ALLEGARE: ' + $zip + '  (' + $mb + ' MB)') -ForegroundColor Black -BackgroundColor Yellow
Write-Host ('Contiene RIEPILOGO.txt, ANNI.csv (righe, giorni feriali senza barre, buchi, minuti di picco e rendimento di ogni anno) e LOG.txt. I dati (IDX_<TAG>_<anno>.csv) restano in ' + $cf + ' per il passo successivo.')
Start-Process explorer.exe ('/select,"' + $zip + '"')
