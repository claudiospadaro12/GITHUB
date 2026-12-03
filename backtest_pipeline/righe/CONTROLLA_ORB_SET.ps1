# MARCATORE_CONTROLLA_ORB_SET_v1
# SOLA LETTURA. Controlla sul terminale BCM (demo 50503635): EA ABTG_ORB_Semi compilato, preset (SHA256), grafici con l'EA (simbolo, TF, input contro il preset giusto) e le righe di avvio nel giornale Esperti. Non tocca ordini, grafici ne file del terminale.
$ErrorActionPreference='Continue'
$CONTO='50503635'
$R=New-Object System.Collections.Generic.List[string]; $nOk=0
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ $b=[IO.File]::ReadAllBytes($p); if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
function Uguale($a,$b){ $x=0.0; $y=0.0; $ci=[Globalization.CultureInfo]::InvariantCulture; if([double]::TryParse($a,[Globalization.NumberStyles]::Float,$ci,[ref]$x) -and [double]::TryParse($b,[Globalization.NumberStyles]::Float,$ci,[ref]$y)){ return ([Math]::Abs($x-$y) -lt 0.000000001) }; return ($a -ieq $b) }
function LeggiSet($p){ $h=@{}; foreach($l in ((Leggi $p) -split "`r?`n")){ $l=$l.Trim(); if($l.Length -eq 0 -or $l.StartsWith(';')){ continue }; $i=$l.IndexOf('='); if($i -gt 0){ $h[$l.Substring(0,$i)]=$l.Substring($i+1).Split('|')[0] } }; return $h }
$baseT=Join-Path $env:APPDATA 'MetaQuotes\Terminal'; $DATI=$env:BCM_DATI
if(-not $DATI){ $cand=@()
  foreach($d in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ if(-not (Test-Path -LiteralPath (Join-Path $d.FullName 'MQL5'))){ continue }
    $f=@(Get-ChildItem -LiteralPath (Join-Path $d.FullName 'config'),(Join-Path $d.FullName 'logs') -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 8)
    if($f.Count -gt 0 -and [bool]($f | Select-String -SimpleMatch -Pattern $CONTO -List -ErrorAction SilentlyContinue)){ $cand += $d.FullName } }
  if($cand.Count -eq 1){ $DATI=$cand[0] }
  elseif($cand.Count -gt 1){ Write-Host ('Terminali con tracce del conto ' + $CONTO + ':') -ForegroundColor Yellow; for($i=0;$i -lt $cand.Count;$i++){ Write-Host (' [' + $i + '] ' + $cand[$i]) }; $s=Read-Host 'Numero del terminale'; if($s -notmatch '^\d+$' -or [int]$s -ge $cand.Count){ Write-Host 'MI FERMO: scelta non valida.' -ForegroundColor Red; return }; $DATI=$cand[[int]$s] }
  else { Write-Host ('MI FERMO: non trovo un terminale con tracce del conto ' + $CONTO + '. Imposta prima $env:BCM_DATI con la cartella dati del terminale (File > Apri cartella dati).') -ForegroundColor Red; return } }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: ' + $DATI + ' non ha la cartella MQL5.') -ForegroundColor Red; return }
Dire ('CONTROLLO ORB SEMI  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$SETS=@(
 @{sim='XAUUSD'; set='ABTG_ORB_Semi_XAUUSD.set'; sha='7A32DDF681C17AC9E2C194D050183AEF5365AD20BFFCDBA6D926C38747C49057'; min='5'},
 @{sim='NASUSD'; set='ABTG_ORB_Semi_NASUSD.set'; sha='187633850C6D6C831E03CED09F2CE7ECD1A7B0133A33CCCE0C11CEAEC48A2CF0'; min='15'},
 @{sim='U30USD'; set='ABTG_ORB_Semi_U30USD.set'; sha='7DF1700D4248347E15F0F64E38C91083B8F8AB058EADE51B94A4AFBF8FD8EEA7'; min='15'})
Dire '' White
Dire '1) EA COMPILATO' Cyan
$ex=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Experts') -Recurse -Filter 'ABTG_ORB_Semi.ex5' -ErrorAction SilentlyContinue)
if($ex.Count -gt 0){ Dire ('  OK       ' + $ex[0].FullName.Replace($DATI,'...') + '  (' + $ex[0].LastWriteTime.ToString('yyyy-MM-dd HH:mm') + ')') Green } else { Dire '  MANCA    ABTG_ORB_Semi.ex5 (EA non compilato su questo terminale)' Red }
Dire '' White
Dire '2) PRESET in MQL5\Presets (SHA256 contro quello giusto)' Cyan
foreach($a in $SETS){ $p=Join-Path $DATI ('MQL5\Presets\' + $a.set); if(-not (Test-Path -LiteralPath $p)){ Dire ('  MANCA    ' + $a.set) Red; continue }
  $h=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToUpperInvariant(); if($h -eq $a.sha){ Dire ('  OK       ' + $a.set) Green } else { Dire ('  DIVERSO  ' + $a.set + '  (modificato o versione vecchia)') Yellow } }
Dire '' White
Dire '3) GRAFICI CON L EA (profili salvati: se hai attaccato da poco, File > Profili > Salva con nome, poi rilancia)' Cyan
$ch=@()
foreach($f in @(Get-ChildItem -LiteralPath (Join-Path $DATI 'Profiles\Charts') -Recurse -Filter '*.chr' -ErrorAction SilentlyContinue)){ $tx=Leggi $f.FullName
  $sym=''; $pt=-1; $ps=0; $inE=$false; $inI=$false; $nm=''; $inp=@{}
  foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim()
    if($l -eq '<expert>'){ $inE=$true; continue }; if($l -eq '</expert>'){ $inE=$false; continue }
    if($inE){ if($l -eq '<inputs>'){ $inI=$true; continue }; if($l -eq '</inputs>'){ $inI=$false; continue }
      if($inI){ $i=$l.IndexOf('='); if($i -gt 0){ $inp[$l.Substring(0,$i)]=$l.Substring($i+1) } } elseif($l.StartsWith('name=') -and $nm -eq ''){ $nm=$l.Substring(5) } }
    else { if($l.StartsWith('symbol=') -and $sym -eq ''){ $sym=$l.Substring(7) }; if($l.StartsWith('period_type=') -and $pt -lt 0){ $pt=[int]$l.Substring(12) }; if($l.StartsWith('period_size=') -and $ps -eq 0){ $ps=[int]$l.Substring(12) } } }
  $tfl=''; if($pt -ge 0){ $tfl=@('M','H','D','W','MN')[[Math]::Min($pt,4)] + $ps }
  if($nm -ne ''){ $ch += [pscustomobject]@{Sim=$sym; Tf=$tfl; Ea=$nm; Inp=$inp} } }
foreach($c in $ch){ Dire ('  grafico ' + $c.Sim + ' ' + $c.Tf + '  ->  ' + $c.Ea) Gray }
$orb=@($ch | Where-Object { $_.Ea -like '*ORB_Semi*' })
if($orb.Count -eq 0){ Dire '  Nessun grafico con ABTG_ORB_Semi nei profili salvati.' Yellow }
foreach($a in $SETS){ $m=@($orb | Where-Object { $_.Sim -eq $a.sim }); if($m.Count -eq 0){ Dire ('  NON ATTACCATO  ORB_Semi su ' + $a.sim) Yellow; continue }
  if($m.Count -gt 1){ Dire ('  DOPPIO  ' + $a.sim + ': ' + $m.Count + ' grafici con ORB_Semi, ne deve restare UNO') Red }
  $c=$m[0]; $ok=$true
  if($c.Tf -ne 'M5'){ Dire ('  TIMEFRAME  ' + $a.sim + ' su ' + $c.Tf + ' (consigliato M5)') Yellow }
  $pS=Join-Path $DATI ('MQL5\Presets\' + $a.set); if(Test-Path -LiteralPath $pS){ $S=LeggiSet $pS
    foreach($k in $S.Keys){ if(-not $c.Inp.ContainsKey($k)){ Dire ('  INPUT MANCANTE  ' + $a.sim + ': ' + $k + ' (preset ' + $S[$k] + ')') Yellow; $ok=$false } elseif(-not (Uguale $c.Inp[$k] $S[$k])){ Dire ('  INPUT DIVERSO   ' + $a.sim + ': ' + $k + ' = ' + $c.Inp[$k] + '  (preset ' + $S[$k] + ')') Red; $ok=$false } } }
  if($ok){ Dire ('  OK  ' + $a.sim + ' ' + $c.Tf + ': input uguali al preset ' + $a.set + ' (magic ' + $c.Inp['InpMagic'] + ', InpPreset ' + $c.Inp['InpPreset'] + ', modo ' + $c.Inp['InpEntryMode'] + ')') Green; $script:nOk++ } }
Dire '' White
Dire '4) GIORNALE ESPERTI: righe di avvio (la prova piu sicura che il preset e quello giusto)' Cyan
$lg=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 3)
if($lg.Count -eq 0){ Dire '  Nessun log trovato.' Yellow } else { $righe=@(); foreach($g in $lg){ $righe += @((Leggi $g.FullName) -split "`r?`n") }
  foreach($a in $SETS){ $av=@($righe | Where-Object { $_ -match 'ORB-S: avviato su ' + $a.sim } | Select-Object -Last 1)
    if($av.Count -eq 0){ Dire ('  nessuna riga di avvio per ' + $a.sim) Yellow } else { $x=$av[0].Trim(); $okm=($x -match ('per ' + $a.min + ' minuti')) -and ($x -match 'avviso'); Dire ('  ' + $(if($okm){'OK   '}else{'ATTENZIONE '}) + $x) $(if($okm){'Green'}else{'Red'}) } }
  $rg=@($righe | Where-Object { $_ -match 'ORB-S: range' } | Select-Object -Last 4); foreach($x in $rg){ Dire ('  ' + $x.Trim()) Gray }
  $er=@($righe | Where-Object { $_ -match 'ORB-S' -and $_ -match 'rifiut|non calcolabile|fuori dai limiti|error|failed' } | Select-Object -Last 5); if($er.Count -gt 0){ Dire '  --- messaggi da guardare ---' Yellow; foreach($x in $er){ Dire ('  ' + $x.Trim()) Yellow } } }
Dire '' White
Dire ('RIEPILOGO: grafici ORB a posto ' + $nOk + ' su 3. Attesi nel giornale: XAUUSD range 5 minuti, NASUSD e U30USD 15 minuti, modo avviso.') Cyan
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('ORB_CONTROLLO_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (report del controllo)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
