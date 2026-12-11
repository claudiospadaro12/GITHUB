# MARCATORE_PREPARA_FTMO_AGGIUNTA_v1
# PER IL VPS (terminale FTMO della challenge). Copia in MQL5\Presets i 4 set di StefyGold e NasLory (SHA256 verificati sul commit inchiodato). NON attacca EA, NON tocca ordini, NON chiude il terminale.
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
Dire ('AGGIUNTA FTMO (StefyGold + NasLory)  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$of=Join-Path $DATI 'origin.txt'; if(Test-Path -LiteralPath $of){ Dire ('terminale: ' + (((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim())) Gray }

$PIN='97940be84e692aeefe833903fec6ec1be190681a'
$SET=@(
 @('9_StefyGold_PROP_FTMO.set','3BC80422D651805516401F56763DFF1A9DF1CDFF2A7F4FA9A2FA498F7C73BB30'),
 @('10_StefyGold_MEDIO_FTMO.set','538A7D72F98DEA4B8C795772AE973BE53BF1896F57A128D093598A471DF9B4AB'),
 @('11_NasLory_PROP_FTMO.set','C573E1E20F0359B49416F3515027F97CF184124CA0A9FB80A2EB07562835E025'),
 @('12_NasLory_MEDIO_FTMO.set','ED47C188272BA0C70FC5AB80C86B1B63B99FFD8AC42ACD203C4E247B21885CE2'))
$W=Join-Path $env:TEMP 'ftmo_aggiunta'; New-Item -ItemType Directory -Force -Path $W | Out-Null; $okDl=$true
foreach($f in $SET){ $tmp=Join-Path $W $f[0]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  try { irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/forward_demo/FTMO_AGGIUNTA_STEFY_NASLORY/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp } catch { Dire ('  ERRORE scaricando ' + $f[0] + ': ' + $_.Exception.Message) Red; $okDl=$false; continue }
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $f[1]){ Dire ('  SHA256 DIVERSO ' + $f[0] + ': ' + $H) Red; $okDl=$false } }
if(-not $okDl){ Dire 'MI FERMO: download o SHA256 non validi, non ho copiato nulla.' Red; return }
$pd=Join-Path $DATI 'MQL5\Presets'; New-Item -ItemType Directory -Force -Path $pd | Out-Null
foreach($f in $SET){ $dst=Join-Path $pd $f[0]; $tmp=Join-Path $W $f[0]
  if((Test-Path -LiteralPath $dst) -and ((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $f[1])){ Dire ('  gia presente e identico  ' + $f[0]) Gray; continue }
  if(Test-Path -LiteralPath $dst){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss')) -Force; Dire ('  (copia .bak del file preesistente diverso) ' + $f[0]) Yellow }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; Dire ('  COPIATO  ' + $f[0]) Green }
Dire '' White
Dire 'FATTO. Adesso a mano: 1) StefyGold -> grafico NUOVO XAUUSD H1, EA Ultimate_Breakout_EA_FES_V9.99, Input > Carica > 9_StefyGold_PROP o 10_StefyGold_MEDIO; 2) FestiviGuard: aggiungi 992031-992033 a InpMagicOro; 3) NasLory SOLO dopo le Specifiche di US100.cash (contratto).' Yellow
Dire ('Cartella set: ' + $pd) Yellow
