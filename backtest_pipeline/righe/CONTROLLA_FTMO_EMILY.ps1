# MARCATORE_CONTROLLA_FTMO_EMILY_v2
# SOLA LETTURA. Controlla sul terminale FTMO: opzioni (URL WebRequest, barre, algo trading) dal common.ini, quali EA hanno scritto oggi nel giornale Esperti e da quale grafico (compreso il motore UBS di GoldenEmily), righe su licenza/errori, profili salvati. Non tocca ordini, grafici ne file del terminale.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' . Imposta $env:FTMO_DATI con la cartella dati del terminale FTMO.') -ForegroundColor Red; return }
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
Dire ('CONTROLLO FTMO + GOLDEN EMILY  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
Dire '' White
Dire '1) OPZIONI DEL TERMINALE (config\common.ini: il terminale puo scriverlo solo alla chiusura o dopo qualche minuto)' Cyan
$ini=Join-Path $DATI 'config\common.ini'
if(Test-Path -LiteralPath $ini){
  $righeIni=@((Leggi $ini) -split "`r?`n"); $sez=''
  foreach($l in $righeIni){ $t=$l.Trim(); if($t.StartsWith('[')){ $sez=$t; continue }
    if($sez -eq '[Experts]' -or $sez -eq '[Charts]'){ if($t.Length -gt 0){ Dire ('  ' + $sez + ' ' + $t) Gray } } }
  $wr=@($righeIni | Where-Object { $_.Trim().StartsWith('WebRequestUrl=') })
  if($wr.Count -gt 0 -and $wr[0].Trim().Length -gt 40){ Dire '  URL WebRequest: elenco presente ma CIFRATO nel file (gli indirizzi non si leggono da qui: controllali nel pannello Opzioni > Expert Advisor)' Gray } else { Dire '  URL WebRequest: elenco VUOTO nel file (se li hai inseriti, il terminale non li ha ancora scritti)' Yellow }
} else { Dire '  common.ini non trovato' Yellow }
Dire '' White
Dire '2) GIORNALE ESPERTI DI OGGI: quali EA hanno scritto e da quale grafico' Cyan
$logd=Join-Path $DATI 'MQL5\Logs'
$lg=Join-Path $logd ((Get-Date).ToString('yyyyMMdd') + '.log')
if(-not (Test-Path -LiteralPath $lg)){ $x=@(Get-ChildItem -LiteralPath $logd -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1); if($x.Count -gt 0){ $lg=$x[0].FullName } else { $lg='' } }
$src=@{}; $licRighe=@()
if($lg -ne ''){
  $righe=@((Leggi $lg) -split "`r?`n"); Dire ('  file ' + (Split-Path $lg -Leaf) + '  (' + $righe.Count + ' righe)') Gray
  foreach($l in $righe){ $f=$l -split "`t"
    if($f.Count -ge 5){ $s=$f[3].Trim(); if(-not $src.ContainsKey($s)){ $src[$s]=@{n=0;p=$f[2];u=$f[2]} }; $src[$s].n++; $src[$s].u=$f[2]
      if($f[4] -match '(?i)licen|invalid|not found|non trovat|error|errore|failed|webrequest|url|982062|983012|984012|unsupported|stops|Ultimate'){ $licRighe += ($f[2] + ' ' + $s + ' ' + $f[4]) } } }
  foreach($k in ($src.Keys | Sort-Object)){ Dire ('  ' + $k.PadRight(46) + ' righe ' + $src[$k].n + '  da ' + $src[$k].p + ' a ' + $src[$k].u) Gray }
  $ub=@($src.Keys | Where-Object { $_ -match 'Ultimate_Breakout' })
  Dire '' White
  if($ub.Count -eq 0){ Dire '  GOLDEN EMILY / motore UBS: NESSUN messaggio oggi dal motore Ultimate_Breakout: non risulta attaccato oppure non ha ancora scritto.' Yellow }
  else { foreach($k in $ub){ Dire ('  MOTORE UBS visto su: ' + $k) Green }; if(@($ub | Where-Object { $_ -match 'XAUUSD,H1' }).Count -eq 0){ Dire '  ATTENZIONE: nessun motore UBS su XAUUSD,H1 (Emily deve stare li)' Yellow } }
  foreach($n in @('ABTG_Guardian_v118','ABTG_FestiviGuard','GoldenZoe','GoldenArtu','ClauBigben','GoldichiClau')){ if(@($src.Keys | Where-Object { $_ -like ($n + '*') }).Count -gt 0){ Dire ('  visto oggi  ' + $n) Green } else { Dire ('  non ha scritto oggi  ' + $n + '  (normale per chi scrive solo agli ingressi)') Gray } }
  Dire '' White
  Dire '  righe su licenza / errori / motore UBS (ultime 30):' Cyan
  foreach($x in ($licRighe | Select-Object -Last 30)){ $y=$x; if($y.Length -gt 260){ $y=$y.Substring(0,260) }; Dire ('  ' + $y) Gray }
} else { Dire '  nessun file di log' Yellow }
Dire '' White
Dire '3) PROFILI GRAFICI SALVATI (servono per far ripartire gli EA dopo un riavvio del terminale)' Cyan
$chr=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'Profiles') -Recurse -Filter '*.chr' -ErrorAction SilentlyContinue)
if($chr.Count -eq 0){ Dire '  nessun file .chr: i grafici NON sono salvati' Yellow } else { Dire ('  ' + $chr.Count + ' grafici salvati, ultimo ' + (($chr | Sort-Object LastWriteTime -Descending | Select-Object -First 1).LastWriteTime.ToString('yyyy-MM-dd HH:mm'))) Green }
Dire '' White
Dire 'Controlla ancora a mano: Algo Trading acceso, sorriso sul grafico di Emily, nessun messaggio rosso nella scheda Esperti.' Cyan
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_EMILY_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
