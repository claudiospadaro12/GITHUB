# MARCATORE_INSTALLA_FESTIVI_REALE_v2
# PER IL VPS (o il PC) dove gira il terminale del conto REALE BCM 10105439. Installa (SHA256 verificati) ABTG_FestiviGuard, il suo calendario in ORA BCM (file DIVERSO da quello FTMO, per non toccarlo) e il preset con i magic del reale, poi COMPILA l'EA. NON attacca nessun EA, NON chiude il terminale, NON tocca ordini, posizioni, grafici, password.
$ErrorActionPreference='Continue'
$CONTO='10105439'
$RIGHE=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:RIGHE.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ try { $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() } } catch { return '' }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').TrimStart([char]0xFEFF) }
$DATI=$env:BCM_DATI; $INST=''
if(-not $DATI){
  $cand=New-Object System.Collections.Generic.List[object]
  $base=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
  if(Test-Path -LiteralPath $base){ foreach($dd in Get-ChildItem -LiteralPath $base -Directory -ErrorAction SilentlyContinue){ if(Test-Path -LiteralPath (Join-Path $dd.FullName 'config')){ $ist=''; $of=Join-Path $dd.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $ist=((Leggi $of) -replace "[\r\n]",'').Trim().TrimEnd('\') }; $cand.Add([pscustomobject]@{Dati=$dd.FullName;Inst=$ist}) } } }
  foreach($exe in Get-ChildItem -Path 'C:\' -Filter 'terminal64.exe' -Recurse -Depth 3 -ErrorAction SilentlyContinue){ $dr=$exe.DirectoryName; if($dr -like '*\Program Files*'){ continue }; if(Test-Path -LiteralPath (Join-Path $dr 'config')){ $cand.Add([pscustomobject]@{Dati=$dr;Inst=$dr}) } }
  $ok=@(); foreach($c in $cand){ $hit=$false
    foreach($ci in (Join-Path $c.Dati 'config\common.ini'),(Join-Path $c.Dati 'Config\common.ini')){ if(Test-Path -LiteralPath $ci){ if((Leggi $ci) -match ('Login\s*=\s*' + $CONTO)){ $hit=$true } } }
    if(-not $hit){ foreach($lg in (Get-ChildItem -LiteralPath (Join-Path $c.Dati 'logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 6)){ if((Leggi $lg.FullName) -match ("'" + $CONTO + "'")){ $hit=$true; break } } }
    if($hit -and (Test-Path -LiteralPath (Join-Path $c.Dati 'MQL5'))){ $ok += $c } }
  if($ok.Count -eq 0){ Write-Host ('MI FERMO: nessun terminale con il conto ' + $CONTO + ' e cartella MQL5 su questo PC. Se sei sul PC sbagliato, lancia la riga sul VPS; oppure imposta $env:BCM_DATI con la cartella dati del terminale reale.') -ForegroundColor Red; return }
  if($ok.Count -gt 1){ Write-Host 'Terminali col conto reale trovati:' -ForegroundColor Yellow; for($i=0;$i -lt $ok.Count;$i++){ Write-Host (' [' + $i + '] ' + $ok[$i].Inst + '   dati: ' + $ok[$i].Dati) }
    $sc=Read-Host 'Numero del terminale del REALE'; if($sc -notmatch '^\d+$' -or [int]$sc -ge $ok.Count){ Write-Host 'MI FERMO: scelta non valida.' -ForegroundColor Red; return }; $TERM=$ok[[int]$sc] } else { $TERM=$ok[0] }
  $DATI=$TERM.Dati; $INST=$TERM.Inst }
else { $DATI=$DATI.TrimEnd('\'); $of=Join-Path $DATI 'origin.txt'; if(Test-Path -LiteralPath $of){ $INST=((Leggi $of) -replace "[\r\n]",'').Trim().TrimEnd('\') } else { $INST=$DATI } }
$INST=([string]$INST).Trim([char]0xFEFF,' ').TrimEnd('\'); $DATI=([string]$DATI).Trim([char]0xFEFF,' ')
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + '\MQL5') -ForegroundColor Red; return }
$MEE=Join-Path $INST 'metaeditor64.exe'
if(-not (Test-Path -LiteralPath $MEE)){ Write-Host ('MI FERMO: non trovo ' + $MEE + ' (installazione del reale: ' + $INST + ')') -ForegroundColor Red; return }
if(@(Get-Process -Name metaeditor64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -and $_.Path.StartsWith($INST + '\',[StringComparison]::OrdinalIgnoreCase) }).Count -gt 0){ Write-Host 'MI FERMO: chiudi MetaEditor di questo terminale (il terminale MT5 e i tuoi ordini restano com e).' -ForegroundColor Red; return }
Dire ('FESTIVIGUARD PER IL REALE ' + $CONTO + '  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   installazione: ' + $INST + '   dati: ' + $DATI) Cyan
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='32d639c09ee4b92d91143398b485f480a8cd2e23'
$LISTA=@(
  @('mql5/Experts/ABTG_FestiviGuard.mq5','MQL5\Experts\ABTG','ABTG_FestiviGuard.mq5','CBF094F8E9C3443E5AC98C758D491D9B451200D1824CA3EA630CDC408CA22C7B'),
  @('mql5/Files/abtg_festivi_reale.csv','COMMON','abtg_festivi_reale.csv','74265DA66E9EA9D95F53262E40E2A577D071A62DC54EB8338F034282DA5DE88A'),
  @('forward_demo/FESTIVIGUARD_REALE/FestiviGuard_REALE.set','MQL5\Presets','FestiviGuard_REALE.set','1F513EBD653DE481DE90EE900897CB4602DA931A4FBB3834EA8A05A5D3BFD065')
)
$W=Join-Path $env:TEMP 'reale_festivi_install'; New-Item -ItemType Directory -Force -Path $W | Out-Null
foreach($it in $LISTA){ $tmp=Join-Path $W $it[2]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/' + $it[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $it[3]){ Write-Host ('MI FERMO: SHA256 diverso per ' + $it[2] + ': ' + $H) -ForegroundColor Red; return } }
foreach($it in $LISTA){ $tmp=Join-Path $W $it[2]; $cart=$(if($it[1] -eq 'COMMON'){ Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files' } else { Join-Path $DATI $it[1] }); New-Item -ItemType Directory -Force -Path $cart | Out-Null; $dst=Join-Path $cart $it[2]
  if((Test-Path -LiteralPath $dst) -and ((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -ne $it[3])){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss')) -Force }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; Dire ('Installato: ' + $it[1] + '\' + $it[2]) Green }
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$stamp=(Get-Date).ToString('yyyyMMdd_HHmm'); $logTot=Join-Path $od ('REALE_FESTIVI_' + $stamp + '.txt')
$src=Join-Path $DATI 'MQL5\Experts\ABTG\ABTG_FestiviGuard.mq5'; $ex5=[IO.Path]::ChangeExtension($src,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue; $lg=Join-Path $W 'compila.log'
[void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $src + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
$tx=''; $esito='NESSUN LOG (metaeditor: ' + $MEE + ')'; if(Test-Path -LiteralPath $lg){ $tx=Leggi $lg; $m=[regex]::Match($tx,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*'); if($m.Success){ $esito=('errori ' + $m.Groups[1].Value + ', avvisi ' + $m.Groups[2].Value) } }
$compila=((Test-Path -LiteralPath $ex5) -and $esito -match 'errori 0')
Dire ('Compilazione ABTG_FestiviGuard: ' + $esito + $(if($compila){'  OK'}else{'  NON COMPILATO'})) $(if($compila){'Green'}else{'Red'})
foreach($l in ($tx -split "`r?`n" | Where-Object { $_ -match 'error|warning|Result' })){ $RIGHE.Add('   ' + $l.Trim()) }
Dire '' White
if($compila){
  Dire 'FATTO. Passi a mano (nessun EA e stato toccato, nessun ordine toccato):' Green
  Dire ' 1) Nel terminale del REALE: Navigatore -> Expert Advisors -> Aggiorna: ABTG_FestiviGuard e in Expert Advisors\ABTG.' Cyan
  Dire ' 2) Aprilo su UN grafico NUOVO (es. EURUSD M1, NON uno dei grafici dei set), con trading algoritmico attivo. Input -> Carica -> FestiviGuard_REALE.set (calendario abtg_festivi_reale.csv, magic del reale, InpSoloLog=false, InpTocca_Manuali=false).' Cyan
  Dire ' 3) Nel giornale Esperti deve comparire FESTIVI: 12 giorni nel calendario. Sul grafico la scritta con il prossimo festivo: 31/12/2026 alle 20:30 ora server BCM (= 21:30 FTMO = 19:30 UTC).' Cyan
  Dire ' 4) Il calendario del reale e un file DIVERSO da quello FTMO (stessa cartella Common\Files del VPS): non toccare abtg_festivi_calendario.csv.' Cyan
  Dire ' 5) In quei giorni chiude le posizioni e cancella i pendenti dei magic del reale (982xxx, 983xxx, 984xxx, 987xxx, 988xxx, 989xxx, 992xxx). Le operazioni MANUALI (magic 0) non le tocca. Per le notizie e altri giorni non agisce.' Cyan
  Dire ' 6) LIMITE: gli orari sono MISURATI sul feed FTMO e convertiti all ora BCM; non e verificato che BCM chiuda alla stessa ora. L azione e anticipata di circa un ora: prudente, ma controlla le sessioni di BCM nelle Specifiche del simbolo.' Yellow
  Dire ' 7) Oggi (24/12) NON e in calendario: se vuoi togliere ora i pendenti del reale, a mano (tasto destro > Elimina).' Yellow
} else { Dire 'L EA NON COMPILA: allega questo file.' Red }
Set-Content -LiteralPath $logTot -Value $RIGHE -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (FestiviGuard reale)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $logTot -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $logTot + '"') } catch { }
