# MARCATORE_PREPARA_FTMO_ARTUTSLA_v1
# PER IL VPS (terminale FTMO della challenge). Copia in MQL5\Presets i 3 set FTMO di ArtuTsla (PROP/MEDIO/ALTO, TSLA H1) e controlla (sola lettura) motore UBS, storico di TSLA e FestiviGuard. Non carica niente sul grafico (SHA256 verificati sul commit inchiodato). NON attacca ne stacca EA, non tocca ordini, non chiude il terminale.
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
Dire ('PRESET ArtuTsla su FTMO  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$of=Join-Path $DATI 'origin.txt'; if(Test-Path -LiteralPath $of){ Dire ('terminale: ' + (((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim())) Gray }

$PIN='92e0d9b2018bd8a6f0cbceeb64eca1faa78497f0'
$SET=@(
 @('ArtuTsla_PROP.set','ArtuTsla_PROP_FTMO.set','42F8FE0D41468A5426147905ADA318C03C29557D0592D051D2F72FF806793399'),
 @('ArtuTsla_MEDIO.set','ArtuTsla_MEDIO_FTMO.set','3A97E88D8C754DADAE2DB9A07A5DC900F6CE679CF28F1233C5E34E0D85C4FB9A'),
 @('ArtuTsla_ALTO.set','ArtuTsla_ALTO_FTMO.set','6B7FABC0206091FC322FED67DE1EAFB42D6FFB7C7C9D95670780738780519679'))
$W=Join-Path $env:TEMP 'ftmo_artutsla'; New-Item -ItemType Directory -Force -Path $W | Out-Null; $okDl=$true
foreach($f in $SET){ $tmp=Join-Path $W $f[1]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  try { irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/forward_demo/TSLA_SET_NOSTRI/FTMO/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp } catch { Dire ('  ERRORE scaricando ' + $f[0] + ': ' + $_.Exception.Message) Red; $okDl=$false; continue }
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $f[2]){ Dire ('  SHA256 DIVERSO ' + $f[0] + ': ' + $H) Red; $okDl=$false } }
if(-not $okDl){ Dire 'MI FERMO: download o SHA256 non validi, non ho copiato nulla.' Red; return }
$pd=Join-Path $DATI 'MQL5\Presets'; New-Item -ItemType Directory -Force -Path $pd | Out-Null
foreach($f in $SET){ $dst=Join-Path $pd $f[1]; $tmp=Join-Path $W $f[1]
  if((Test-Path -LiteralPath $dst) -and ((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $f[2])){ Dire ('  gia presente e identico  ' + $f[0]) Gray; continue }
  if(Test-Path -LiteralPath $dst){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss')) -Force; Dire ('  (copia .bak del file preesistente diverso) ' + $f[1]) Yellow }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; Dire ('  COPIATO  ' + $f[1]) Green }
Dire '' White
Dire 'CONTROLLI (sola lettura)' Cyan
$ex=Join-Path $DATI 'MQL5\Experts'
$ubs=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter 'Ultimate_Breakout*.ex5' -ErrorAction SilentlyContinue)
if($ubs.Count -eq 0){ Dire '  MANCA il motore UBS (Ultimate_Breakout_EA*.ex5) in MQL5\Experts: senza non parte. Non e nel repo (e di Wim).' Red } else { foreach($u in $ubs){ Dire ('  OK motore UBS  ' + $u.FullName.Substring($DATI.Length) + '  (' + $u.LastWriteTime.ToString('yyyy-MM-dd') + ')') Green } }
$f1=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'bases') -Directory -Recurse -Filter 'TSLA' -ErrorAction SilentlyContinue | Where-Object { $_.FullName -match '\\history\\' } | Select-Object -First 1)
if($f1.Count -gt 0){ Dire '  vista cartella storico TSLA' Green } else { Dire '  NON vista la cartella storico di TSLA: apri una volta il grafico TSLA (H1)' Yellow }
$fg=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter 'ABTG_FestiviGuard.ex5' -ErrorAction SilentlyContinue | Select-Object -First 1)
if($fg.Count -gt 0){ Dire ('  OK FestiviGuard compilato il ' + $fg[0].LastWriteTime.ToString('yyyy-MM-dd HH:mm') + '  (v1.06: deve avere 995021-995023 in InpMagicOro)') Green } else { Dire '  MANCA ABTG_FestiviGuard.ex5' Red }
Dire '' White
Dire 'FATTO. Adesso A MANO (UN SOLO profilo, scelto da te):' Yellow
Dire '  1) FestiviGuard GIA attaccato: apri Input e controlla che InpMagicOro contenga 995021-995023 (altrimenti aggiungi ,995021-995023), poi OK. Giornale: FESTIVI: avviato v1.06.' Yellow
Dire '  2) Grafico NUOVO TSLA, periodo H1 (non H4), EA Ultimate_Breakout_EA_FES_V9.99, Input > Carica > ArtuTsla_PROP_FTMO oppure ArtuTsla_MEDIO_FTMO oppure ArtuTsla_ALTO_FTMO. Trading algoritmico acceso.' Yellow
Dire '  3) Negli Input devono comparire: magic PROP 995021 / MEDIO 995022 / ALTO 995023; MaxLots 54 / 107 / 179; ForceSymbol TSLA; Risk 0; commento Artu-u-accentata-Tsla <profilo> (con l accento: ArtuTsla con la u accentata); chiusura 22:50 tutti i giorni. Mai cambiare magic/commento a set attivo.' Yellow
Dire '  4) Sessione TSLA lun-ven 16:35-23:00 server: il primo ordine arriva alla prima decisione H1 in sessione. Guarda il VOLUME del primo ordine (atteso = MaxLots del profilo, in azioni) e rilancia la riga ABTG_TradeCheck. Se e diverso, STACCA l EA e mandami lo screenshot.' Yellow
Dire '  5) Limiti: set provato solo nel tester BCM su TSLAD_T (Dukascopy, 1 minuto), mai sul feed FTMO; a spread mediano PF 1,40 / 1,198 (R72: B manca 0,002 al cancello 1,20; categoria B per decisione di Claudio), laterale 2018 PF 1,72 (R87); commissione non ancora letta; margine circa 102 EUR per azione (Artu MEDIO 107 azioni = 13,6% di 80.000; insieme a Jack MEDIO 154 azioni = 33%). Nessun consiglio su taglie.' Yellow
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_ARTUTSLA_PRESET_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (preset ArtuTsla)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
