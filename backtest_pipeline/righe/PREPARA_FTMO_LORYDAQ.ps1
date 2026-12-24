# MARCATORE_PREPARA_FTMO_LORYDAQ_v1
# PER IL VPS (terminale FTMO della challenge). Copia in MQL5\Presets i 3 set FTMO di LoryDaq (PROP/MEDIO/ALTO, US100.cash H1, Nasdaq breakout S/R) e controlla (sola lettura) motore UBS, storico di US100.cash e FestiviGuard. Non carica niente sul grafico (SHA256 verificati sul commit inchiodato). NON attacca EA, NON tocca ordini, NON chiude il terminale.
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
Dire ('PRESET LoryDaq su FTMO  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$of=Join-Path $DATI 'origin.txt'; if(Test-Path -LiteralPath $of){ Dire ('terminale: ' + (((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim())) Gray }

$PIN='0842f8c6d7c7dcf9fd009f59215ff13e8e28a362'
$SET=@(
 @('19_LoryDaq_PROP_FTMO.set','577DAA3B7778567A2169B1181A0A64D791AAF580731FC15BA68212BD52C546F7'),
 @('20_LoryDaq_MEDIO_FTMO.set','77FDFBF581196FB4F8D6E8611C059A1340FC533FC57E79B5D9CA8AAD168CDBD1'),
 @('21_LoryDaq_ALTO_FTMO.set','CD24B30F3AA7500920BFE84351B28BF103AEE31E43EF732D361C88FB662F3B91'))
$W=Join-Path $env:TEMP 'ftmo_lorydaq'; New-Item -ItemType Directory -Force -Path $W | Out-Null; $okDl=$true
foreach($f in $SET){ $tmp=Join-Path $W $f[0]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  try { irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/forward_demo/FTMO_LORYDAQ/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp } catch { Dire ('  ERRORE scaricando ' + $f[0] + ': ' + $_.Exception.Message) Red; $okDl=$false; continue }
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
$f1=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'bases') -Directory -Recurse -Filter 'US100.cash' -ErrorAction SilentlyContinue | Where-Object { $_.FullName -match '\\history\\' } | Select-Object -First 1)
if($f1.Count -gt 0){ Dire '  vista cartella storico US100.cash (NasLory gira gia su questo simbolo)' Green } else { Dire '  NON vista la cartella storico di US100.cash: apri una volta il grafico US100.cash' Yellow }
$fg=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter 'ABTG_FestiviGuard.ex5' -ErrorAction SilentlyContinue | Select-Object -First 1)
if($fg.Count -gt 0){ Dire ('  OK FestiviGuard compilato il ' + $fg[0].LastWriteTime.ToString('yyyy-MM-dd HH:mm') + '  (il giornale puo dire v1.06 o v1.07: conta che InpMagicOro contenga 997011-997013)') Green } else { Dire '  MANCA ABTG_FestiviGuard.ex5' Red }
Dire '' White
Dire 'FATTO. Adesso A MANO (UN SOLO profilo, scelto da te):' Yellow
Dire '  1) FestiviGuard GIA attaccato: controlla che InpMagicOro contenga 997011-997013 (v1.08 li ha di default; se FestiviGuard e attaccato con Input vecchi aggiungi ,997011-997013 oppure riattaccalo).' Yellow
Dire '  2) Grafico NUOVO US100.cash, periodo H1, EA Ultimate_Breakout_EA_FES_V9.99, Input > Carica > 19_LoryDaq_PROP_FTMO oppure 20_..._MEDIO oppure 21_..._ALTO. Trading algoritmico acceso.' Yellow
Dire '  3) Magic attesi: PROP 997011, MEDIO 997012, ALTO 997013; commento LoryDaq <profilo>; StartLots 1,6 / 3,2 / 5,3; FridayEnd 21:30; KillPending e KillOpen true; ForceSymbol US100.cash; Risk 0. Mai cambiare magic/commento a set attivo. Lo stesso mercato di NasLory (US100.cash H1): se NasLory e attaccato su un altro grafico va bene, ma non lo stesso grafico.' Yellow
Dire '  4) Primo ordine pendente: guarda il VOLUME. Il lotto scala col PREZZO del Nasdaq (nel tester 1,19x StartLots nel 2024-26 e 2,25x nel 2020-23): a ~25.600 atteso circa 1,2x StartLots, cioe PROP ~1,9 | MEDIO ~3,9 | ALTO ~6,5 lotti. Se e molto diverso (o 0,01 lotti), STACCA l EA e mandami lo screenshot.' Yellow
Dire '  5) Limiti da ricordare: LoryDaq e NasLory sono lo STESSO mercato (correlazione mensile sui profitti chiusi 0,57; nel giorno peggiore dei due insieme + DowCla il 21/05/2025 il MEDIO perdeva 2,65%, ALTO 4,50% con flottante); set provato solo nel tester BCM (R103) con venerdi 20:30 BCM, mai sul feed FTMO (US100.cash: contratto 1, tick size 0, margine 2%, swap long circa -655 punti a notte, sessione 01:05-23:50 secondo le specifiche lette il 09/12); versione FTMO 21:30 non provata col feed FTMO; set di terzi (non e un EA nostro da zero); vantaggio in 26 mesi con indici in rialzo (storico 2020-23 con PF 1,50-1,60 solo relativo e spread fisso); il DD nello storico 2020-23 con lotti piu alti era 1,85x gli obiettivi. Conto ora vicino al Guardian totale (72.400): scegli il profilo tu, nessun consiglio da parte mia.' Yellow
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_LORYDAQ_PRESET_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (preset LoryDaq)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
