# MARCATORE_TROVA_SPECMULTI_v1
# Cerca sul PC/VPS il terminale collegato al conto 10105439 (config\common.ini e logs), installa e compila li' lo script di SOLA LETTURA ABTG_SpecMulti. Non apre ordini, non tocca EA, non chiude il terminale, non scrive password.
$ErrorActionPreference='Continue'
$CONTO=$env:CONTO_CERCATO; if(-not $CONTO){ $CONTO='10105439' }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='455f25839f3a682a7476e2bb3917b7ea9cbc60f9'; $SHA='0111DBFDACD4F3255A268D285D9EF9D72FCA9803CD0837E3AC842E182FFFFE58'
function Leggi($p){ try{ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $by=$ms.ToArray() } finally { $fs.Dispose() }; if($by.Length -ge 2 -and $by[0] -eq 255 -and $by[1] -eq 254){ $tx=[Text.Encoding]::Unicode.GetString($by) } else { $tx=[Text.Encoding]::UTF8.GetString($by) }; return $tx.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }catch{ return '' } }
# 1) cartelle candidate: dati in AppData e cartelle con terminal64.exe sotto C:\ (portabili)
$cand=New-Object System.Collections.Generic.List[object]
$base=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
if(Test-Path -LiteralPath $base){ foreach($dd in Get-ChildItem -LiteralPath $base -Directory -ErrorAction SilentlyContinue){ if(Test-Path -LiteralPath (Join-Path $dd.FullName 'config')){ $inst=''; $of=Join-Path $dd.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $inst=((Leggi $of) -replace "[\r\n]",'').Trim().TrimEnd('\') }; $cand.Add([pscustomobject]@{Dati=$dd.FullName;Inst=$inst;Portabile=$false}) } } }
foreach($exe in Get-ChildItem -Path 'C:\' -Filter 'terminal64.exe' -Recurse -Depth 3 -ErrorAction SilentlyContinue){ $dr=$exe.DirectoryName; if($dr -like '*\Program Files*'){ continue }; if(Test-Path -LiteralPath (Join-Path $dr 'config')){ $cand.Add([pscustomobject]@{Dati=$dr;Inst=$dr;Portabile=$true}) } }
Write-Host ('Terminali trovati: ' + $cand.Count) -ForegroundColor Cyan
# 2) chi ha il conto
$ok=New-Object System.Collections.Generic.List[object]
foreach($c in $cand){
  $hit=$false
  foreach($ci in (Join-Path $c.Dati 'config\common.ini'),(Join-Path $c.Dati 'Config\common.ini')){ if(Test-Path -LiteralPath $ci){ if((Leggi $ci) -match ('Login\s*=\s*' + $CONTO)){ $hit=$true } } }
  if(-not $hit){ foreach($lg in (Get-ChildItem -LiteralPath (Join-Path $c.Dati 'logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 6)){ if((Leggi $lg.FullName) -match ("'" + $CONTO + "'")){ $hit=$true; break } } }
  $hasMql=Test-Path -LiteralPath (Join-Path $c.Dati 'MQL5')
  $segno=$(if($hit){'<-- CONTO ' + $CONTO}else{''})
  Write-Host ('  ' + $c.Dati + '   installazione: ' + $(if($c.Inst){$c.Inst}else{'-'}) + '   portabile: ' + $c.Portabile + '   MQL5: ' + $hasMql + '   ' + $segno) -ForegroundColor $(if($hit){'Green'}else{'Gray'})
  if($hit){ $ok.Add($c) }
}
if($ok.Count -eq 0){ Write-Host ('MI FERMO: nessun terminale con il conto ' + $CONTO + ' trovato su questo PC. Se sei sul PC sbagliato, lancia la riga sul VPS. Altrimenti incolla qui l elenco sopra.') -ForegroundColor Red; return }
$T0=$ok[0]; if($ok.Count -gt 1){ Write-Host 'PIU di uno: uso il primo (il piu probabile e quello con MQL5 e logs recenti).' -ForegroundColor Yellow; foreach($c in $ok){ if(Test-Path -LiteralPath (Join-Path $c.Dati 'MQL5')){ $T0=$c; break } } }
$DATI=$T0.Dati
# 3) scarica e verifica
$tmp=Join-Path $env:TEMP 'ABTG_SpecMulti.mq5'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_SpecMulti.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
$HH=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($HH -ne $SHA){ Write-Host ('MI FERMO: SHA256 diverso: ' + $HH) -ForegroundColor Red; return }
$dst=Join-Path $DATI 'MQL5\Scripts\ABTG\ABTG_SpecMulti.mq5'
New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; Copy-Item -LiteralPath $tmp -Destination $dst -Force
Write-Host ('Script copiato in: ' + $dst) -ForegroundColor Green
# 4) compila
$MEE=''; if($T0.Inst){ $MEE=Join-Path $T0.Inst 'metaeditor64.exe' }
if($MEE -and (Test-Path -LiteralPath $MEE)){
  $lg2=Join-Path $env:TEMP 'ABTG_SpecMulti_reale.log'; Remove-Item -LiteralPath $lg2 -Force -ErrorAction SilentlyContinue
  $arg='/compile:"' + $dst + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg2 + '"'; if($T0.Portabile){ $arg=$arg + ' /portable' }
  [void](Start-Process -FilePath $MEE -ArgumentList $arg -PassThru -Wait)
  $lgt=''; if(Test-Path -LiteralPath $lg2){ $lgt=Leggi $lg2 }; $mm=[regex]::Match($lgt,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*')
  $ex5=[IO.Path]::ChangeExtension($dst,'.ex5')
  if((Test-Path -LiteralPath $ex5) -and $mm.Success -and $mm.Groups[1].Value -eq '0'){ Write-Host 'Compilato (0 errori).' -ForegroundColor Green } else { Write-Host ('Compilazione non riuscita: ' + $lgt) -ForegroundColor Yellow; Write-Host 'Apri MetaEditor (F4) nel terminale, cerca Script\ABTG\ABTG_SpecMulti e premi F7.' -ForegroundColor Yellow }
} else { Write-Host 'Non trovo MetaEditor: nel terminale premi F4, cerca Script\ABTG\ABTG_SpecMulti e compila con F7.' -ForegroundColor Yellow }
Write-Host ''
Write-Host ('##########  ORA IN MT5 (terminale del conto ' + $CONTO + ')  ##########') -ForegroundColor Black -BackgroundColor Yellow
Write-Host 'Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_SpecMulti su un grafico (mercato aperto).' -ForegroundColor Black -BackgroundColor Yellow
Write-Host ('Poi, in questa stessa finestra, incolla:   $env:BCM_DATI=' + [char]39 + $DATI + [char]39 + '   e rilancia la riga RIGA_CONTROLLA_SPEC_REALE.') -ForegroundColor Black -BackgroundColor Yellow
