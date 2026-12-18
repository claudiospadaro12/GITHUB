# MARCATORE_PREPARA_PROFILO_REALE_v1
# Per il VPS dove gira il terminale del conto REALE BCM 10105439. Installa il profilo grafici REALE_P3 (15 grafici con EA UBS e Input dei set _REALE) in MQL5\Profiles\Charts. NON tocca ordini ne altri profili, NON accende l Algo Trading. Reaper e MaxBotOro restano a mano.
$ErrorActionPreference='Continue'
$CONTO='10105439'
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ try { $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() } } catch { return '' }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'') }
$DATI=$env:BCM_DATI
if(-not $DATI){ $DATI='C:\Users\Administrator\AppData\Roaming\MetaQuotes\Terminal\E23E1504A8D02A22179395F0652B86B6' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + '\MQL5. Imposta $env:BCM_DATI con la cartella dati del terminale reale (File > Apri cartella dati).') -ForegroundColor Red; return }
Dire ('PREPARA PROFILO REALE_P3  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$okc=$false; foreach($ci in (Join-Path $DATI 'config\common.ini'),(Join-Path $DATI 'Config\common.ini')){ if(Test-Path -LiteralPath $ci){ if((Leggi $ci) -match ('Login\s*=\s*' + $CONTO)){ $okc=$true } } }
if($okc){ Dire ('  il terminale ha il conto ' + $CONTO + ' in common.ini') Green } else { Dire ('  ATTENZIONE: non vedo il conto ' + $CONTO + ' in common.ini: controlla che sia il terminale giusto (File > Apri cartella dati)') Yellow }
$PIN='893afab61d55551501e56fa069c1a30914cb2f7b'
$SHA='4B4108A582FA31041954E42BD3C1BC80D09199A640696807FC28AC4C088243E3'
$W=Join-Path $env:TEMP 'reale_profilo'; Remove-Item -LiteralPath $W -Recurse -Force -ErrorAction SilentlyContinue; New-Item -ItemType Directory -Force -Path $W | Out-Null
$zp=Join-Path $W 'PROFILO_REALE_P3.zip'
Dire '' White; Dire 'PASSO 1: scarico il profilo e verifico lo SHA256' Cyan
try { [Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; Invoke-RestMethod -Uri ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/forward_demo/CONTO_REALE_P3/PROFILO_REALE_P3.zip?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $zp } catch { Dire ('MI FERMO: download non riuscito: ' + $_.Exception.Message) Red; return }
$hz=(Get-FileHash -LiteralPath $zp -Algorithm SHA256).Hash.ToUpperInvariant()
if($hz -ne $SHA){ Dire ('MI FERMO: SHA256 diverso (atteso ' + $SHA + ', letto ' + $hz + '). Non ho copiato nulla.') Red; return }
Dire '  zip scaricato e verificato.' Green
$X=Join-Path $W 'x'; Expand-Archive -LiteralPath $zp -DestinationPath $X -Force
$chr=@(Get-ChildItem -LiteralPath $X -Filter 'chart*.chr' | Sort-Object Name)
if($chr.Count -ne 15){ Dire ('MI FERMO: nello zip ci sono ' + $chr.Count + ' grafici invece di 15.') Red; return }
Dire '' White; Dire 'PASSO 2: controllo ogni grafico del profilo prima di copiarlo' Cyan
$tf=@('M','H','D','W','MN'); $nErr=0
foreach($fl in $chr){ $tx=Leggi $fl.FullName; $sym=''; $pt=-1; $ps=0; $mg=''; $lot=''; $ea=''; $cm=''
  foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim(); if($l.StartsWith('symbol=') -and $sym -eq ''){ $sym=$l.Substring(7) }; if($l.StartsWith('period_type=') -and $pt -lt 0){ $pt=[int]$l.Substring(12) }; if($l.StartsWith('period_size=') -and $ps -eq 0){ $ps=[int]$l.Substring(12) }; if($l.StartsWith('name=Ultimate') -and $ea -eq ''){ $ea=$l.Substring(5) }; if($l.StartsWith('EA_MagicNumber=')){ $mg=$l.Substring(15) }; if($l.StartsWith('StartLots=')){ $lot=$l.Substring(10) }; if($l.StartsWith('EA_Comment=')){ $cm=$l.Substring(11) } }
  $riga=('  ' + $fl.Name + '  ' + $sym + ' ' + $tf[[Math]::Min($pt,4)] + $ps + '  magic ' + $mg + '  lotto ' + $lot + '  ' + $cm)
  if($ea -eq 'Ultimate_Breakout_EA_FES_V9.99' -and $sym -ne '' -and $mg -ne '' -and $lot -ne ''){ Dire $riga Gray } else { Dire ($riga + '   <-- ANOMALIA') Red; $nErr++ } }
if($nErr -gt 0){ Dire 'MI FERMO: grafici con anomalie, non ho copiato nulla.' Red; return }
Dire '' White; Dire 'PASSO 3: copio il profilo REALE_P3 in MQL5\Profiles\Charts' Cyan
$pr=Join-Path $DATI 'MQL5\Profiles\Charts'; New-Item -ItemType Directory -Force -Path $pr | Out-Null
$dst=Join-Path $pr 'REALE_P3'
if(Test-Path -LiteralPath $dst){ $bk=$dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss'); Rename-Item -LiteralPath $dst -NewName (Split-Path $bk -Leaf); Dire ('  esisteva un REALE_P3: rinominato in ' + (Split-Path $bk -Leaf)) Yellow }
New-Item -ItemType Directory -Force -Path $dst | Out-Null
foreach($fl in $chr){ Copy-Item -LiteralPath $fl.FullName -Destination (Join-Path $dst $fl.Name) -Force }
$nc=@(Get-ChildItem -LiteralPath $dst -Filter 'chart*.chr').Count
if($nc -eq 15){ Dire ('  copiati 15 grafici in ' + $dst) Green } else { Dire ('  ERRORE: in ' + $dst + ' ci sono ' + $nc + ' file') Red }
$run=@(Get-Process terminal64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -like '*BCM_Reale*' })
if($run.Count -gt 0){ Dire '  Il terminale reale e aperto: se File > Profilo non mostra REALE_P3, chiudilo (File > Esci) e riaprilo.' Yellow }
Dire '' White; Dire 'COSA FARE ORA' Cyan
Dire '  1) Nel terminale reale: File > Profilo > REALE_P3. Si aprono 15 grafici, ognuno con il suo EA UBS.' White
Dire '  2) Accendi Algo Trading sulla barra (pulsante verde). Controlla il sorriso in alto a destra di ogni grafico.' White
Dire '  3) Aggiungi a mano ReapKiraGold (XAUUSD H1) e MaxBotOro (XAUUSD D1) con i loro set, per ultimi.' White
Dire '  4) Poi lancia RIGA_CONTROLLA_REALE: confronta lotti e magic con i set.' White
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('REALE_PROFILO_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (profilo conto reale)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
