# MARCATORE_CICLO_LUNGO_v1
# Esporta il ciclo VERO (PL_CICLO_HTF_V08_8, scatola nera, input di default) su oro BCM M1/M5/M15 dal 2018 al 2026.11, SOLO ore 04:00-11:00 server (buffer 0), con un EA di SOLA LETTURA nel Strategy Tester del terminale PRINCIPALE BCM. Non apre ordini. Zip leggero sul Desktop (senza journal).
$ErrorActionPreference='Continue'; $INV=[Globalization.CultureInfo]::InvariantCulture
function Fermo($m){ Write-Host ''; Write-Host ('FERMO: ' + $m) -ForegroundColor Red; Write-Host 'NIENTE E STATO AVVIATO.' -ForegroundColor Red; return }
if($env:COMPUTERNAME -ne 'DESKTOP-H4D7CAJ'){ Fermo ('questa riga e per il PC di backtest DESKTOP-H4D7CAJ. Qui: ' + $env:COMPUTERNAME); return }
$INST='C:\Program Files\BCM Markets MT5 Terminal'; $EXE=Join-Path $INST 'terminal64.exe'
if(-not (Test-Path -LiteralPath $EXE)){ Fermo ('manca ' + $EXE); return }
$vivi=@(Get-Process -Name terminal64 -ErrorAction SilentlyContinue | Where-Object { (-not $_.Path) -or $_.Path.StartsWith($INST + '\',[StringComparison]::OrdinalIgnoreCase) })
if($vivi.Count -gt 0){ Fermo 'MT5 BCM principale e APERTO: chiudilo (File > Esci) e rilancia.'; return }
$DATI=$null; $baseT=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $c0=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace '[\r\n\0]','').Trim(); if($c0 -ieq $INST){ $DATI=$o.FullName } } }
if(-not $DATI){ Fermo 'non trovo la cartella dati del terminale BCM principale.'; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$MEE=Join-Path $INST 'metaeditor64.exe'; if(-not (Test-Path -LiteralPath $MEE)){ Fermo ('manca ' + $MEE); return }
$PIN='1f3c420804d80c2759426ae0b24441032701bfe2'; $stamp=(Get-Date).ToString('yyyyMMdd_HHmmss',$INV)
$IND='PL_CICLO_HTF_V08_8.ex5'; $IHASH='937C9326A8B49182A5D6F676316E05860DC394DA2CB1BB3A253C11DE0746368E'
$desk=[Environment]::GetFolderPath('Desktop'); $od=Join-Path $desk 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
# 1) indicatore: lo cerco nei terminali del PC e lo copio (senza modificarlo) nel principale se manca
$indDst=Join-Path $DATI ('MQL5\Indicators\' + $IND); New-Item -ItemType Directory -Force -Path (Split-Path $indDst) | Out-Null
if(-not (Test-Path -LiteralPath $indDst)){
  $radici=@($baseT); foreach($d in @(Get-ChildItem -Path 'C:\' -Directory -Filter 'MT5*' -ErrorAction SilentlyContinue)){ $radici += $d.FullName }
  $trovati=@(); foreach($r in $radici){ $trovati += @(Get-ChildItem -LiteralPath $r -Recurse -Filter $IND -File -ErrorAction SilentlyContinue) }
  if($trovati.Count -eq 0){ Fermo ('non trovo ' + $IND + ' nei terminali del PC. Copialo a mano in ' + (Split-Path $indDst)); return }
  $pick=($trovati | Sort-Object LastWriteTime -Descending | Select-Object -First 1)
  Copy-Item -LiteralPath $pick.FullName -Destination $indDst -Force; Write-Host ('Indicatore copiato da: ' + $pick.FullName) -ForegroundColor Green
} else { Write-Host ('Indicatore gia presente: ' + $indDst) -ForegroundColor Green }
$hh=(Get-FileHash -LiteralPath $indDst -Algorithm SHA256).Hash.ToUpperInvariant()
if($hh -ne $IHASH){ Write-Host ('ATTENZIONE: SHA256 dell indicatore diverso da quello che mi hai mandato (' + $hh + '). Procedo, lo segno nel referto.') -ForegroundColor Yellow }
# 2) EA: scarico, verifico, copio, compilo
$FILES=@( @{ src='mql5/Experts/ABTG_CicloExport.mq5'; dst=(Join-Path $DATI 'MQL5\Experts\ABTG\ABTG_CicloExport.mq5'); h='2D6407E94AB2BA58B9B10455CC99DD2DC89482C9F4EFE31843F851E788CADE0D' } )
$W0=Join-Path $env:TEMP 'ciclo_export'; New-Item -ItemType Directory -Force -Path $W0 | Out-Null
foreach($x in $FILES){ $tmp=Join-Path $W0 ([IO.Path]::GetFileName($x.dst)); Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue; irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/' + $x.src + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp; $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $x.h){ Fermo ('SHA256 diverso per ' + $x.src + ': ' + $H); return }; New-Item -ItemType Directory -Force -Path (Split-Path $x.dst) | Out-Null; if(Test-Path -LiteralPath $x.dst){ Copy-Item -LiteralPath $x.dst -Destination ($x.dst + '.bak_' + $stamp) -Force }; Copy-Item -LiteralPath $tmp -Destination $x.dst -Force; Write-Host ('Copiato: ' + $x.dst) -ForegroundColor Green }
$mq5=$FILES[0].dst; $ex5=[IO.Path]::ChangeExtension($mq5,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue
$clog=Join-Path $od ('CICLOLUNGO_compilazione_' + $stamp + '.log')
[void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $mq5 + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $clog + '"') -PassThru -Wait)
$esito='NESSUN LOG'; if(Test-Path -LiteralPath $clog){ $b=[IO.File]::ReadAllBytes($clog); $tx=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }); $m=[regex]::Match($tx,'Result:\s*(\d+) errors?,\s*(\d+) warnings?'); if($m.Success){ $esito=('errori ' + $m.Groups[1].Value + ', avvisi ' + $m.Groups[2].Value) }; ($tx -split "`r?`n" | Where-Object { $_ -match 'error' } | Select-Object -First 25) | ForEach-Object { Write-Host $_ -ForegroundColor Red } }
if(-not ((Test-Path -LiteralPath $ex5) -and $esito -match 'errori 0')){ Write-Host ('COMPILAZIONE NON RIUSCITA (' + $esito + '): NIENTE TEST. Allega il log qui sotto.') -ForegroundColor Red; Write-Host $clog -ForegroundColor Black -BackgroundColor Yellow; try { if(Test-Path -LiteralPath $clog){ Start-Process explorer.exe -ArgumentList ('/select,"' + $clog + '"') } } catch { }; return }
Write-Host ('COMPILATO: ' + $esito) -ForegroundColor Green
# 3) nessun EA attaccato nel profilo attivo
$profilo='Default'; $ini0=Join-Path $DATI 'config\common.ini'
if(Test-Path -LiteralPath $ini0){ $tx0=Get-Content -LiteralPath $ini0 -Raw -Encoding Unicode; if(-not $tx0 -or $tx0.Length -lt 5){ $tx0=Get-Content -LiteralPath $ini0 -Raw }; $m=[regex]::Match($tx0,'(?im)^\s*ProfileLast\s*=\s*(.+?)\s*$'); if($m.Success){ $profilo=$m.Groups[1].Value.Trim() } }
$dirChr=Join-Path $DATI ('MQL5\Profiles\Charts\' + $profilo); $sedie=@()
if(Test-Path -LiteralPath $dirChr){ foreach($c in @(Get-ChildItem -LiteralPath $dirChr -Filter *.chr -File -ErrorAction SilentlyContinue)){ $t=''; try { $b=[IO.File]::ReadAllBytes($c.FullName); $t=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }) } catch { Fermo ('non riesco a leggere ' + $c.FullName); return }; if($t -match '(?im)^\s*<expert>'){ $sedie += $c.Name } } }
if($sedie.Count -gt 0){ Fermo ('nel profilo "' + $profilo + '" ci sono EA attaccati ai grafici (' + ($sedie -join ', ') + '): lanciare il terminale li farebbe ripartire sul demo. Stacca le sedie o cambia profilo.'); return }
Write-Host ('Profilo "' + $profilo + '": nessun EA attaccato. Avvio il tester...') -ForegroundColor Green
$W=Join-Path $env:USERPROFILE 'abtg_sonde'; New-Item -ItemType Directory -Force -Path $W | Out-Null
$raccolta=Join-Path $od ('CICLOLUNGO_' + $stamp); New-Item -ItemType Directory -Force -Path $raccolta | Out-Null; Copy-Item -LiteralPath $clog -Destination $raccolta -Force -ErrorAction SilentlyContinue
('Indicatore: ' + $indDst + "`r`nSHA256: " + $hh + "`r`nSHA256 atteso: " + $IHASH + "`r`nData: " + $stamp) | Set-Content -LiteralPath (Join-Path $raccolta 'INDICATORE.txt') -Encoding UTF8
$comm=Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files'; New-Item -ItemType Directory -Force -Path $comm | Out-Null
$script:ok=$true
function CodaTesto($f,$n){ try { $fs=[IO.File]::Open($f,'Open','Read','ReadWrite'); $len=$fs.Length; $k=[Math]::Min($len,[long]$n); [void]$fs.Seek(-$k,'End'); $buf=New-Object byte[] $k; [void]$fs.Read($buf,0,$k); $fs.Close(); return [Text.Encoding]::UTF8.GetString($buf) } catch { return ('(non leggibile: ' + $_.Exception.Message + ')') } }
function Corsa($per,$tag,$minuti,$da,$a,$m0,$m1){
  Remove-Item -LiteralPath (Join-Path $comm ('CICLO_XAUUSD_*_' + $tag + '*.csv')) -Force -ErrorAction SilentlyContinue
  $rep='CICLOLUNGO_' + $tag + '_' + $stamp; $iniRun=Join-Path $W ('ciclolungo_' + $tag + '_' + $stamp + '.ini')
  $L=@('[Tester]','Expert=ABTG\ABTG_CicloExport','Symbol=XAUUSD',('Period=' + $per),'Optimization=0','Model=1',('FromDate=' + $da),('ToDate=' + $a),'ForwardMode=0','Deposit=100000','Currency=EUR','Leverage=100','ExecutionMode=0','Visual=0',('Report=' + $rep),'ReplaceReport=1','ShutdownTerminal=1','[TesterInputs]',('InpTag=' + $tag),'InpBuffers=1','InpFinali=0',('InpMinDa=' + $m0),('InpMinA=' + $m1))
  Set-Content -LiteralPath $iniRun -Value ($L -join "`r`n") -Encoding Unicode
  Write-Host ('Avvio la corsa ' + $tag + ' (' + $per + ', ' + $da + ' - ' + $a + ', ore server ' + [int]($m0/60) + ':00-' + [int]($m1/60) + ':00)...') -ForegroundColor Cyan
  $t0=Get-Date; $p=Start-Process -FilePath $EXE -ArgumentList ('/config:"' + $iniRun + '"') -PassThru; $scad=(Get-Date).AddMinutes($minuti); $ult=Get-Date
  while(-not $p.HasExited -and (Get-Date) -lt $scad){ Start-Sleep -Seconds 10; if(((Get-Date) - $ult).TotalSeconds -ge 60){ Write-Host ('  ... ' + $tag + ' in corso da ' + [int]((Get-Date) - $t0).TotalMinutes + ' min'); $ult=Get-Date } }
  if(-not $p.HasExited){ Write-Host ('ATTENZIONE: la corsa ' + $tag + ' non e finita entro ' + $minuti + ' minuti. NON chiudo il terminale: guardalo a mano.') -ForegroundColor Yellow; $script:ok=$false }
  foreach($f in @(Get-ChildItem -LiteralPath $comm -Filter ('CICLO_XAUUSD_*_' + $tag + '*.csv') -File -ErrorAction SilentlyContinue)){ Copy-Item -LiteralPath $f.FullName -Destination $raccolta -Force }
  foreach($dir in @($DATI,$INST)){ foreach($f in @(Get-ChildItem -LiteralPath $dir -Filter ($rep + '*') -File -ErrorAction SilentlyContinue)){ Copy-Item -LiteralPath $f.FullName -Destination $raccolta -Force } }
  $logs=Join-Path $DATI 'Tester'; foreach($lg in @(Get-ChildItem -LiteralPath $logs -Recurse -Filter '*.log' -File -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -ge $t0 -and $_.Directory.Name -eq 'logs' })){ (CodaTesto $lg.FullName 200000) | Set-Content -LiteralPath (Join-Path $raccolta ('coda_journal_' + $tag + '_' + $lg.Directory.Parent.Name + '_' + $lg.Name + '.txt')) -Encoding UTF8 }
  Copy-Item -LiteralPath $iniRun -Destination $raccolta -Force
}
Corsa 'M15' 'M15' 240 '2018.01.01' '2026.11.13' 240 660
Corsa 'M5' 'M5' 240 '2018.01.01' '2026.11.13' 240 660
Corsa 'M1' 'M1' 360 '2018.01.01' '2026.11.13' 300 660
$trov=@(Get-ChildItem -LiteralPath $raccolta -Filter 'CICLO_*.csv' -File).Count; if($trov -lt 3){ Write-Host ('Trovati solo ' + $trov + ' CSV del ciclo: il tester potrebbe non aver caricato l indicatore. Mandami lo zip lo stesso: dentro c e il journal.') -ForegroundColor Red }
$zip=Join-Path $od ('CICLOLUNGO_' + $stamp + '.zip'); Compress-Archive -Path (Join-Path $raccolta '*') -DestinationPath $zip -Force
Write-Host ''
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
Write-Host '###   >>>   QUESTO E LO ZIP DA MANDARE A CLAUDE   <<<   ###' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $zip -ForegroundColor Black -BackgroundColor Yellow
Write-Host '#########################################################' -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $zip + '"') } catch { }
