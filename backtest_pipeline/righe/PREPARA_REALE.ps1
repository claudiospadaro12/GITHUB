# MARCATORE_PREPARA_REALE_v1
# PER IL VPS (o il PC) dove gira il terminale del conto REALE BCM 10105439. Copia in MQL5\Presets i 17 set _REALE (SHA256 verificati sul commit inchiodato), porta nel terminale reale il motore UBS se manca (copia del TUO file gia usato sul terminale FTMO: stesso file, nessuna modifica), controlla Reaper e Goldbot (Market), URL consentiti e storico dei simboli. NON attacca EA, non apre ordini, non tocca grafici, non scrive password. Se i file di destinazione esistono e sono diversi, salva prima una copia .bak.
$ErrorActionPreference='Continue'
$CONTO='10105439'
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ try { $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() } } catch { return '' }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'') }
function ParseEA($tx){ $inE=$false; $inI=$false; $nm=''; $inp=@{}
  foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim()
    if($l -eq '<expert>'){ $inE=$true; continue }; if($l -eq '</expert>'){ $inE=$false; continue }
    if($inE){ if($l -eq '<inputs>'){ $inI=$true; continue }; if($l -eq '</inputs>'){ $inI=$false; continue }
      if($inI){ $i=$l.IndexOf('='); if($i -gt 0){ $inp[$l.Substring(0,$i)]=$l.Substring($i+1) } } elseif($l.StartsWith('name=') -and $nm -eq ''){ $nm=$l.Substring(5) } } }
  return [pscustomobject]@{Ea=$nm;Inp=$inp} }
function Num($s){ $v=0.0; if([double]::TryParse(([string]$s).Trim(),[Globalization.NumberStyles]::Float,[Globalization.CultureInfo]::InvariantCulture,[ref]$v)){ return $v } else { return [double]::NaN } }
$DATI=$env:BCM_DATI
if(-not $DATI){
  $cand=New-Object System.Collections.Generic.List[object]
  $base=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
  if(Test-Path -LiteralPath $base){ foreach($dd in Get-ChildItem -LiteralPath $base -Directory -ErrorAction SilentlyContinue){ if(Test-Path -LiteralPath (Join-Path $dd.FullName 'config')){ $inst=''; $of=Join-Path $dd.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $inst=((Leggi $of) -replace "[\r\n]",'').Trim().TrimEnd('\') }; $cand.Add([pscustomobject]@{Dati=$dd.FullName;Inst=$inst;Portabile=$false}) } } }
  foreach($exe in Get-ChildItem -Path 'C:\' -Filter 'terminal64.exe' -Recurse -Depth 3 -ErrorAction SilentlyContinue){ $dr=$exe.DirectoryName; if($dr -like '*\Program Files*'){ continue }; if(Test-Path -LiteralPath (Join-Path $dr 'config')){ $cand.Add([pscustomobject]@{Dati=$dr;Inst=$dr;Portabile=$true}) } }
  $ok=@(); foreach($c in $cand){ $hit=$false
    foreach($ci in (Join-Path $c.Dati 'config\common.ini'),(Join-Path $c.Dati 'Config\common.ini')){ if(Test-Path -LiteralPath $ci){ if((Leggi $ci) -match ('Login\s*=\s*' + $CONTO)){ $hit=$true } } }
    if(-not $hit){ foreach($lg in (Get-ChildItem -LiteralPath (Join-Path $c.Dati 'logs') -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 6)){ if((Leggi $lg.FullName) -match ("'" + $CONTO + "'")){ $hit=$true; break } } }
    if($hit -and (Test-Path -LiteralPath (Join-Path $c.Dati 'MQL5'))){ $ok += $c } }
  if($ok.Count -eq 0){ Write-Host ('MI FERMO: nessun terminale con il conto ' + $CONTO + ' e cartella MQL5 su questo PC. Se sei sul PC sbagliato, lancia la riga sul VPS; oppure imposta $env:BCM_DATI con la cartella dati del terminale reale.') -ForegroundColor Red; return }
  $DATI=$ok[0].Dati }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + '\MQL5') -ForegroundColor Red; return }
Dire ('PREPARA CONTO REALE ' + $CONTO + '  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan

$PIN='4fa0f1852745a07aa8ae9ec7252a6c2de062d5c7'
$SET=@(
 @('ArtuGolden_REALE.set','74022B866E8689A2719DBA121DF038FD2DCDAD7E07D0778C4D902E282F7BC7B1'),
 @('ClauOro_REALE.set','C1A7EF56EA9EA61081626350B4F8C75ADA513C4D82D3989A0ECBF8BCEB92ADDC'),
 @('DowCla_REALE.set','F2A607A9FD49E1186CA20D85ABDED70BD90B1F69775EC03ECE95E9B63A50F19D'),
 @('GinoLeoPro_REALE.set','8D4F6CF6AF9C1AEDF4165469961EF84A17DDE23E2D0AF83AC91BE1B994F652B0'),
 @('GoldHarbor_REALE.set','455C5ACCF2AC59A8B89D871F8CC800F5A22A6D70CAF27C762AC42B8FC9527CFE'),
 @('GoldenCla_REALE.set','6822BD736D71A9C5229FC978EF1594C6402035E36645913394A7BA11B4F7FB85'),
 @('GoldenEmily_REALE.set','1822C36D144C86EFB36BAF39E3D7B7151B8EDE56969D92474A79251B6F9490A2'),
 @('GoldenLory_REALE.set','B0E45B07C50795B8FCFBB689A8C9F0BA4B22C5D24A37BE0D543F05CCC9757EBF'),
 @('GoldenMax_REALE.set','30788F8747421262ACA9C13AEE70B16FB64B5449639C3E2356C840F33CF1091D'),
 @('GoldenNiky_REALE.set','57DF72AE29359AD1E08C6F9F32D3944E2B8A654F5A7F97A19E959F39BA4E0293'),
 @('GoldenTommy_REALE.set','6F11321918C01C82C74DD6DBB5EDC026D943E5629F59767B493605FF705394FE'),
 @('MaxBotOro_REALE.set','E238F4F4A04F571494F6F949F9785705407988FC6AB552D9516D0A03F7D7AE75'),
 @('MaxGold_REALE.set','FA10670C4795CA6C8C0B648CC91524C59615B038D185C9A1E8AA8E5365C8E959'),
 @('ReapKiraGold_REALE.set','0ACA54F4C33B03CC920D01BF8F84AAAA5258D2A87BABCFB5C59E2F02BA870067'),
 @('StefyGold_REALE.set','E2E71714F67F3B4A765452D3D5D59427D8D57C5A5D4FD714AAB03AE2663DBA1C'),
 @('YenZoe_REALE.set','A660F337DA7CB48AA3A26C64F9FCC942925D687E450CDE02009FEAED48DB4592'),
 @('ZoeGoldie_REALE.set','E791A3CDFBA22BBB8457637B0B3340015FE17FBFEF12F61E2B169914FFA88EE3'))
Dire '' White; Dire 'PASSO 1: scarico i 17 set e verifico lo SHA256' Cyan
$W=Join-Path $env:TEMP 'reale_set'; New-Item -ItemType Directory -Force -Path $W | Out-Null; $okDl=$true
foreach($f in $SET){ $tmp=Join-Path $W $f[0]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  try { irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/forward_demo/CONTO_REALE_P3/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp } catch { Dire ('  ERRORE scaricando ' + $f[0] + ': ' + $_.Exception.Message) Red; $okDl=$false; continue }
  $hh=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($hh -ne $f[1]){ Dire ('  SHA256 DIVERSO ' + $f[0] + ': ' + $hh) Red; $okDl=$false } }
if(-not $okDl){ Dire 'MI FERMO: download o SHA256 non validi, non ho copiato nulla.' Red; return }
Dire '  17 file scaricati e verificati.' Green
Dire '' White; Dire 'PASSO 2: copio i set in MQL5\Presets del terminale reale' Cyan
$pd=Join-Path $DATI 'MQL5\Presets'; New-Item -ItemType Directory -Force -Path $pd | Out-Null; $nCop=0; $nGia=0
foreach($f in $SET){ $dst=Join-Path $pd $f[0]; $tmp=Join-Path $W $f[0]
  if((Test-Path -LiteralPath $dst) -and ((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $f[1])){ Dire ('  gia presente e identico  ' + $f[0]) Gray; $nGia++; continue }
  if(Test-Path -LiteralPath $dst){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss')) -Force; Dire ('  (copia .bak del file preesistente diverso) ' + $f[0]) Yellow }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; $nCop++ }
Dire ('  copiati ' + $nCop + ', gia presenti ' + $nGia + '  in ' + $pd) Green
Dire '' White; Dire 'PASSO 3: gli EA (file .ex5) nel terminale reale' Cyan
$ex=Join-Path $DATI 'MQL5\Experts'
$ubs=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter 'Ultimate_Breakout*.ex5' -ErrorAction SilentlyContinue)
if($ubs.Count -gt 0){ foreach($u in $ubs){ Dire ('  OK motore UBS gia presente: ' + $u.FullName.Substring($DATI.Length) + '  (' + $u.LastWriteTime.ToString('yyyy-MM-dd') + ')') Green } }
else { Dire '  Motore UBS ASSENTE nel terminale reale: cerco una copia del tuo file negli altri terminali di questo computer.' Yellow
  $trov=@(); $bT=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
  foreach($o in @(Get-ChildItem -LiteralPath $bT -Directory -ErrorAction SilentlyContinue)){ if($o.FullName -eq $DATI){ continue }; $trov += @(Get-ChildItem -LiteralPath (Join-Path $o.FullName 'MQL5\Experts') -Recurse -Filter 'Ultimate_Breakout*.ex5' -ErrorAction SilentlyContinue) }
  $trov=@($trov | Sort-Object FullName -Unique)
  if($trov.Count -eq 0){ Dire '  NESSUNA copia trovata: scarica Ultimate_Breakout_EA_FES_V9.99.ex5 (o la versione piu recente) dall area clienti di Wim (scheda Sistema di breakout definitivo) e mettila in MQL5\Experts\WIM del terminale reale.' Red }
  else { $sel=@($trov | Where-Object { $_.Name -like '*FES_V9.99*' } | Select-Object -First 1)[0]; if(-not $sel){ $sel=@($trov | Sort-Object LastWriteTime -Descending | Select-Object -First 1)[0] }; Dire ('  uso la copia: ' + $sel.FullName + '  (' + $sel.Length + ' byte, ' + $sel.LastWriteTime.ToString('yyyy-MM-dd') + ')') Gray
    $dw=Join-Path $ex 'WIM'; New-Item -ItemType Directory -Force -Path $dw | Out-Null; $dstU=Join-Path $dw $sel.Name
    Copy-Item -LiteralPath $sel.FullName -Destination $dstU -Force
    $h1=(Get-FileHash -LiteralPath $sel.FullName -Algorithm SHA256).Hash; $h2=(Get-FileHash -LiteralPath $dstU -Algorithm SHA256).Hash
    if($h1 -eq $h2){ Dire ('  COPIATO ' + $sel.Name + ' in MQL5\Experts\WIM  (SHA256 ' + $h2 + ')') Green; Dire '  Nota: la licenza UBS e legata al numero di conto (fino a 10 attivazioni per EA): il conto 10105439 ne usa una.' Yellow } else { Dire '  ERRORE: la copia non coincide, cancello e riprova a mano' Red; Remove-Item -LiteralPath $dstU -Force -ErrorAction SilentlyContinue } } }
foreach($nm in @(@('The Gold Reaper','*Reaper*.ex5','ReapKiraGold'),@('Goldbot One','*Goldbot*.ex5','MaxBotOro'))){
  $fx=@(Get-ChildItem -LiteralPath $ex -Recurse -Filter $nm[1] -ErrorAction SilentlyContinue)
  if($fx.Count -gt 0){ Dire ('  OK ' + $nm[0] + ' presente: ' + $fx[0].FullName.Substring($DATI.Length)) Green }
  else { Dire ('  MANCA ' + $nm[0] + ' (serve per ' + $nm[2] + '): apri il terminale reale > Esplora (Ctrl+N) > Market > Acquistati > ' + $nm[0] + ' > Installa. E un prodotto del Market legato al tuo account MQL5, non si copia da un altro terminale.') Yellow } }
Dire '' White; Dire 'PASSO 4: controlli di contorno (sola lettura)' Cyan
$ci=@((Join-Path $DATI 'config\common.ini'),(Join-Path $DATI 'Config\common.ini')) | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
if($ci){ $txc=Leggi $ci
  foreach($u in 'tradewithwim.com','forexeasolutions.services'){ if($txc -match [regex]::Escape($u)){ Dire ('  URL consentito presente: ' + $u) Green } else { Dire ('  URL NON consentito: ' + $u + '  -> Strumenti > Opzioni > Expert Advisor > Consenti WebRequest per gli URL elencati: aggiungi https://' + $u) Yellow } }
  if($txc -match '(?im)^\s*AllowDllImport\s*=\s*1'){ Dire '  Import DLL consentito' Gray }
  if($txc -match '(?im)^\s*Enabled\s*=\s*1'){ Dire '  Trading algoritmico: consentito nelle opzioni (il pulsante Algo Trading sulla barra va comunque acceso a mano)' Gray } else { Dire '  Opzioni: trading algoritmico NON risulta consentito (Strumenti > Opzioni > Expert Advisor: Consenti trading algoritmico)' Yellow } } else { Dire '  common.ini non trovato: salto il controllo URL' Gray }
foreach($sy in 'XAUUSD','USDJPY','U30USD'){ $hs=@(Get-ChildItem -LiteralPath (Join-Path $DATI 'bases') -Directory -Recurse -Filter $sy -ErrorAction SilentlyContinue | Where-Object { $_.FullName -match '\\history\\' } | Select-Object -First 1)
  if($hs.Count -gt 0){ Dire ('  storico cartella ' + $sy + ': visto') Gray } else { Dire ('  storico ' + $sy + ': cartella NON vista (apri una volta un grafico di ' + $sy + ')') Yellow } }
Dire '' White
Dire 'COSA FARE ORA (scheda completa: report/SCHEDA_CARICAMENTO_REALE_2026-12-18.md)' Cyan
Dire '  Per ogni riga della scheda: nuovo grafico (simbolo e periodo della scheda) > trascina l EA > scheda Input > Carica > scegli <Nome>_REALE.set > OK > Algo Trading acceso. Un grafico per set, magic mai uguali. Prima i set a lotto fisso, ReapKiraGold per ultimo.' White
Dire '  Dopo il primo ordine di ogni set confronta il Volume in Operazioni con il lotto della scheda; poi rilancia la riga RIGA_CONTROLLA_REALE (chiudi e riapri il terminale una volta prima: salva i profili).' White
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('REALE_PREPARA_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (preparazione conto reale)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') } catch { }
