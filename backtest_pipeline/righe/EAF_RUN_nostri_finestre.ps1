# MARCATORE_EAF_RUN_v1
# EA Factory, Modulo 3: esegue 12 passate nel tester MT5 del terminale PRINCIPALE BCM (solo tester, nessun ordine vero), con ripresa: se rilanci, salta le passate gia fatte. Non tocca VPS, conti, EA attaccati ai grafici.
$ErrorActionPreference='Continue'
if($env:COMPUTERNAME -ne 'DESKTOP-H4D7CAJ'){ Write-Host ('Questa riga e pensata per il PC di backtest DESKTOP-H4D7CAJ. Qui: ' + $env:COMPUTERNAME) -ForegroundColor Yellow }
$INST='C:\Program Files\BCM Markets MT5 Terminal'; $TERM=Join-Path $INST 'terminal64.exe'
if(-not (Test-Path -LiteralPath $TERM)){ Write-Host ('MI FERMO: non trovo ' + $TERM) -ForegroundColor Red; return }
$DATI=$null; $baseT=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $c0=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace '[\r\n\0]','').Trim(); if($c0.TrimEnd('\') -eq $INST){ $DATI=$o.FullName; break } } }
if(-not $DATI){ Write-Host 'MI FERMO: non trovo la cartella dati del terminale BCM principale.' -ForegroundColor Red; return }
function Vivi { @(Get-Process -Name terminal64,metaeditor64,metatester64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -and $_.Path.StartsWith($INST + '\',[StringComparison]::OrdinalIgnoreCase) }) }
if((Vivi).Count -gt 0){ Write-Host 'MI FERMO: il terminale principale BCM o MetaEditor sono aperti. Chiudili (C:\MT5_BCM_Opt puo restare aperto) e rilancia.' -ForegroundColor Red; return }
$JOBS=@(
  @('NF_ZOE_A','EAF\GoldenZoe_H4.ex5','XAUUSD','H4','2013.01.01','2015.12.31','1','80000','InpRiskPercent=0.5|InpFridayClose=true|InpFridayCloseHour=20|InpFridayReentry=1|InpMagic=972321'),
  @('NF_ARTU_A','GoldenArtu.ex5','XAUUSD','H1','2013.01.01','2015.12.31','1','80000','InpLotMode=1|InpRiskPercent=0.9|InpFridayCloseHour=20|InpFridayCloseMin=30|InpFridayNoEntryHour=19|InpFridayNoEntryMin=30|InpMagic=974311'),
  @('NF_BIGB_A','EAF\EAF_RSIPB_GBPUSD_H.ex5','GBPUSD','H4','2013.01.01','2015.12.31','1','80000','InpShRiskPct=0.5|InpShDailyDDPct=99|InpShTotalDDPct=99|InpShFridayCloseHr=19'),
  @('NF_ICHI_A','Gold_Ichimoku_TK_ATR_EA.ex5','XAUUSD','H1','2013.01.01','2015.12.31','1','80000','InpRiskPercent=0.15|InpUsaGuardian=false|InpFridayCloseHour=20|InpFridayCloseMin=30|InpFridayNoEntryHour=19|InpFridayNoEntryMin=30|InpMagic=979101'),
  @('NF_ZOE_B','EAF\GoldenZoe_H4.ex5','XAUUSD','H4','2020.01.01','2026.11.01','1','80000','InpRiskPercent=0.5|InpFridayClose=true|InpFridayCloseHour=20|InpFridayReentry=1|InpMagic=972321'),
  @('NF_ARTU_B','GoldenArtu.ex5','XAUUSD','H1','2020.01.01','2026.11.01','1','80000','InpLotMode=1|InpRiskPercent=0.9|InpFridayCloseHour=20|InpFridayCloseMin=30|InpFridayNoEntryHour=19|InpFridayNoEntryMin=30|InpMagic=974311'),
  @('NF_BIGB_B','EAF\EAF_RSIPB_GBPUSD_H.ex5','GBPUSD','H4','2020.01.01','2026.11.01','1','80000','InpShRiskPct=0.5|InpShDailyDDPct=99|InpShTotalDDPct=99|InpShFridayCloseHr=19'),
  @('NF_ICHI_B','Gold_Ichimoku_TK_ATR_EA.ex5','XAUUSD','H1','2020.01.01','2026.11.01','1','80000','InpRiskPercent=0.15|InpUsaGuardian=false|InpFridayCloseHour=20|InpFridayCloseMin=30|InpFridayNoEntryHour=19|InpFridayNoEntryMin=30|InpMagic=979101'),
  @('NF_ZOE_T','EAF\GoldenZoe_H4.ex5','XAUUSD','H4','2025.01.01','2026.11.01','4','80000','InpRiskPercent=0.5|InpFridayClose=true|InpFridayCloseHour=20|InpFridayReentry=1|InpMagic=972321'),
  @('NF_ARTU_T','GoldenArtu.ex5','XAUUSD','H1','2025.01.01','2026.11.01','4','80000','InpLotMode=1|InpRiskPercent=0.9|InpFridayCloseHour=20|InpFridayCloseMin=30|InpFridayNoEntryHour=19|InpFridayNoEntryMin=30|InpMagic=974311'),
  @('NF_BIGB_T','EAF\EAF_RSIPB_GBPUSD_H.ex5','GBPUSD','H4','2025.01.01','2026.11.01','4','80000','InpShRiskPct=0.5|InpShDailyDDPct=99|InpShTotalDDPct=99|InpShFridayCloseHr=19'),
  @('NF_ICHI_T','Gold_Ichimoku_TK_ATR_EA.ex5','XAUUSD','H1','2025.01.01','2026.11.01','4','80000','InpRiskPercent=0.15|InpUsaGuardian=false|InpFridayCloseHour=20|InpFridayCloseMin=30|InpFridayNoEntryHour=19|InpFridayNoEntryMin=30|InpMagic=979101')
)
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; $out=Join-Path $od 'EAF_RUN_nostri_finestre'; New-Item -ItemType Directory -Force -Path $out | Out-Null
$sg=@(); $tot=$JOBS.Count; $k=0
Write-Host ('EAF RUN nostri_finestre: ' + $tot + ' passate. Cartella risultati: ' + $out + ' (se la rilanci riprende da dove era arrivata)') -ForegroundColor Cyan
foreach($j in $JOBS){ $k++
  $nome=$j[0]; $rep=Join-Path $out ($nome + '.htm')
  if(Test-Path -LiteralPath $rep){ Write-Host ('[' + $k + '/' + $tot + '] ' + $nome + ': gia fatta, salto') -ForegroundColor Gray; continue }
  if((Vivi).Count -gt 0){ Write-Host ('[' + $k + '/' + $tot + '] ' + $nome + ': un terminale del principale e aperto, aspetto fino a 10 minuti') -ForegroundColor Yellow; $w=Get-Date; while((Vivi).Count -gt 0 -and ((Get-Date)-$w).TotalMinutes -lt 10){ Start-Sleep -Seconds 10 }; if((Vivi).Count -gt 0){ Write-Host 'MI FERMO: terminale ancora aperto.' -ForegroundColor Red; break } }
  $ini=@('[Experts]','AllowLiveTrading=false','AllowDllImport=false','','[Tester]',('Expert=' + $j[1]),('Symbol=' + $j[2]),('Period=' + $j[3]),('Model=' + $j[6]),'Optimization=0',('FromDate=' + $j[4]),('ToDate=' + $j[5]),'ForwardMode=0',('Deposit=' + $j[7]),'Currency=EUR','Leverage=100','ExecutionMode=0','Visual=0','ReplaceReport=1','ShutdownTerminal=1',('Report=EAFRUN_' + $nome),'','[TesterInputs]')
  foreach($kv in ($j[8] -split '\|')){ if($kv -ne ''){ $ini += $kv } }
  $iniF=Join-Path $out ($nome + '.ini'); Set-Content -LiteralPath $iniF -Value (($ini -join "`r`n") + "`r`n") -Encoding ASCII -NoNewline
  $t0=Get-Date; Write-Host ('[' + $k + '/' + $tot + '] ' + $nome + ': avvio ' + $t0.ToString('HH:mm:ss') + ' (' + $j[2] + ' ' + $j[3] + ' ' + $j[4] + ' -> ' + $j[5] + ')') -ForegroundColor Green
  $p=Start-Process -FilePath $TERM -ArgumentList ('/config:"' + $iniF + '"') -PassThru
  $scade=$t0.AddMinutes(120); while(-not $p.HasExited -and (Get-Date) -lt $scade){ Start-Sleep -Seconds 5 }
  if(-not $p.HasExited){ Write-Host '   TIMEOUT: chiudo con CloseMainWindow (mai Stop-Process)' -ForegroundColor Red; [void]$p.CloseMainWindow(); Start-Sleep -Seconds 30 }
  $r=@(Get-ChildItem -LiteralPath $DATI -Filter ('EAFRUN_' + $nome + '*.htm*') -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1)
  if($r.Count -gt 0){ Copy-Item -LiteralPath $r[0].FullName -Destination $rep -Force; Write-Host ('   fatto in ' + [int](((Get-Date)-$t0).TotalMinutes) + ' minuti') -ForegroundColor Green } else { Write-Host '   REPORT NON TROVATO (EA non partito, simbolo o dati assenti): vedi il giornale del tester' -ForegroundColor Red; $sg += $nome }
}
$zip=$out + '_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.zip'
if(@(Get-ChildItem -LiteralPath $out -File).Count -gt 0){ Compress-Archive -Path (Join-Path $out '*') -DestinationPath $zip -Force }
Write-Host ''
if($sg.Count -gt 0){ Write-Host ('PASSATE SENZA REPORT: ' + ($sg -join ', ')) -ForegroundColor Red } else { Write-Host 'TUTTE LE PASSATE HANNO IL REPORT.' -ForegroundColor Green }
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $zip -ForegroundColor Black -BackgroundColor Yellow
try { if(Test-Path -LiteralPath $zip){ Start-Process explorer.exe -ArgumentList ('/select,"' + $zip + '"') } } catch { }
