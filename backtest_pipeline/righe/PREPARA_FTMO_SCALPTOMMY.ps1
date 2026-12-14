# MARCATORE_PREPARA_FTMO_SCALPTOMMY_v1
# PER IL VPS (terminale FTMO della challenge). Copia in MQL5\Presets i 3 set FTMO di ScalpTommy (PROP/MEDIO/ALTO) e controlla (sola lettura) motore UBS e storico di US30.cash. Non carica niente sul grafico (SHA256 verificati sul commit inchiodato). NON attacca EA, NON tocca ordini, NON chiude il terminale.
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
Dire ('PROVA ScalpTommy su FTMO  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$of=Join-Path $DATI 'origin.txt'; if(Test-Path -LiteralPath $of){ Dire ('terminale: ' + (((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim())) Gray }

$PIN='d3c986185a339568f9fd45958eee2769f82b8474'
$SET=@(
 @('13_ScalpTommy_PROP_FTMO.set','973FD1FFBC1F415057B17C1E7D2EC7285D519572B31C105A71B4F94669EBFA58'),
 @('14_ScalpTommy_MEDIO_FTMO.set','CBBBDFA823B638B9A21C9AAA457819A08C493FD3E7A51239478E027276D9B7F4'),
 @('15_ScalpTommy_ALTO_FTMO.set','FAC68279C26A14F8E28BDA11D101F1DC8896EC1CC0A4841CBC912BDB464110D8'))
$W=Join-Path $env:TEMP 'ftmo_scalptommy'; New-Item -ItemType Directory -Force -Path $W | Out-Null; $okDl=$true
foreach($f in $SET){ $tmp=Join-Path $W $f[0]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  try { irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/forward_demo/FTMO_SCALPTOMMY/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp } catch { Dire ('  ERRORE scaricando ' + $f[0] + ': ' + $_.Exception.Message) Red; $okDl=$false; continue }
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $f[1]){ Dire ('  SHA256 DIVERSO ' + $f[0] + ': ' + $H) Red; $okDl=$false } }
if(-not $okDl){ Dire 'MI FERMO: download o SHA256 non validi, non ho copiato nulla.' Red; return }
$pd=Join-Path $DATI 'MQL5\Presets'; New-Item -ItemType Directory -Force -Path $pd | Out-Null
foreach($f in $SET){ $dst=Join-Path $pd $f[0]; $tmp=Join-Path $W $f[0]
  if((Test-Path -LiteralPath $dst) -and ((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $f[1])){ Dire ('  gia presente e identico  ' + $f[0]) Gray; continue }
  if(Test-Path -LiteralPath $dst){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss')) -Force; Dire ('  (copia .bak del file preesistente diverso) ' + $f[0]) Yellow }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; Dire ('  COPIATO  ' + $f[0]) Green }
Dire '' White
Dire 'CONTROLLI (sola lettura)' Cyan
$ex=Join-Path $DATI 'MQL5\Experts'
$ubs=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter 'Ultimate_Breakout*.ex5' -ErrorAction SilentlyContinue)
if($ubs.Count -eq 0){ Dire '  MANCA il motore UBS (Ultimate_Breakout_EA*.ex5) in MQL5\Experts: senza non parte. Non e nel repo (e di Wim).' Red } else { foreach($u in $ubs){ Dire ('  OK motore UBS  ' + $u.FullName.Substring($DATI.Length) + '  (' + $u.LastWriteTime.ToString('yyyy-MM-dd') + ')') Green } }
$f1=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'bases') -Directory -Recurse -Filter 'US30.cash' -ErrorAction SilentlyContinue | Where-Object { $_.FullName -match '\\history\\' } | Select-Object -First 1)
if($f1.Count -gt 0){ Dire '  vista cartella storico US30.cash (DowCla gira gia su questo simbolo)' Green } else { Dire '  NON vista la cartella storico di US30.cash: apri una volta il grafico US30.cash' Yellow }
$fg=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter 'ABTG_FestiviGuard.ex5' -ErrorAction SilentlyContinue | Select-Object -First 1)
if($fg.Count -gt 0){ Dire ('  OK FestiviGuard compilato il ' + $fg[0].LastWriteTime.ToString('yyyy-MM-dd HH:mm') + '  (deve essere la v1.05, con 994011-994013 in InpMagicOro)') Green } else { Dire '  MANCA ABTG_FestiviGuard.ex5' Red }
Dire '' White
Dire 'FATTO. Adesso A MANO (UN SOLO profilo, scelto da te):' Yellow
Dire '  1) FestiviGuard GIA attaccato: apri Input e aggiungi a InpMagicOro ,994011-994013 (se manca), poi OK. Controlla nel giornale: FESTIVI: avviato v1.05.' Yellow
Dire '  2) Grafico NUOVO US30.cash, periodo H1 (non M15 di DowCla), EA Ultimate_Breakout_EA_FES_V9.99, Input > Carica > 13_ScalpTommy_PROP_FTMO oppure 14_..._MEDIO oppure 15_..._ALTO. Trading algoritmico acceso.' Yellow
Dire '  3) Magic attesi: PROP 994011, MEDIO 994012, ALTO 994013; commento ScalpTommy <profilo>; FridayEnd 21:30; ForceSymbol US30.cash. Mai cambiare magic/commento a set attivo.' Yellow
Dire '  4) Primo ordine pendente: guarda il VOLUME. Atteso circa 0,63-0,68 x StartLots (PROP 3,9 -> ~2,5 | MEDIO 7,8 -> ~5 | ALTO 13 -> ~8,5 lotti; scala col prezzo del Dow: piu alto il prezzo, meno lotti). Se e molto diverso, STACCA l EA e mandami lo screenshot.' Yellow
Dire '  5) Limiti da ricordare: DowCla e ScalpTommy sono ENTRAMBI su US30.cash (possono aprire posizioni opposte o insieme; il giorno peggiore insieme NON e misurato); set provato solo nel tester BCM, mai sul feed FTMO; versione FTMO 21:30 non provata col feed FTMO.' Yellow
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_SCALPTOMMY_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (preparazione ScalpTommy)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
