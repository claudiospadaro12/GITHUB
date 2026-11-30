# MARCATORE_INVENTARIO_UBS_VERSIONI_v1
# SOLA LETTURA: elenca i file dell'EA UBS di Wim (Ultimate Breakout, .ex5/.mq5/.zip) sul PC con nome, dimensione, data e SHA256 (anche se il file e in uso), cosi si sa quali versioni ci sono (9.5, 9.8, 9.91...) e dove. Non copia, non sposta, non apre MT5, non tocca l'ottimizzazione in corso.
$ErrorActionPreference='Continue'
$stamp=(Get-Date).ToString('yyyyMMdd_HHmmss',[Globalization.CultureInfo]::InvariantCulture)
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('UBS_VERSIONI_' + $stamp + '.txt')
$roots=New-Object System.Collections.ArrayList
foreach($r in @([Environment]::GetFolderPath('Desktop'),(Join-Path $env:USERPROFILE 'Downloads'),(Join-Path $env:USERPROFILE 'Documents'),'C:\MT5_BCM_Opt','C:\MT5_BCM_Tester2','C:\MT5_Wim','C:\MT5_Backtest','C:\FTMO','C:\FTMO_P4')){ if(Test-Path -LiteralPath $r){ [void]$roots.Add($r) } }
$md=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
foreach($d in @(Get-ChildItem -LiteralPath $md -Directory -ErrorAction SilentlyContinue)){ $e=Join-Path $d.FullName 'MQL5\Experts'; if(Test-Path -LiteralPath $e){ [void]$roots.Add($e) } }
$righe=New-Object System.Collections.ArrayList
$visti=@{}
function Sha($p){ try{ $fs=[IO.File]::Open($p,'Open','Read','ReadWrite'); try{ $h=[Security.Cryptography.SHA256]::Create(); return ([BitConverter]::ToString($h.ComputeHash($fs)) -replace '-','') } finally { $fs.Dispose() } } catch { return 'NON LEGGIBILE: ' + $_.Exception.Message } }
foreach($r in $roots){
  $lista=@()
  try{ $lista=@(Get-ChildItem -LiteralPath $r -Recurse -Depth 4 -File -ErrorAction SilentlyContinue | Where-Object { ($_.Name -match 'Ultimate.?Breakout|UBS') -and ($_.Extension -in '.ex5','.mq5','.zip') -and ($_.Name -notmatch '^ANNO') }) } catch {}
  foreach($f in $lista){ if($visti.ContainsKey($f.FullName)){ continue }; $visti[$f.FullName]=1
    [void]$righe.Add([pscustomobject]@{ Nome=$f.Name; MB=[math]::Round($f.Length/1MB,2); Modificato=$f.LastWriteTime.ToString('yyyy-MM-dd HH:mm'); SHA256=(Sha $f.FullName); Percorso=$f.FullName }) }
}
$testo=@('INVENTARIO FILE UBS (sola lettura) ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + ' sul PC ' + $env:COMPUTERNAME,'')
if($righe.Count -eq 0){ $testo+='Nessun file trovato.' } else { $testo+=($righe | Sort-Object Nome,Modificato | Format-List Nome,MB,Modificato,SHA256,Percorso | Out-String -Width 250) }
Set-Content -LiteralPath $out -Value $testo -Encoding UTF8
Write-Host ('Trovati ' + $righe.Count + ' file.') -ForegroundColor Green
Write-Host ''
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
Write-Host '###   >>>   QUESTO E IL FILE DA MANDARE A CLAUDE   <<<  ###' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
