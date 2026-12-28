# MARCATORE_CONTROLLA_FESTIVIGUARD_v3
# SOLA LETTURA, PER IL VPS (terminale FTMO della challenge). Controlla se ABTG_FestiviGuard e' OK: compilato v1.09, calendario in Common\Files, attaccato a un grafico, Input (magic coperti, InpSoloLog), avvio e calendario nel giornale. NON tocca ordini, EA, grafici o file del terminale.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' (imposta $env:FTMO_DATI con la cartella dati del terminale FTMO)') -ForegroundColor Red; return }
$R=New-Object System.Collections.Generic.List[string]; $ko=0; $att=0
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ try { $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() } } catch { return '' }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'') }
function ParseEA($tx){ $inE=$false; $inI=$false; $nm=''; $inp=@{}
  foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim()
    if($l -eq '<expert>'){ $inE=$true; continue }; if($l -eq '</expert>'){ $inE=$false; continue }
    if($inE){ if($l -eq '<inputs>'){ $inI=$true; continue }; if($l -eq '</inputs>'){ $inI=$false; continue }
      if($inI){ $i=$l.IndexOf('='); if($i -gt 0){ $inp[$l.Substring(0,$i)]=$l.Substring($i+1) } } elseif($l.StartsWith('name=') -and $nm -eq ''){ $nm=$l.Substring(5) } } }
  return [pscustomobject]@{Ea=$nm;Inp=$inp} }
function InLista($lista,$m){ foreach($p in ($lista -split '[,; ]+')){ if($p -match '^(\d+)-(\d+)$'){ if($m -ge [int64]$Matches[1] -and $m -le [int64]$Matches[2]){ return $true } } elseif($p -match '^\d+$'){ if($m -eq [int64]$p){ return $true } } }; return $false }
Dire ('CONTROLLO FESTIVIGUARD  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
# 1) compilato
Dire '' White; Dire '1) EA COMPILATO' Cyan
$ex5=Join-Path $DATI 'MQL5\Experts\FTMO_COMBO\ABTG_FestiviGuard.ex5'; $mq5=Join-Path $DATI 'MQL5\Experts\FTMO_COMBO\ABTG_FestiviGuard.mq5'
if(Test-Path -LiteralPath $ex5){ $e=Get-Item -LiteralPath $ex5; Dire ('  [OK] .ex5 presente, ' + $e.Length + ' byte, compilato il ' + $e.LastWriteTime.ToString('yyyy-MM-dd HH:mm')) Green } else { Dire '  [KO] .ex5 NON trovato in Experts\FTMO_COMBO: rilancia la riga INSTALLA_FESTIVI_GUARD' Red; $ko++ }
if(Test-Path -LiteralPath $mq5){ $tm=Leggi $mq5; if($tm -match '#property version\s+"([^"]+)"'){ $v=$Matches[1]; if($v -eq '1.09'){ Dire ('  [OK] sorgente v' + $v + ' (con i magic Tesla 995xxx e DowMax 996xxx e LoryDaq 997xxx)') Green } else { Dire ('  [KO] sorgente v' + $v + ' invece di 1.08: rilancia INSTALLA_FESTIVI_GUARD') Red; $ko++ } } } else { Dire '  [KO] sorgente .mq5 non trovato' Red; $ko++ }
# 2) calendario
Dire '' White; Dire '2) CALENDARIO IN COMMON\FILES' Cyan
$cal=Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files\abtg_festivi_calendario.csv'; $prossimo=''
if(Test-Path -LiteralPath $cal){ $H=(Get-FileHash -LiteralPath $cal -Algorithm SHA256).Hash.ToUpperInvariant()
  $righe=@((Leggi $cal) -split "`r?`n" | Where-Object { $_ -match '^\d{4}\.\d\d\.\d\d;' })
  Dire ('  [OK] file presente: ' + $righe.Count + ' giorni') Green
  if($H -eq '9B724E9928FEA484E7C2534A6572F8694068B16E8C068132FA0AA1C602F753B4'){ Dire '  [OK] identico a quello del repo (SHA256 uguale)' Green } else { Dire ('  [?] SHA256 diverso dal repo (' + $H.Substring(0,8) + '...): modificato a mano o versione nuova, controlla le date') Yellow }
  $oggi=(Get-Date).ToString('yyyy.MM.dd'); $fut=@($righe | Where-Object { $_.Split(';')[0] -ge $oggi } | Sort-Object)
  if($fut.Count -gt 0){ $prossimo=$fut[0]; Dire ('  Prossimo festivo in calendario: ' + $prossimo) Green } else { Dire '  [KO] nessun festivo futuro in calendario: AGGIORNARE il file' Red; $ko++ } }
else { Dire ('  [KO] calendario NON trovato: ' + $cal) Red; $ko++ }
# 3) grafico e Input
Dire '' White; Dire '3) ATTACCATO A UN GRAFICO + INPUT' Cyan
$fg=$null; $fonte=''
$idx=Join-Path $DATI 'MQL5\Files\ABTG_DUMP_INDEX.csv'
if(Test-Path -LiteralPath $idx){ $eta=[int]((Get-Date)-(Get-Item -LiteralPath $idx).LastWriteTime).TotalMinutes
  if($eta -le 20){ $dirT=@((Join-Path $DATI 'MQL5\Profiles\Templates'),(Join-Path $DATI 'Profiles\Templates'))
    foreach($riga in ((Leggi $idx) -split "`r?`n" | Select-Object -Skip 1)){ $f=$riga -split ';'; if($f.Count -lt 6){ continue }
      $tp=$null; foreach($d in $dirT){ $c=Join-Path $d $f[4]; if(Test-Path -LiteralPath $c){ $tp=$c; break } }; if(-not $tp){ continue }
      $e=ParseEA (Leggi $tp); if($e.Ea -like '*ABTG_FestiviGuard*' -and -not $fg){ $fg=[pscustomobject]@{Sim=$f[2];Tf=($f[3] -replace '^PERIOD_','');Inp=$e.Inp}; $fonte='fotografia ABTG_DumpCharts di ' + $eta + ' minuti fa (affidabile)' } } } }
if(-not $fg){ foreach($f in @(Get-ChildItem -LiteralPath (Join-Path $DATI 'Profiles\Charts') -Recurse -Filter '*.chr' -ErrorAction SilentlyContinue)){ $tx=Leggi $f.FullName; $e=ParseEA $tx
    if($e.Ea -like '*ABTG_FestiviGuard*'){ $sym=''; foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim(); if($l.StartsWith('symbol=') -and $sym -eq ''){ $sym=$l.Substring(7) } }
      $fg=[pscustomobject]@{Sim=$sym;Tf='';Inp=$e.Inp}; $fonte='profilo salvato .chr di ' + $f.LastWriteTime.ToString('yyyy-MM-dd HH:mm') + ' (puo essere vecchio finche MT5 non salva il profilo)'; break } } }
if($fg){ Dire ('  Fonte: ' + $fonte) Gray; Dire ('  [OK] trovato su un grafico: ' + $fg.Sim + ' ' + $fg.Tf) Green
  $lo=[string]$fg.Inp['InpMagicOro']; $lt=[string]$fg.Inp['InpMagicTutti']; $sl=[string]$fg.Inp['InpSoloLog']; $tm2=[string]$fg.Inp['InpTocca_Manuali']
  if($sl -eq 'true'){ Dire '  [!!] InpSoloLog = true: NON chiude niente (solo giornale). Metti false prima del 24/12/2026 alle 19:00 server.' Yellow; $att++ } else { Dire ('  [OK] InpSoloLog = ' + $sl + ' (chiude davvero)') Green }
  Dire ('  InpTocca_Manuali = ' + $tm2 + '   (true = chiude anche i trade manuali)') Gray
  $oro=@(972321,974311,979101,982062,984012,985012,992031,993012,993022,994012,995012,995022,995032,996012,997012); $tut=@(976302,983012,998012)
  $man=@(); foreach($m in $oro){ if(-not (InLista $lo $m)){ $man += $m } }; foreach($m in $tut){ if(-not (InLista $lt $m)){ $man += $m } }
  if($man.Count -eq 0){ Dire '  [OK] InpMagicOro e InpMagicTutti coprono tutti i magic della flotta (Zoe, Artu, Goldichi, Emily, YenZoe, DowCla, Stefy, NasLory, Lory/EmilyXau, ScalpTommy, Tesla, DowMax)' Green }
  else { Dire ('  [KO] NON coperti: ' + ($man -join ', ') + '  -> aggiungi a InpMagicOro (F7 sul grafico): ,993011-993013,993021-993023,994011-994013,995011-995013,995021-995023,995031-995033,996011-996013,997011-997013') Red; $ko++ }
  if(-not (InLista $lo 995012)){ Dire '  [KO] i magic Tesla 995xxx NON sono negli Input: il grafico ha ancora i vecchi Input (v1.05 o prima): aggiornali a mano o riattacca l EA' Red }
} else { Dire '  [?] FestiviGuard NON letto da fotografia ne da profili .chr: non significa che non sia attaccato. Guarda il giornale qui sotto; per la certezza lancia ABTG_DumpCharts e rilancia questa riga entro 20 minuti.' Yellow; $att++ }
# 4) giornale
Dire '' White; Dire '4) GIORNALE ESPERTI (ultimi 7 file)' Cyan
$lgs=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object Name | Select-Object -Last 7)
$avv=''; $cald=''; $rem=''; $fest=New-Object System.Collections.Generic.List[string]; $nonTr=''
foreach($lf in $lgs){ foreach($l in ((Leggi $lf.FullName) -split "`r?`n")){ $hh=''; if($l -match '(\d\d:\d\d:\d\d)'){ $hh=$Matches[1] }
    if($l -match 'FESTIVI: avviato (v[\d\.]+)\. SoloLog=(\w+)'){ $avv=$Matches[1] + ' SoloLog=' + $Matches[2] + '  (' + $lf.BaseName + ' ' + $hh + ')' }
    if($l -match 'FESTIVI: (\d+) giorni nel calendario'){ $cald=$Matches[1] + ' giorni  (' + $lf.BaseName + ' ' + $hh + ')' }
    if($l -match 'FESTIVI: calendario NON trovato'){ $nonTr=$lf.BaseName + ' ' + $hh }
    if($l -match '(?i)expert\s+ABTG_FestiviGuard\s+\(([^)]*)\)\s+(loaded successfully|removed)'){ $rem=$Matches[2] + ' su ' + $Matches[1] + '  (' + $lf.BaseName + ' ' + $hh + ')' }
    if($l -match 'FESTIVI: (AZIONE|chiusa|cancellato|chiusura FALLITA)|FESTIVI \(solo log\)'){ $fest.Add(($lf.BaseName + ' ' + $l.Trim())) } } }
if($rem){ Dire ('  Ultimo evento EA: ' + $rem) $(if($rem -match '^removed'){'Red'}else{'Green'}); if($rem -match '^removed'){ $ko++ } } else { Dire '  Nessun evento loaded/removed di FestiviGuard negli ultimi 7 giornali (normale se caricato prima).' Gray }
if($avv){ Dire ('  Ultimo avvio: ' + $avv) $(if($avv -match '^v1\.06'){'Green'}else{'Yellow'}); if($avv -notmatch '^v1\.06'){ Dire '  [!!] l istanza in esecuzione e una versione precedente: riattaccala dopo la compilazione' Yellow; $att++ }; if($avv -match 'SoloLog=true'){ Dire '  [!!] in esecuzione con SoloLog=true: non chiude niente' Yellow; $att++ } } else { Dire '  Nessuna riga FESTIVI: avviato negli ultimi 7 giornali (EA avviato prima, oppure mai avviato).' Yellow; $att++ }
if($cald){ Dire ('  Calendario letto all avvio: ' + $cald) Green } elseif($nonTr){ Dire ('  [KO] giornale: calendario NON trovato (' + $nonTr + ')') Red; $ko++ }
if($fest.Count -gt 0){ Dire '  Azioni/chiusure registrate:' Gray; foreach($x in ($fest | Select-Object -Last 8)){ Dire ('    ' + $x) Gray } } else { Dire '  Nessuna azione di festivo registrata (normale prima del prossimo festivo).' Gray }
# 5) terminale in esecuzione
Dire '' White; Dire '5) TERMINALE E ALGO TRADING' Cyan
$pr=@(Get-Process -Name terminal64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -and $_.Path -like '*FTMO_P4*' }); if($pr.Count -gt 0){ Dire '  [OK] terminale FTMO_P4 in esecuzione' Green } else { Dire '  [?] terminale FTMO_P4 non risulta in esecuzione (se il VPS ha un altro percorso ignora)' Yellow }
Dire '  Da guardare a mano: pulsante Algo Trading acceso e sorriso sul grafico di FestiviGuard (un volto triste = EA non attivo).' Gray
Dire '' White
if($ko -gt 0){ Dire ('RIEPILOGO: NON OK - ' + $ko + ' problemi seri (righe [KO]). ' + $att + ' avvisi.') Red }
elseif($att -gt 0){ Dire ('RIEPILOGO: PROBABILMENTE OK ma con ' + $att + ' avvisi (righe [!!] o [?]): leggili.') Yellow }
else { Dire ('RIEPILOGO: FESTIVIGUARD OK. Prossimo festivo in calendario: ' + $prossimo) Green }
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FESTIVIGUARD_CONTROLLO_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (controllo FestiviGuard)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
