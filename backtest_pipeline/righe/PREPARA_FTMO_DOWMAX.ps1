# MARCATORE_PREPARA_FTMO_DOWMAX_v1
# PER IL VPS (terminale FTMO della challenge). Copia in MQL5\Presets i 3 set FTMO di DowMax v2 (PROP/MEDIO/ALTO, US30.cash D1, solo short) e controlla (sola lettura) motore UBS, storico di US30.cash e FestiviGuard. Non carica niente sul grafico (SHA256 verificati sul commit inchiodato). NON attacca EA, NON tocca ordini, NON chiude il terminale.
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
Dire ('PRESET DowMax su FTMO  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$of=Join-Path $DATI 'origin.txt'; if(Test-Path -LiteralPath $of){ Dire ('terminale: ' + (((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim())) Gray }

$PIN='d57cd9ed7f6eb33a9c01873ee4bf3c53b18d14ae'
$SET=@(
 @('16_DowMax_PROP_FTMO.set','048A66069B9264A55B9406F98CC5D8F535F44F9DD6380DEC37E7CEFDCFD3D53E'),
 @('17_DowMax_MEDIO_FTMO.set','FF7B7FA684F320449CE4B9D89DDFBB5DB183EE40E4AFD74723BB92FC97B4039F'),
 @('18_DowMax_ALTO_FTMO.set','EB12105AB0725D8C49F2745F2E9EAB4923A05329A5992CFC705CED68A29ED56A'))
$W=Join-Path $env:TEMP 'ftmo_dowmax'; New-Item -ItemType Directory -Force -Path $W | Out-Null; $okDl=$true
foreach($f in $SET){ $tmp=Join-Path $W $f[0]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  try { irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/forward_demo/FTMO_DOWMAX/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp } catch { Dire ('  ERRORE scaricando ' + $f[0] + ': ' + $_.Exception.Message) Red; $okDl=$false; continue }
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
if($f1.Count -gt 0){ Dire '  vista cartella storico US30.cash (DowCla e ScalpTommy girano gia su questo simbolo)' Green } else { Dire '  NON vista la cartella storico di US30.cash: apri una volta il grafico US30.cash' Yellow }
$fg=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter 'ABTG_FestiviGuard.ex5' -ErrorAction SilentlyContinue | Select-Object -First 1)
if($fg.Count -gt 0){ Dire ('  OK FestiviGuard compilato il ' + $fg[0].LastWriteTime.ToString('yyyy-MM-dd HH:mm') + '  (il giornale puo dire v1.06 o v1.07: conta che InpMagicOro contenga 996011-996013)') Green } else { Dire '  MANCA ABTG_FestiviGuard.ex5' Red }
Dire '' White
Dire 'FATTO. Adesso A MANO (UN SOLO profilo, scelto da te):' Yellow
Dire '  1) FestiviGuard GIA attaccato: controlla che InpMagicOro contenga 996011-996013 (il controllo del 22/12 22:51 lo dava coperto).' Yellow
Dire '  2) Grafico NUOVO US30.cash, periodo D1 (DowMax e un D1: NON M15 di DowCla ne H1 di ScalpTommy), EA Ultimate_Breakout_EA_FES_V9.99, Input > Carica > 16_DowMax_PROP_FTMO oppure 17_..._MEDIO oppure 18_..._ALTO. Trading algoritmico acceso.' Yellow
Dire '  3) Magic attesi: PROP 996011, MEDIO 996012, ALTO 996013; commento DowMax <profilo>; StartLots 3,09 / 6,18 / 10,3; FridayEnd 21:30; ForceSymbol US30.cash; Risk 0. Mai cambiare magic/commento a set attivo. DowMax fa SOLO short (SELL).' Yellow
Dire '  4) Primo ordine pendente: guarda il VOLUME. Atteso circa 0,6-0,7 x StartLots (PROP 3,09 -> ~2 | MEDIO 6,18 -> ~4 | ALTO 10,3 -> ~6,5-7 lotti; scala col prezzo del Dow: piu alto il prezzo, meno lotti; nel tester 0,87x nel 2020-23, 0,62-0,65x dal 2024). Se e molto diverso, STACCA l EA e mandami lo screenshot.' Yellow
Dire '  5) Limiti da ricordare: DowCla, ScalpTommy e DowMax sono TUTTI su US30.cash (possono aprire posizioni opposte o insieme; il giorno peggiore dei tre insieme NON e misurato); set provato solo nel tester BCM (R94-R95), mai sul feed FTMO; versione FTMO 21:30 non provata col feed FTMO; ALTO ha solo 0,02 punti di margine sul Guardian 4,7% (peggior giorno -4,68%); edge piccolo, quasi tutto nel 2026; il 21-28% delle operazioni dura meno di 2 minuti (conta solo per Upcomers); chiude in giornata (0 weekend nei test).' Yellow
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_DOWMAX_PRESET_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (preset DowMax)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
