# MARCATORE_ORO_M1_COMPATTO_v1
# SOLA LETTURA dei dati: cerca sul PC gli export FTMO dell'oro M1 (file ABTG_M1_XAUUSD_<anno>.csv dentro zip EXPORT_M1_FTMO* o in cartelle), scarta la riga aggregata 00:00 con tickvol > 2000, tiene solo time;open;high;low;close, crea UNO zip compatto sul Desktop e lo divide in pezzi da circa 24 MB da allegare alla chat. Non tocca MT5 ne i file originali.
$ErrorActionPreference='Continue'; $INV=[Globalization.CultureInfo]::InvariantCulture
function Fermo($m){ Write-Host ''; Write-Host ('FERMO: ' + $m) -ForegroundColor Red; return }
Add-Type -AssemblyName System.IO.Compression.FileSystem
Add-Type -TypeDefinition @"
using System; using System.IO; using System.Text;
public static class OroCompatta {
  public static string Elabora(Stream inp, string outPath) {
    long righe=0, scartate=0; string primo="", ultimo="";
    using (var sr = new StreamReader(inp, Encoding.ASCII))
    using (var sw = new StreamWriter(outPath, false, new UTF8Encoding(false))) {
      string h = sr.ReadLine(); if (h == null) return "0|0||";
      string[] hs = h.Trim().ToLowerInvariant().Split(';');
      int it=Array.IndexOf(hs,"time"), io=Array.IndexOf(hs,"open"), ih=Array.IndexOf(hs,"high"), il=Array.IndexOf(hs,"low"), ic=Array.IndexOf(hs,"close"), iv=Array.IndexOf(hs,"tickvol");
      if (it<0||io<0||ih<0||il<0||ic<0) return "-1|0|intestazione non riconosciuta: " + h + "|";
      sw.Write("time;open;high;low;close\n");
      string line; 
      while ((line = sr.ReadLine()) != null) {
        if (line.Length < 10) continue;
        string[] p = line.Split(';');
        if (p.Length <= ic) continue;
        string t = p[it];
        if (t.EndsWith("00:00") && iv >= 0 && p.Length > iv) { double tv; if (double.TryParse(p[iv], System.Globalization.NumberStyles.Float, System.Globalization.CultureInfo.InvariantCulture, out tv) && tv > 2000) { scartate++; continue; } }
        sw.Write(t); sw.Write(';'); sw.Write(p[io]); sw.Write(';'); sw.Write(p[ih]); sw.Write(';'); sw.Write(p[il]); sw.Write(';'); sw.Write(p[ic]); sw.Write('\n');
        if (righe == 0) primo = t; ultimo = t; righe++;
      }
    }
    return righe + "|" + scartate + "|" + primo + "|" + ultimo;
  }
}
"@
$desk=[Environment]::GetFolderPath('Desktop'); $od=Join-Path $desk 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$stamp=(Get-Date).ToString('yyyyMMdd_HHmmss',$INV)
$radici=@($desk, $od, (Join-Path $env:USERPROFILE 'Downloads'), (Join-Path $env:USERPROFILE 'Documents')) | Select-Object -Unique | Where-Object { Test-Path -LiteralPath $_ }
Write-Host 'Cerco gli export dell oro M1 (puo richiedere qualche minuto)...' -ForegroundColor Cyan
$cand=@{}   # anno -> @{tipo;path;entry;size}
function Registra($anno,$tipo,$path,$entry,$size){ if((-not $cand.ContainsKey($anno)) -or ($size -gt $cand[$anno].size)){ $cand[$anno]=@{ tipo=$tipo; path=$path; entry=$entry; size=$size } } }
foreach($r in $radici){
  foreach($z in @(Get-ChildItem -LiteralPath $r -Recurse -Filter '*.zip' -File -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'EXPORT_M1|ORO|XAU|FTMO' -and $_.Name -notmatch 'ANNO_ORO_GRADINI|CICLOEXP|ORO_M1_COMPATTO' })){
    try { $a=[IO.Compression.ZipFile]::OpenRead($z.FullName); foreach($e in $a.Entries){ if($e.Name -match '^ABTG_M1_XAUUSD_(\d{4})\.csv$'){ Registra $matches[1] 'zip' $z.FullName $e.FullName $e.Length } }; $a.Dispose() } catch { Write-Host ('  (zip non leggibile: ' + $z.Name + ')') -ForegroundColor DarkYellow }
  }
  foreach($f in @(Get-ChildItem -LiteralPath $r -Recurse -Filter 'ABTG_M1_XAUUSD_*.csv' -File -ErrorAction SilentlyContinue)){ if($f.Name -match '^ABTG_M1_XAUUSD_(\d{4})\.csv$'){ Registra $matches[1] 'file' $f.FullName '' $f.Length } }
}
if($cand.Count -eq 0){ Fermo 'non trovo nessun ABTG_M1_XAUUSD_<anno>.csv ne in zip ne in cartelle (Desktop, ABTG_RISULTATI, Download, Documenti). Mandami uno screenshot: faro una riga di export.'; return }
$anni=@($cand.Keys | Sort-Object)
Write-Host ('Anni trovati: ' + $anni.Count + '  (' + $anni[0] + ' - ' + $anni[-1] + ')') -ForegroundColor Green
$mancano=@(); for($y=[int]$anni[0]; $y -le [int]$anni[-1]; $y++){ if(-not $cand.ContainsKey([string]$y)){ $mancano += $y } }
if($mancano.Count -gt 0){ Write-Host ('ATTENZIONE: anni mancanti nel mezzo: ' + ($mancano -join ', ')) -ForegroundColor Yellow }
$W=Join-Path $env:TEMP ('oro_compatto_' + $stamp); New-Item -ItemType Directory -Force -Path $W | Out-Null
$indice=@('anno;righe;scartate_00:00;primo;ultimo;origine')
foreach($y in $anni){
  $c=$cand[$y]; $out=Join-Path $W ('XAU_M1_' + $y + '.csv'); $res=''
  try {
    if($c.tipo -eq 'zip'){ $a=[IO.Compression.ZipFile]::OpenRead($c.path); $e=$a.GetEntry($c.entry); $s=$e.Open(); $res=[OroCompatta]::Elabora($s,$out); $s.Dispose(); $a.Dispose() }
    else { $s=[IO.File]::OpenRead($c.path); $res=[OroCompatta]::Elabora($s,$out); $s.Dispose() }
  } catch { $res=('-1|0|errore: ' + $_.Exception.Message + '|') }
  $p=$res -split '\|'
  if([long]$p[0] -lt 0){ Write-Host ('  ' + $y + ': ERRORE ' + $p[2]) -ForegroundColor Red } else { Write-Host ('  ' + $y + ': ' + $p[0] + ' righe, scartate ' + $p[1] + ', ' + $p[2] + ' -> ' + $p[3]) }
  $indice += ($y + ';' + $p[0] + ';' + $p[1] + ';' + $p[2] + ';' + $p[3] + ';' + $c.path)
}
Set-Content -LiteralPath (Join-Path $W 'INDICE_ORO_M1.txt') -Value $indice -Encoding ASCII
$zip=Join-Path $od ('ORO_M1_COMPATTO_' + $stamp + '.zip'); Remove-Item -LiteralPath $zip -Force -ErrorAction SilentlyContinue
Compress-Archive -Path (Join-Path $W '*') -DestinationPath $zip -Force
$len=(Get-Item -LiteralPath $zip).Length; Write-Host ('Zip compatto: ' + [math]::Round($len/1MB,1) + ' MB') -ForegroundColor Cyan
$maxp=24MB; $np=[int][math]::Ceiling($len/$maxp); $sz=[long][math]::Ceiling($len/$np)
$sha=(Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash
$in=[IO.File]::OpenRead($zip); $parti=@()
try{ $buf=New-Object byte[] (4MB); foreach($k in 1..$np){ $p2=Join-Path $od ('ORO_M1_COMPATTO_' + $stamp + '_PARTE' + $k + 'di' + $np + '.bin'); $fs=[IO.File]::Create($p2); try{ $rest=$sz; while($rest -gt 0){ $n=$in.Read($buf,0,[int][math]::Min($buf.Length,$rest)); if($n -le 0){ break }; $fs.Write($buf,0,$n); $rest-=$n } } finally { $fs.Dispose() }; $parti += Get-Item -LiteralPath $p2 } } finally { $in.Dispose() }
if((($parti | Measure-Object Length -Sum).Sum) -ne $len){ Fermo 'la somma dei pezzi non coincide con lo zip: non allegare.'; return }
Remove-Item -LiteralPath $W -Recurse -Force -ErrorAction SilentlyContinue
Write-Host ('SHA256 dello zip (per il controllo): ' + $sha) -ForegroundColor Gray
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT: TUTTI I PEZZI  ##########' -ForegroundColor Black -BackgroundColor Yellow
foreach($o in $parti){ Write-Host ($o.FullName + '  ' + [math]::Round($o.Length/1MB,1) + ' MB') -ForegroundColor Black -BackgroundColor Yellow }
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $parti[0].FullName + '"') }catch{}
