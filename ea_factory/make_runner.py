#!/usr/bin/env python3
"""EA FACTORY, Modulo 3: genera un runner PowerShell che esegue una lista di passate nel tester MT5 (principale BCM), con ripresa
(salta le passate che hanno gia il report), timeout, zip finale e percorso su fondo giallo.
Uso: python3 ea_factory/make_runner.py ea_factory/jobs/NOME.csv   -> backtest_pipeline/righe/EAF_RUN_NOME.ps1 e report/RIGA_EAF_RUN_NOME.txt (dopo git: aggiungere pin e sha)"""
import sys, os, csv
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
src = sys.argv[1]; nome = os.path.splitext(os.path.basename(src))[0]
jobs = list(csv.DictReader(open(src, encoding='utf-8'), delimiter=';'))
rows = ',\n  '.join("@('%s','%s','%s','%s','%s','%s','%s','%s','%s')" % (j['name'], j['expert'], j['symbol'], j['period'], j['from'], j['to'], j['model'], j['deposit'], j['inputs']) for j in jobs)
ps = r"""# MARCATORE_EAF_RUN_v1
# EA Factory, Modulo 3: esegue @@N@@ passate nel tester MT5 del terminale PRINCIPALE BCM (solo tester, nessun ordine vero), con ripresa: se rilanci, salta le passate gia fatte. Non tocca VPS, conti, EA attaccati ai grafici.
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
  @@ROWS@@
)
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; $out=Join-Path $od 'EAF_RUN_@@NOME@@'; New-Item -ItemType Directory -Force -Path $out | Out-Null
$sg=@(); $tot=$JOBS.Count; $k=0
Write-Host ('EAF RUN @@NOME@@: ' + $tot + ' passate. Cartella risultati: ' + $out + ' (se la rilanci riprende da dove era arrivata)') -ForegroundColor Cyan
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
""".replace('@@ROWS@@', rows).replace('@@NOME@@', nome).replace('@@N@@', str(len(jobs)))
open(os.path.join(R, 'backtest_pipeline/righe/EAF_RUN_%s.ps1' % nome), 'w', newline='\n').write(ps)
print('runner scritto:', len(jobs), 'passate')
