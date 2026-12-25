# MARCATORE_PREPARA_FTMO_DOWCLA_L3_v1
# PER IL VPS (terminale FTMO della challenge). Copia in MQL5\Presets il set FTMO di DowCla MEDIO con StartLots 3 (unica riga diversa dal set della riga 4) e controlla (sola lettura) motore UBS e FestiviGuard. NON attacca EA, NON tocca ordini, NON chiude il terminale.
$ErrorActionPreference='Continue'
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }

# ---------- terminale FTMO ----------
$DATI=$env:FTMO_DATI
if(-not $DATI){ $def=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756'; if(Test-Path -LiteralPath (Join-Path $def 'MQL5')){ $DATI=$def } }
if(-not $DATI){ $baseT=Join-Path $env:APPDATA 'MetaQuotes\Terminal'; $c=New-Object System.Collections.Generic.List[object]
  foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $ip=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim(); if($ip -match 'FTMO'){ $c.Add([pscustomobject]@{Inst=$ip;Dati=$o.FullName}) } } }
  if($c.Count -eq 1){ $DATI=$c[0].Dati } elseif($c.Count -gt 1){ for($i=0;$i -lt $c.Count;$i++){ Write-Host (' [' + $i + '] ' + $c[$i].Inst) }; $s=Read-Host 'Numero del terminale della CHALLENGE'; if($s -match '^\d+$' -and [int]$s -lt $c.Count){ $DATI=$c[[int]$s].Dati } } }
if(-not $DATI -or -not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host 'MI FERMO: non trovo il terminale FTMO su questo computer. Imposta $env:FTMO_DATI con la sua cartella dati (dammi il percorso e ti preparo la riga).' -ForegroundColor Red; return }
Dire ('PRESET DowCla L3 su FTMO  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$of=Join-Path $DATI 'origin.txt'; if(Test-Path -LiteralPath $of){ Dire ('terminale: ' + (((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim())) Gray }

$PIN='b4eed2919bd3441e1760e5deb595f10ed0460bff'
$NOME='8_DowCla_MEDIO_FTMO_L3.set'; $SHAS='A08178AA022A36BF17B9F4D8909AC92D19AE51C1A40F3293697445EF7B1C96A8'
$W=Join-Path $env:TEMP 'ftmo_dowcla_l3'; New-Item -ItemType Directory -Force -Path $W | Out-Null
$tmp=Join-Path $W $NOME; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
try { irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/forward_demo/FTMO_DOWCLA_L3/' + $NOME + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp } catch { Dire ('MI FERMO: errore scaricando ' + $NOME + ': ' + $_.Exception.Message) Red; return }
$H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $SHAS){ Dire ('MI FERMO: SHA256 diverso: ' + $H) Red; return }
$pd=Join-Path $DATI 'MQL5\Presets'; New-Item -ItemType Directory -Force -Path $pd | Out-Null
$dst=Join-Path $pd $NOME
if((Test-Path -LiteralPath $dst) -and ((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHAS)){ Dire ('  gia presente e identico  ' + $NOME) Gray } else {
  if(Test-Path -LiteralPath $dst){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss')) -Force; Dire ('  (copia .bak del file preesistente diverso) ' + $NOME) Yellow }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; Dire ('  COPIATO  ' + $NOME) Green }
Dire '' White
Dire 'CONTROLLI (sola lettura)' Cyan
$pv=Join-Path $pd '8_DowCla_MEDIO_FTMO.set'
if(Test-Path -LiteralPath $pv){ Dire ('  preset della riga 4 (StartLots 4) ancora presente: 8_DowCla_MEDIO_FTMO.set  SHA ' + (Get-FileHash -LiteralPath $pv -Algorithm SHA256).Hash.ToUpperInvariant().Substring(0,8)) Gray } else { Dire '  preset della riga 4 non presente in Presets (non e un problema)' Gray }
$ex=Join-Path $DATI 'MQL5\Experts'
$ubs=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter 'Ultimate_Breakout*.ex5' -ErrorAction SilentlyContinue)
if($ubs.Count -eq 0){ Dire '  MANCA il motore UBS (Ultimate_Breakout_EA*.ex5) in MQL5\Experts.' Red } else { foreach($u in $ubs){ Dire ('  OK motore UBS  ' + $u.FullName.Substring($DATI.Length) + '  (' + $u.LastWriteTime.ToString('yyyy-MM-dd') + ')') Green } }
$fg=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter 'ABTG_FestiviGuard.ex5' -ErrorAction SilentlyContinue | Select-Object -First 1)
if($fg.Count -gt 0){ Dire ('  OK FestiviGuard compilato il ' + $fg[0].LastWriteTime.ToString('yyyy-MM-dd HH:mm') + ' (magic 984012 gia coperto dai default)') Green } else { Dire '  MANCA ABTG_FestiviGuard.ex5' Red }
Dire '' White
Dire 'FATTO. Adesso A MANO, SOLO A CONTO PIATTO:' Yellow
Dire '  1) Controlla in Operazioni che NON ci siano posizioni ne ordini pendenti DowCla (magic 984012, commento DowCla MEDIO). Se ci sono, aspetta o non cambiare.' Yellow
Dire '  2) Sul grafico US30.cash M15 di DowCla: F7 > Input > Carica > 8_DowCla_MEDIO_FTMO_L3.set (cambia SOLO StartLots da 4 a 3), OK. NON cambiare magic (984012) ne commento. Trading algoritmico acceso.' Yellow
Dire '  3) Primo ordine pendente: il volume atteso e circa 0,72-0,75 x quello di prima (a StartLots 4 era ~2,4 lotti; ora ~1,8). Se e molto diverso, STACCA l EA e mandami lo screenshot.' Yellow
Dire '  4) Atteso dai test (R101, BCM): stesse operazioni, netto e DD circa 0,75x, peggior giorno chiuso da -2,83% a -2,09%. Non provato sul feed FTMO; un solo regime (Dow in rialzo).' Yellow
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_DOWCLA_L3_PRESET_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (preset DowCla L3)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
