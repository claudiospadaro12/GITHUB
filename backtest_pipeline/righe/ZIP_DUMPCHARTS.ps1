# MARCATORE_ZIP_DUMPCHARTS_v1
# SOLA LETTURA. Cerca nei terminali MT5 di questo PC la fotografia fatta da ABTG_DumpCharts (indice MQL5\Files\ABTG_DUMP_INDEX.csv + modelli ABTG_DUMP_nn.tpl), dice di quale terminale e quanti minuti fa, elenca grafico per grafico (simbolo, periodo, EA, magic) e crea UNO zip da allegare in Desktop\ABTG_RISULTATI. Non tocca ordini, EA, grafici.
$ErrorActionPreference='Continue'
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function LeggiTx($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }
  if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ return [Text.Encoding]::Unicode.GetString($b).TrimStart([char]0xFEFF) } else { return [Text.Encoding]::UTF8.GetString($b) } }
$base=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
$trovati=@()
if($env:DUMP_DATI){ $trovati += [pscustomobject]@{Dati=$env:DUMP_DATI} }
else { foreach($dd in @(Get-ChildItem -LiteralPath $base -Directory -ErrorAction SilentlyContinue)){ if(Test-Path -LiteralPath (Join-Path $dd.FullName 'MQL5\Files\ABTG_DUMP_INDEX.csv')){ $trovati += [pscustomobject]@{Dati=$dd.FullName} } } }
if($trovati.Count -eq 0){ Write-Host 'NESSUNA fotografia trovata (nessun ABTG_DUMP_INDEX.csv nei terminali di questo PC). Hai trascinato ABTG_DumpCharts su un grafico? Controlla il giornale Esperti del terminale: deve dire "ABTG_DumpCharts: salvati N grafici".' -ForegroundColor Red; return }
Dire ('TERMINALI CON UNA FOTOGRAFIA (' + $trovati.Count + '):') Cyan
$lista=@()
foreach($tt in $trovati){ $ix=Join-Path $tt.Dati 'MQL5\Files\ABTG_DUMP_INDEX.csv'; if(-not (Test-Path -LiteralPath $ix)){ Dire ('  ' + $tt.Dati + '  (indice assente)') Red; continue }
  $eta=[int]((Get-Date)-(Get-Item -LiteralPath $ix).LastWriteTime).TotalMinutes
  $orig=''; $of=Join-Path $tt.Dati 'origin.txt'; if(Test-Path -LiteralPath $of){ $orig=((LeggiTx $of) -replace "[\r\n\0]",'').Trim() }
  $n=@((LeggiTx $ix) -split "`r?`n" | Where-Object { $_.Trim() -ne '' }).Count - 1
  Dire ('  ' + $eta + ' minuti fa | ' + $n + ' grafici | installazione: ' + $orig + ' | dati: ' + $tt.Dati) White
  $lista += [pscustomobject]@{Dati=$tt.Dati;Eta=$eta;Orig=$orig;Ix=$ix} }
if($lista.Count -eq 0){ return }
$sc=@($lista | Sort-Object Eta)[0]
Dire '' White; Dire ('USO LA PIU RECENTE: ' + $sc.Orig + '  (' + $sc.Eta + ' minuti fa)') Cyan
if($sc.Orig -like '*FTMO*'){ Dire '  ATTENZIONE: questo e il terminale FTMO, non il reale. Per il reale imposta prima $env:DUMP_DATI con la cartella dati del reale e rilancia.' Yellow }
$dirT=@((Join-Path $sc.Dati 'MQL5\Profiles\Templates'),(Join-Path $sc.Dati 'Profiles\Templates'))
$tmp=Join-Path $env:TEMP ('DUMPCHARTS_' + (Get-Date).ToString('yyyyMMdd_HHmmss')); New-Item -ItemType Directory -Force -Path $tmp | Out-Null
Copy-Item -LiteralPath $sc.Ix -Destination (Join-Path $tmp 'ABTG_DUMP_INDEX.csv') -Force
$nTpl=0; $senza=0
Dire '' White; Dire 'GRAFICI NELLA FOTOGRAFIA (simbolo periodo | EA | magic):' Cyan
foreach($rg in ((LeggiTx $sc.Ix) -split "`r?`n" | Select-Object -Skip 1)){ $cp=$rg -split ';'; if($cp.Count -lt 6){ continue }
  $tpf=$null; foreach($d2 in $dirT){ $cand=Join-Path $d2 $cp[4]; if(Test-Path -LiteralPath $cand){ $tpf=$cand; break } }
  if(-not $tpf){ $senza++; Dire ('  ' + $cp[2] + ' ' + $cp[3] + ' | modello ' + $cp[4] + ' NON TROVATO') Yellow; continue }
  Copy-Item -LiteralPath $tpf -Destination (Join-Path $tmp $cp[4]) -Force; $nTpl++
  $tx=LeggiTx $tpf; $ea=''; $m1=[regex]::Match($tx,'(?s)<expert>\s*name=([^\r\n]+)'); if($m1.Success){ $ea=$m1.Groups[1].Value.Trim() }
  $mg=''; $m2=[regex]::Match($tx,'(?m)^(EA_MagicNumber|ST1_MagicNumber|InpMagic)=(.*)$'); if($m2.Success){ $mg=$m2.Groups[2].Value.Trim() }
  Dire ('  ' + $cp[2].PadRight(10) + ($cp[3] -replace '^PERIOD_','').PadRight(6) + '| ' + $ea.PadRight(36) + '| magic ' + $mg) Gray }
Dire ('Modelli copiati: ' + $nTpl + ' (mancanti: ' + $senza + ')') White
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$zip=Join-Path $od ('DUMPCHARTS_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.zip'); Remove-Item -LiteralPath $zip -Force -ErrorAction SilentlyContinue
Compress-Archive -Path (Join-Path $tmp '*') -DestinationPath $zip -Force
Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue
Set-Content -LiteralPath ([IO.Path]::ChangeExtension($zip,'.txt')) -Value $R -Encoding UTF8
Dire '' White
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (fotografia dei grafici)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $zip -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $zip + '"') } catch { }
