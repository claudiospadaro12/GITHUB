# Giro completo della suite set_variants. Uso:  powershell -ExecutionPolicy Bypass -File .\avvia_giro.ps1
# Prima volta: copia i .set originali in .\input_sets e compila config_mt5.json.
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$py = (Get-Command py -ErrorAction SilentlyContinue); if ($py) { $PY = @('py','-3') } else { $PY = @('python') }
function Run($script, $extra) { & $PY[0] ($PY[1..9] + @($script) + $extra) ; if ($LASTEXITCODE -ne 0) { throw "$script e uscito con codice $LASTEXITCODE" } }

if (-not (Get-ChildItem .\input_sets\*.set -ErrorAction SilentlyContinue)) { throw 'Nessun .set in input_sets: copiali li e rilancia.' }
Write-Host '== 1/3 ANALISI' -ForegroundColor Cyan
Run '1_analyzer.py' @()
$c = Get-Content .\config_mutazione.json -Raw | ConvertFrom-Json
if (-not $c.confermato) {
  Write-Host "`nApri config_mutazione.json, controlla le liste di parametri e metti  ""confermato"": true  poi rilancia questo script." -ForegroundColor Yellow
  Start-Process notepad.exe (Resolve-Path .\config_mutazione.json); exit 0
}
Write-Host '== 2/3 MUTAZIONI' -ForegroundColor Cyan
Run '2_mutator.py' @()
Write-Host '== 3/3 BACKTEST (MT5 deve essere CHIUSO; puo durare ore)' -ForegroundColor Cyan
$ans = Read-Host 'Lancio i backtest? (s/n)'; if ($ans -ne 's') { exit 0 }
Run '3_backtester.py' @()
$f = (Resolve-Path .\output_validati\riepilogo_risultati.csv).Path
Write-Host ("FILE DA ALLEGARE: " + $f) -ForegroundColor Black -BackgroundColor Yellow
explorer.exe /select,"$f"
