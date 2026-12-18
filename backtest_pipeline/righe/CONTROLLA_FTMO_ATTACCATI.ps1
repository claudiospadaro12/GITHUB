# MARCATORE_CONTROLLA_FTMO_ATTACCATI_v2
# SOLA LETTURA, PER IL VPS (terminale FTMO della challenge). Controlla che TUTTI gli EA della flotta siano attaccati a un grafico (simbolo, periodo, magic), segnala doppioni, EA sconosciuti, FestiviGuard con i magic giusti e l ultimo evento del giornale per ogni EA. NON tocca ordini, EA, grafici o file del terminale.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' (imposta $env:FTMO_DATI con la cartella dati del terminale FTMO)') -ForegroundColor Red; return }
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ try { $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() } } catch { return '' }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'') }
function ParseEA($tx){ $inE=$false; $inI=$false; $nm=''; $inp=@{}
  foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim()
    if($l -eq '<expert>'){ $inE=$true; continue }; if($l -eq '</expert>'){ $inE=$false; continue }
    if($inE){ if($l -eq '<inputs>'){ $inI=$true; continue }; if($l -eq '</inputs>'){ $inI=$false; continue }
      if($inI){ $i=$l.IndexOf('='); if($i -gt 0){ $inp[$l.Substring(0,$i)]=$l.Substring($i+1) } } elseif($l.StartsWith('name=') -and $nm -eq ''){ $nm=$l.Substring(5) } } }
  return [pscustomobject]@{Ea=$nm;Inp=$inp} }
function InLista($lista,$m){ foreach($p in ($lista -split '[,; ]+')){ if($p -match '^(\d+)-(\d+)$'){ if($m -ge [int64]$Matches[1] -and $m -le [int64]$Matches[2]){ return $true } } elseif($p -match '^\d+$'){ if($m -eq [int64]$p){ return $true } } }; return $false }
Dire ('CONTROLLO EA ATTACCATI  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$ch=@(); $fonte=''
# fonte 1: fotografia ABTG_DumpCharts se recente (< 20 min)
$idx=Join-Path $DATI 'MQL5\Files\ABTG_DUMP_INDEX.csv'
if(Test-Path -LiteralPath $idx){ $eta=[int]((Get-Date)-(Get-Item -LiteralPath $idx).LastWriteTime).TotalMinutes
  if($eta -le 20){ $fonte='fotografia ABTG_DumpCharts di ' + $eta + ' minuti fa (affidabile)'
    $dirT=@((Join-Path $DATI 'MQL5\Profiles\Templates'),(Join-Path $DATI 'Profiles\Templates'))
    foreach($riga in ((Leggi $idx) -split "`r?`n" | Select-Object -Skip 1)){ $f=$riga -split ';'; if($f.Count -lt 6){ continue }
      $tp=$null; foreach($d in $dirT){ $c=Join-Path $d $f[4]; if(Test-Path -LiteralPath $c){ $tp=$c; break } }; if(-not $tp){ continue }
      $e=ParseEA (Leggi $tp); if($e.Ea -ne ''){ $ch += [pscustomobject]@{Sim=$f[2];Tf=($f[3] -replace '^PERIOD_','');Ea=$e.Ea;Inp=$e.Inp} } } } }
# fonte 2: profili salvati (.chr): possono essere indietro finche non chiudi il terminale
if($fonte -eq ''){ $fonte='profili salvati (.chr): un grafico appena cambiato puo non comparire o comparire vecchio finche MT5 non salva il profilo. Per una fotografia esatta lancia prima ABTG_DumpCharts (riga INSTALLA_DUMPCHARTS) e rilancia questa riga entro 20 minuti'
  foreach($f in @(Get-ChildItem -LiteralPath @((Join-Path $DATI 'MQL5\Profiles\Charts'),(Join-Path $DATI 'Profiles\Charts')) -Recurse -Filter '*.chr' -ErrorAction SilentlyContinue)){ $tx=Leggi $f.FullName
    $sym=''; $pt=-1; $ps=0
    foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim(); if($l.StartsWith('symbol=') -and $sym -eq ''){ $sym=$l.Substring(7) }; if($l.StartsWith('period_type=') -and $pt -lt 0){ $pt=[int]$l.Substring(12) }; if($l.StartsWith('period_size=') -and $ps -eq 0){ $ps=[int]$l.Substring(12) } }
    $tfl=''; if($pt -ge 0){ $tfl=@('M','H','D','W','MN')[[Math]::Min($pt,4)] + $ps }
    $e=ParseEA $tx; if($e.Ea -ne ''){ $ch += [pscustomobject]@{Sim=$sym;Tf=$tfl;Ea=$e.Ea;Inp=$e.Inp} } } }
# giornale: ultimi 7 file, evento piu recente per EA (loaded/removed). Seconda fonte, indipendente dai profili.
$ev=@{}; $lgs=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object Name | Select-Object -Last 7)
foreach($lf in $lgs){ foreach($l in ((Leggi $lf.FullName) -split "`r?`n")){ if($l -match '(?i)expert\s+(\S+)\s+\(([^,]+),([^)]+)\)\s+(loaded successfully|removed)'){ $g1=$Matches[1]; $g2=$Matches[2]; $g3=$Matches[3]; $hh=''; if($l -match '(\d\d:\d\d:\d\d)'){ $hh=$Matches[1] }; $ev[($g1 + '|' + $g2 + '|' + $g3)]=@{az=$(if($l -match 'removed'){'removed'}else{'loaded'}); quando=($lf.BaseName + ' ' + $hh)} } } }
Dire ('Fonte: ' + $fonte) Gray
if($ch.Count -eq 0){ Dire 'ATTENZIONE: 0 grafici letti dai profili/fotografia = quella fonte NON e utilizzabile (MT5 non ha ancora salvato i .chr). Sotto uso il GIORNALE degli ultimi 7 giorni; per la certezza lancia ABTG_DumpCharts e rilancia questa riga.' Yellow }
Dire ('Grafici con un EA: ' + $ch.Count) Gray
foreach($c in $ch){ $mg=$c.Inp['EA_MagicNumber']; if(-not $mg){ $mg=$c.Inp['InpMagic'] }; if(-not $mg){ $mg=$c.Inp['InpMagicNumber'] }; Dire ('  ' + $c.Sim.PadRight(11) + $c.Tf.PadRight(5) + $c.Ea + '   magic ' + $mg) Gray }
Dire '' White
# attesi (flotta riga 4 + StefyGold + NasLory + guardiani). mg = lista di magic accettati (profilo PROP o MEDIO)
$ATT=@(
 @{lab='GoldenZoe';     ea='GoldenZoe_H4';       sim='XAUUSD';     tf='H4';  mg=@()},
 @{lab='GoldenArtu';    ea='GoldenArtu';         sim='XAUUSD';     tf='H1';  mg=@()},
 @{lab='ClauBigben';    ea='ClauBigben';         sim='GBPUSD';     tf='H4';  mg=@()},
 @{lab='GoldichiClau';  ea='GoldichiClau';       sim='XAUUSD';     tf='H1';  mg=@()},
 @{lab='GoldenEmily';   ea='Ultimate_Breakout';  sim='XAUUSD';     tf='H1';  mg=@('982061','982062','982063')},
 @{lab='YenZoe';        ea='Ultimate_Breakout';  sim='USDJPY';     tf='D1';  mg=@('983011','983012','983013')},
 @{lab='DowCla';        ea='Ultimate_Breakout';  sim='US30.cash';  tf='M15'; mg=@('984011','984012','984013')},
 @{lab='StefyGold';     ea='Ultimate_Breakout';  sim='XAUUSD';     tf='H1';  mg=@('992031','992032','992033')},
 @{lab='NasLory';       ea='Ultimate_Breakout';  sim='US100.cash'; tf='H1';  mg=@('985011','985012','985013')},
 @{lab='Guardian v1.18';ea='ABTG_Guardian_v118'; sim='';           tf='';    mg=@()},
 @{lab='FestiviGuard';  ea='ABTG_FestiviGuard';  sim='';           tf='';    mg=@()})
$usati=New-Object System.Collections.Generic.List[object]; $nOk=0; $mancanti=@(); $viaG=@()
foreach($a in $ATT){
  $cand=@($ch | Where-Object { $_.Ea -like ($a.ea + '*') -and ((-not $a.sim) -or $_.Sim -like ($a.sim + '*')) -and ((-not $a.mg.Count) -or ($a.mg -contains [string]$_.Inp['EA_MagicNumber'])) })
  if($cand.Count -eq 0){ $gj=@($ev.Keys | Where-Object { $k=$_.Split('|'); $k[0] -like ($a.ea + '*') -and ((-not $a.sim) -or $k[1] -like ($a.sim + '*')) -and $ev[$_].az -eq 'loaded' })
    if($gj.Count -gt 0){ $gl=($gj | ForEach-Object { $k=$_.Split('|'); $k[1] + ' ' + $k[2] + ' (ultimo caricamento ' + $ev[$_].quando + ')' }) -join '; '; Dire ('  [SOLO GIORNALE] ' + $a.lab + ': non letto dai profili ma il giornale lo da ATTIVO -> ' + $gl) Yellow; $viaG += $a.lab; continue }
    Dire ('  [MANCA]    ' + $a.lab + '  (atteso ' + $a.ea + $(if($a.sim){' su ' + $a.sim + ' ' + $a.tf}else{''}) + $(if($a.mg.Count){' magic ' + ($a.mg -join '/')}else{''}) + ')') Red; $mancanti += $a.lab; continue }
  foreach($c in $cand){ $usati.Add($c) }
  $c=$cand[0]; $tfok=(-not $a.tf) -or ($c.Tf -eq $a.tf)
  $mg=$c.Inp['EA_MagicNumber']; if(-not $mg){ $mg=$c.Inp['InpMagic'] }; if(-not $mg){ $mg=$c.Inp['InpMagicNumber'] }
  if($cand.Count -gt 1){ Dire ('  [DOPPIO]   ' + $a.lab + ': ' + $cand.Count + ' grafici con lo stesso EA/simbolo/magic: toglierne uno') Red }
  elseif(-not $tfok){ Dire ('  [PERIODO?] ' + $a.lab + ' attaccato su ' + $c.Sim + ' ' + $c.Tf + ' (atteso ' + $a.tf + ')') Yellow; $nOk++ }
  else { Dire ('  [OK]       ' + $a.lab + '  su ' + $c.Sim + ' ' + $c.Tf + $(if($mg){'  magic ' + $mg}else{''})) Green; $nOk++ } }
# EA non previsti
$extra=@($ch | Where-Object { $e=$_; -not ($usati | Where-Object { [object]::ReferenceEquals($_,$e) }) })
Dire '' White
if($extra.Count -gt 0){ Dire 'EA PRESENTI NON PREVISTI (verifica che siano voluti):' Yellow
  foreach($c in $extra){ $mg=$c.Inp['EA_MagicNumber']; if(-not $mg){ $mg=$c.Inp['InpMagic'] }; $nota=''
    if($mg -match '^99401[123]$'){ $nota='  = ScalpTommy (prova su FTMO, ok se voluto)' } elseif($c.Ea -match 'Ichimoku|RSIPB|EAF_'){ $nota='  <-- VECCHIO NOME: ora GoldichiClau/ClauBigben' }
    Dire ('  ' + $c.Sim.PadRight(11) + $c.Tf.PadRight(5) + $c.Ea + '  magic ' + $mg + $nota) Yellow } } else { Dire 'Nessun EA non previsto.' Gray }
# FestiviGuard: i magic della flotta sono coperti?
Dire '' White; Dire 'FESTIVIGUARD (liste magic negli Input del grafico)' Cyan
$fg=@($ch | Where-Object { $_.Ea -like 'ABTG_FestiviGuard*' } | Select-Object -First 1)
if($fg.Count -eq 0){ Dire '  FestiviGuard non attaccato: nessuna chiusura nei giorni festivi (prima: 24/12/2026 19:00 server).' Red } else {
  $lo=[string]$fg[0].Inp['InpMagicOro']; $lt=[string]$fg[0].Inp['InpMagicTutti']; $sl=[string]$fg[0].Inp['InpSoloLog']
  Dire ('  InpSoloLog = ' + $sl + $(if($sl -eq 'true'){'   <-- con true NON chiude niente (solo giornale): metti false prima del 24/12 alle 19:00 server'}else{''})) $(if($sl -eq 'true'){'Yellow'}else{'Gray'})
  $oro=@(972321,974311,982062,984012,992031,985012,994011,994012,994013,993011,993021); $tut=@(976302,983012)
  foreach($m in $oro){ if(-not (InLista $lo $m)){ Dire ('  magic ' + $m + ' NON coperto da InpMagicOro (se quel set non e in uso ignora)') Yellow } }
  foreach($m in $tut){ if(-not (InLista $lt $m)){ Dire ('  magic ' + $m + ' NON coperto da InpMagicTutti') Yellow } }
  if(InLista $lo 994012){ Dire '  994011-994013 (ScalpTommy) coperti: FestiviGuard v1.05 o Input aggiornati' Green } else { Dire '  994011-994013 (ScalpTommy) NON coperti: aggiungi ,994011-994013 a InpMagicOro prima di caricare ScalpTommy' Yellow } }
# giornale: elenco completo
Dire '' White; Dire 'GIORNALE ESPERTI (ultimi 7 file, ultimo evento per EA)' Cyan
if($ev.Count -eq 0){ Dire '  nessun evento loaded/removed negli ultimi 7 giornali (EA caricati prima, o giornali ruotati)' Yellow } else { foreach($k in ($ev.Keys | Sort-Object)){ $s=$k.Split('|'); Dire ('  ' + ($s[0] + ' ' + $s[1] + ' ' + $s[2]).PadRight(50) + $ev[$k].az + '  ' + $ev[$k].quando) $(if($ev[$k].az -eq 'removed'){'Yellow'}else{'Gray'}) } }
Dire '' White
if($ch.Count -eq 0 -and $viaG.Count -eq 0){ Dire 'RIEPILOGO: INCONCLUSIVO - nessuna fonte ha mostrato EA. Non significa che manchino: lancia ABTG_DumpCharts (trascinalo su un grafico) e rilancia questa riga entro 20 minuti.' Yellow }
elseif($mancanti.Count -eq 0 -and $viaG.Count -eq 0){ Dire ('RIEPILOGO: tutti i 11 elementi previsti sono attaccati (' + $nOk + ' ok).') Green }
elseif($mancanti.Count -eq 0){ Dire ('RIEPILOGO: ' + $nOk + ' letti dai grafici, ' + $viaG.Count + ' SOLO dal giornale (' + ($viaG -join ', ') + '): probabilmente attaccati; per la conferma esatta lancia ABTG_DumpCharts e rilancia.') Yellow }
else { Dire ('RIEPILOGO: MANCANO ' + $mancanti.Count + ': ' + ($mancanti -join ', ') + $(if($viaG.Count -gt 0){'   (solo giornale: ' + ($viaG -join ', ') + ')'}else{''})) Red }
Dire 'Controlla ancora a mano: pulsante Algo Trading acceso, sorriso sul grafico di ogni EA, nessun EA sul grafico dei guardiani con posizioni proprie.' Gray
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_ATTACCATI_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (EA attaccati)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
