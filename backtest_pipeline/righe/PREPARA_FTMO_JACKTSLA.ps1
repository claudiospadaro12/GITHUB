# MARCATORE_PREPARA_FTMO_JACKTSLA_v1
# PER IL VPS (terminale FTMO della challenge). Copia in MQL5\Presets i 3 set FTMO di JackTsla (PROP/MEDIO/ALTO, TSLA H4) e controlla (sola lettura) motore UBS, storico di TSLA e FestiviGuard. Non carica niente sul grafico (SHA256 verificati sul commit inchiodato). NON attacca ne stacca EA, non tocca ordini, non chiude il terminale.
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
Dire ('PRESET JackTsla su FTMO  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$of=Join-Path $DATI 'origin.txt'; if(Test-Path -LiteralPath $of){ Dire ('terminale: ' + (((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim())) Gray }

$PIN='92e0d9b2018bd8a6f0cbceeb64eca1faa78497f0'
$SET=@(
 @('JackTsla_PROP.set','JackTsla_PROP_FTMO.set','AF3A5F0AA27F4A0F3EFAACB40A9D73E6DACEDE7D8EA2E6C94BAABCDEBA4666C9'),
 @('JackTsla_MEDIO.set','JackTsla_MEDIO_FTMO.set','0BABE4F7A6AFD7BB2E697E19E6493B3585B7B129187BC90078B9525E90B54BE0'),
 @('JackTsla_ALTO.set','JackTsla_ALTO_FTMO.set','846A1F39F667A7871AD8CCF9CC8E6F1443632552DA2B70FCCA3229AC20603EA8'))
$W=Join-Path $env:TEMP 'ftmo_jacktsla'; New-Item -ItemType Directory -Force -Path $W | Out-Null; $okDl=$true
foreach($f in $SET){ $tmp=Join-Path $W $f[1]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  try { irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/forward_demo/TSLA_SET_NOSTRI/FTMO/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp } catch { Dire ('  ERRORE scaricando ' + $f[0] + ': ' + $_.Exception.Message) Red; $okDl=$false; continue }
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $f[2]){ Dire ('  SHA256 DIVERSO ' + $f[0] + ': ' + $H) Red; $okDl=$false } }
if(-not $okDl){ Dire 'MI FERMO: download o SHA256 non validi, non ho copiato nulla.' Red; return }
$pd=Join-Path $DATI 'MQL5\Presets'; New-Item -ItemType Directory -Force -Path $pd | Out-Null
foreach($f in $SET){ $dst=Join-Path $pd $f[1]; $tmp=Join-Path $W $f[1]
  if((Test-Path -LiteralPath $dst) -and ((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $f[1])){ Dire ('  gia presente e identico  ' + $f[0]) Gray; continue }
  if(Test-Path -LiteralPath $dst){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss')) -Force; Dire ('  (copia .bak del file preesistente diverso) ' + $f[1]) Yellow }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; Dire ('  COPIATO  ' + $f[1]) Green }
Dire '' White
Dire 'CONTROLLI (sola lettura)' Cyan
$ex=Join-Path $DATI 'MQL5\Experts'
$ubs=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter 'Ultimate_Breakout*.ex5' -ErrorAction SilentlyContinue)
if($ubs.Count -eq 0){ Dire '  MANCA il motore UBS (Ultimate_Breakout_EA*.ex5) in MQL5\Experts: senza non parte. Non e nel repo (e di Wim).' Red } else { foreach($u in $ubs){ Dire ('  OK motore UBS  ' + $u.FullName.Substring($DATI.Length) + '  (' + $u.LastWriteTime.ToString('yyyy-MM-dd') + ')') Green } }
$f1=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'bases') -Directory -Recurse -Filter 'TSLA' -ErrorAction SilentlyContinue | Where-Object { $_.FullName -match '\\history\\' } | Select-Object -First 1)
if($f1.Count -gt 0){ Dire '  vista cartella storico TSLA' Green } else { Dire '  NON vista la cartella storico di TSLA: apri una volta il grafico TSLA (H4)' Yellow }
$fg=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter 'ABTG_FestiviGuard.ex5' -ErrorAction SilentlyContinue | Select-Object -First 1)
if($fg.Count -gt 0){ Dire ('  OK FestiviGuard compilato il ' + $fg[0].LastWriteTime.ToString('yyyy-MM-dd HH:mm') + '  (v1.06: deve avere 995031-995033 in InpMagicOro)') Green } else { Dire '  MANCA ABTG_FestiviGuard.ex5' Red }
Dire '' White
Dire 'FATTO. Adesso A MANO (UN SOLO profilo, scelto da te):' Yellow
Dire '  1) FestiviGuard GIA attaccato: apri Input e controlla che InpMagicOro contenga 995031-995033 (altrimenti aggiungi ,995031-995033), poi OK. Giornale: FESTIVI: avviato v1.06.' Yellow
Dire '  2) Grafico NUOVO TSLA, periodo H4 (non H1), EA Ultimate_Breakout_EA_FES_V9.99, Input > Carica > JackTsla_PROP_FTMO oppure JackTsla_MEDIO_FTMO oppure JackTsla_ALTO_FTMO. Trading algoritmico acceso.' Yellow
Dire '  3) Negli Input devono comparire: magic PROP 995031 / MEDIO 995032 / ALTO 995033; MaxLots 77 / 154 / 257; ForceSymbol TSLA; Risk 0; commento JackTsla <profilo>; chiusura 22:50 tutti i giorni. Mai cambiare magic/commento a set attivo.' Yellow
Dire '  4) Sessione TSLA lun-ven 16:35-23:00 server: il primo ordine arriva alla prima decisione H4 in sessione. Guarda il VOLUME del primo ordine (atteso = MaxLots del profilo, in azioni) e rilancia la riga ABTG_TradeCheck. Se e diverso, STACCA l EA e mandami lo screenshot.' Yellow
Dire '  5) Limiti: set provato solo nel tester BCM su TSLAD_T (Dukascopy, 1 minuto), mai sul feed FTMO; a spread mediano PF 1,76 / 1,33, al 90 percentile 1,67 / 1,18 (R72); commissione non ancora letta; margine circa 102 EUR per azione. Nessun consiglio su taglie.' Yellow
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_JACKTSLA_PRESET_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (preset JackTsla)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
