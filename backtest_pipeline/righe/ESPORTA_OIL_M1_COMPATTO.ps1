# MARCATORE_OIL_M1_COMPATTO_v1
# SOLA LETTURA dei dati: prende i file OILD_<anno>.csv (petrolio WTI M1 Dukascopy, scaricati dalla riga DUKA_OIL_COMPLETO, in Common\Files),
# tiene solo timestamp(ms UTC);open;high;low;close (toglie il volume), crea UNO zip compatto in Desktop\ABTG_RISULTATI e lo divide in pezzi da circa 24 MB da allegare alla chat.
# Non tocca MT5 ne i file originali. Con MT5 aperto o chiuso, indifferente.
$ErrorActionPreference='Continue'; $INV=[Globalization.CultureInfo]::InvariantCulture
function Fermo($m){ Write-Host ''; Write-Host ('FERMO: ' + $m) -ForegroundColor Red; return }
Add-Type -TypeDefinition @"
using System; using System.IO; using System.Text;
public static class OilCompatto {
  public static string Elabora(string inPath, string outPath) {
    long righe=0; string primo="", ultimo="";
    using (var sr = new StreamReader(inPath, Encoding.ASCII))
    using (var sw = new StreamWriter(outPath, false, new UTF8Encoding(false))) {
      string h = sr.ReadLine(); if (h == null) return "0||";
      char sep = h.IndexOf(';') >= 0 ? ';' : ',';
      string[] hs = h.Trim().ToLowerInvariant().Split(sep);
      int it=Array.IndexOf(hs,"timestamp"); if (it<0) it=Array.IndexOf(hs,"time");
      int io=Array.IndexOf(hs,"open"), ih=Array.IndexOf(hs,"high"), il=Array.IndexOf(hs,"low"), ic=Array.IndexOf(hs,"close");
      if (it<0||io<0||ih<0||il<0||ic<0) return "-1|intestazione non riconosciuta: " + h + "|";
      sw.Write("ts;open;high;low;close\n");
      string line;
      while ((line = sr.ReadLine()) != null) {
        if (line.Length < 10) continue;
        string[] f = line.Split(sep);
        if (f.Length <= ic) continue;
        sw.Write(f[it]); sw.Write(';'); sw.Write(f[io]); sw.Write(';'); sw.Write(f[ih]); sw.Write(';'); sw.Write(f[il]); sw.Write(';'); sw.Write(f[ic]); sw.Write('\n');
        if (righe == 0) primo = f[it]; ultimo = f[it]; righe++;
      }
    }
    return righe + "|" + primo + "|" + ultimo;
  }
}
"@
$desk=[Environment]::GetFolderPath('Desktop'); $od=Join-Path $desk 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$stamp=(Get-Date).ToString('yyyyMMdd_HHmmss',$INV)
$cf=Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files'
$fonti=@(Get-ChildItem -LiteralPath $cf -Filter 'OILD_*.csv' -File -ErrorAction SilentlyContinue | Where-Object { $_.Name -match '^OILD_(\d{4})\.csv$' } | Sort-Object Name)
if($fonti.Count -eq 0){ Fermo ('non trovo OILD_<anno>.csv in ' + $cf + '. Sono i file creati dalla riga DUKA_OIL_COMPLETO: se sono su un altro PC, lancia la riga li.'); return }
Write-Host ('File trovati: ' + $fonti.Count + ' in ' + $cf) -ForegroundColor Green
$W=Join-Path $env:TEMP ('oil_compatto_' + $stamp); New-Item -ItemType Directory -Force -Path $W | Out-Null
$indice=@('anno;righe;primo_ts_ms;ultimo_ts_ms;dimensione_originale_MB')
$errori=0
foreach($f in $fonti){
  $anno=$f.Name.Substring(5,4); $out=Join-Path $W ('OIL_M1_' + $anno + '.csv'); $res=''
  try { $res=[OilCompatto]::Elabora($f.FullName,$out) } catch { $res=('-1|errore: ' + $_.Exception.Message + '|') }
  $campi=$res -split '\|'
  if([long]$campi[0] -lt 0){ Write-Host ('  ' + $anno + ': ERRORE ' + $campi[1]) -ForegroundColor Red; $errori++ } else { Write-Host ('  ' + $anno + ': ' + $campi[0] + ' righe') }
  $indice += ($anno + ';' + $campi[0] + ';' + $campi[1] + ';' + $campi[2] + ';' + [math]::Round($f.Length/1MB,1))
}
Set-Content -LiteralPath (Join-Path $W 'INDICE_OIL_M1.txt') -Value $indice -Encoding ASCII
if($errori -gt 0){ Fermo ('errori su ' + $errori + ' file: guarda sopra, non allegare nulla.'); return }
$zip=Join-Path $od ('OIL_M1_COMPATTO_' + $stamp + '.zip'); Remove-Item -LiteralPath $zip -Force -ErrorAction SilentlyContinue
Compress-Archive -Path (Join-Path $W '*') -DestinationPath $zip -Force
$lun=(Get-Item -LiteralPath $zip).Length; Write-Host ('Zip compatto: ' + [math]::Round($lun/1MB,1) + ' MB') -ForegroundColor Cyan
$maxp=24MB; $np=[int][math]::Ceiling($lun/$maxp); $dim=[long][math]::Ceiling($lun/$np)
$sha=(Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash
$ingresso=[IO.File]::OpenRead($zip); $parti=@()
try{ $buf=New-Object byte[] (4MB); foreach($k in 1..$np){ $pp=Join-Path $od ('OIL_M1_COMPATTO_' + $stamp + '_PARTE' + $k + 'di' + $np + '.bin'); $fs=[IO.File]::Create($pp); try{ $resto=$dim; while($resto -gt 0){ $n=$ingresso.Read($buf,0,[int][math]::Min($buf.Length,$resto)); if($n -le 0){ break }; $fs.Write($buf,0,$n); $resto-=$n } } finally { $fs.Dispose() }; $parti += Get-Item -LiteralPath $pp } } finally { $ingresso.Dispose() }
if((($parti | Measure-Object Length -Sum).Sum) -ne $lun){ Fermo 'la somma dei pezzi non coincide con lo zip: non allegare.'; return }
Remove-Item -LiteralPath $W -Recurse -Force -ErrorAction SilentlyContinue
Write-Host ('SHA256 dello zip (per il controllo): ' + $sha) -ForegroundColor Gray
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT: TUTTI I PEZZI  ##########' -ForegroundColor Black -BackgroundColor Yellow
foreach($o in $parti){ Write-Host ($o.FullName + '  ' + [math]::Round($o.Length/1MB,1) + ' MB') -ForegroundColor Black -BackgroundColor Yellow }
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $parti[0].FullName + '"') }catch{}
