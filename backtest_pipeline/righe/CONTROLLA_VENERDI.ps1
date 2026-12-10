# MARCATORE_CONTROLLA_VENERDI_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_ControlloVenerdi in MQL5\Scripts\ABTG). Verifica che TUTTI gli EA chiudano il venerdi sera: (1) input veri di ogni EA attaccato (modelli salvati dallo script) contro le regole; (2) storico del conto: ultima chiusura di ogni venerdi per magic e posizioni che hanno attraversato un weekend; (3) cosa e aperto adesso. Non tocca ordini, posizioni, EA.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' (se il terminale e un altro imposta FTMO_DATI)') -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='e3d02bf8598e6aa6c4118395f1d6d69cce762376'; $SHA='737A1E1F0E926511730908B18E3EF37979833EA85961E98A2C7BA7890A9099B8'
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
$dst=Join-Path $DATI 'MQL5\Scripts\ABTG\ABTG_ControlloVenerdi.mq5'
$ex5=[IO.Path]::ChangeExtension($dst,'.ex5')
$serve=$true; if((Test-Path -LiteralPath $dst) -and (Test-Path -LiteralPath $ex5)){ if((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHA){ $serve=$false } }
if($serve){
  $tmp=Join-Path $env:TEMP 'ABTG_ControlloVenerdi.mq5'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_ControlloVenerdi.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $SHA){ Write-Host ('MI FERMO: SHA256 diverso: ' + $H) -ForegroundColor Red; return }
  New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; Copy-Item -LiteralPath $tmp -Destination $dst -Force
  $of=Join-Path $DATI 'origin.txt'; $INST=$null; if(Test-Path -LiteralPath $of){ $INST=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\') }
  $MEE=$(if($INST){ Join-Path $INST 'metaeditor64.exe' }else{ '' })
  if(-not $MEE -or -not (Test-Path -LiteralPath $MEE)){ Write-Host 'Script copiato ma non trovo MetaEditor: aprilo, compila ABTG_ControlloVenerdi (F7) e rilancia la riga.' -ForegroundColor Yellow; return }
  $lg=Join-Path $env:TEMP 'ABTG_ControlloVenerdi.log'; Remove-Item -LiteralPath $lg -Force -ErrorAction SilentlyContinue
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $tx=''; if(Test-Path -LiteralPath $lg){ $tx=Leggi $lg }; $m=[regex]::Match($tx,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*')
  if(-not ((Test-Path -LiteralPath $ex5) -and $m.Success -and $m.Groups[1].Value -eq '0')){ Write-Host ('LO SCRIPT NON COMPILA: ' + $tx) -ForegroundColor Red; return }
  Write-Host 'Script installato e compilato (0 errori).' -ForegroundColor Green }
$idx=Join-Path $DATI 'MQL5\Files\ABTG_VEN_INDEX.csv'; $rep=Join-Path $DATI 'MQL5\Files\ABTG_VEN_REPORT.txt'
$fresco=$false; if((Test-Path -LiteralPath $idx) -and (Test-Path -LiteralPath $rep)){ $fresco=(((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalMinutes -lt 30) }
if(-not $fresco){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (30 secondi, lo script non tocca niente):' -ForegroundColor Cyan
  Write-Host ' 1) In MT5: Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_ControlloVenerdi su un grafico qualsiasi (negli Input lascia 120 giorni).' -ForegroundColor Cyan
  Write-Host ' 2) Compare un avviso "fatto". Poi RILANCIA QUESTA STESSA RIGA: stampa il referto e il file da allegare.' -ForegroundColor Cyan
  return }
Dire ('CONTROLLO VENERDI  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
Dire '' White; Dire '=== 1) INPUT VERI DEGLI EA ATTACCATI ===' Cyan
$dirT=@((Join-Path $DATI 'MQL5\Profiles\Templates'),(Join-Path $DATI 'Profiles\Templates'))
$tot=0; $ko=0
foreach($riga in ((Leggi $idx) -split "`r?`n" | Select-Object -Skip 1 | Where-Object { $_.Trim().Length -gt 0 })){ $f=$riga -split ';'; if($f.Count -lt 6){ continue }
  $tp=$null; foreach($d in $dirT){ $c=Join-Path $d $f[4]; if(Test-Path -LiteralPath $c){ $tp=$c; break } }; if(-not $tp){ continue }
  $inE=$false; $inI=$false; $nm=''; $inp=@{}
  foreach($l in ((Leggi $tp) -split "`r?`n")){ $l=$l.Trim()
    if($l -eq '<expert>'){ $inE=$true; continue }; if($l -eq '</expert>'){ $inE=$false; continue }
    if($inE){ if($l -eq '<inputs>'){ $inI=$true; continue }; if($l -eq '</inputs>'){ $inI=$false; continue }
      if($inI){ $i=$l.IndexOf('='); if($i -gt 0){ $inp[$l.Substring(0,$i)]=$l.Substring($i+1).Split('|')[0] } } elseif($l.StartsWith('name=') -and $nm -eq ''){ $nm=$l.Substring(5) } } }
  if($nm -eq ''){ continue }
  $et=($f[2] + ' ' + $f[3].Replace('PERIOD_','') + '  ' + $nm); $esito=$null; $det=''
  if($nm -like '*GoldenZoe_H4*'){ $h=[int][string]$inp['InpFridayCloseHour']; $esito=($inp['InpFridayClose'] -eq 'true' -and $h -ge 0 -and $h -le 21); $det=('InpFridayClose=' + $inp['InpFridayClose'] + ' candela H4 delle ' + $h + ':00 server') }
  elseif($nm -like '*GoldenArtu*'){ $h=[int][string]$inp['InpFridayCloseHour']; $esito=($inp['InpFridayCloseHour'] -ne $null -and $h -ge 0 -and $h -le 21); $det=('chiude ' + $inp['InpFridayCloseHour'] + ':' + $inp['InpFridayCloseMin'] + ', stop ingressi ' + $inp['InpFridayNoEntryHour'] + ':' + $inp['InpFridayNoEntryMin']) }
  elseif($nm -like '*ClauBigben*'){ $h=[int][string]$inp['InpShFridayCloseHr']; $esito=($inp['InpShFridayCloseHr'] -ne $null -and $h -ge 0 -and $h -le 21); $det=('InpShFridayCloseHr=' + $inp['InpShFridayCloseHr'] + ' (dall ora server chiude tutto e niente ingressi)') }
  elseif($nm -like '*GoldichiClau*'){ $h=[int][string]$inp['InpFridayCloseHour']; $esito=($inp['InpFridayCloseHour'] -ne $null -and $h -ge 0 -and $h -le 21); $det=('chiude ' + $inp['InpFridayCloseHour'] + ':' + $inp['InpFridayCloseMin'] + ', stop ingressi ' + $inp['InpFridayNoEntryHour'] + ':' + $inp['InpFridayNoEntryMin']) }
  elseif($nm -like '*Ultimate_Breakout*'){ $fe=[string]$inp['FridayEnd']; $mm=[regex]::Match($fe,'^(\d+):(\d+)'); $okT=($mm.Success -and (([int]$mm.Groups[1].Value*60+[int]$mm.Groups[2].Value) -le (21*60+30))); $esito=($okT -and $inp['KillOpen'] -eq 'true' -and $inp['UseTradingTimeZones'] -eq 'true'); $det=('magic ' + $inp['EA_MagicNumber'] + ' | FridayEnd=' + $fe + ' KillOpen=' + $inp['KillOpen'] + ' UseTradingTimeZones=' + $inp['UseTradingTimeZones']) }
  elseif($nm -like '*Guardian*'){ Dire ('  ' + $et + ': Guardian (non e un EA di ingresso; backstop del venerdi non controllato qui)') Gray; continue }
  else { continue }
  $tot++; if(-not $esito){ $ko++ }
  Dire ('  ' + $(if($esito){'OK   '}else{'NO!! '}) + $et + '   ' + $det) $(if($esito){'Green'}else{'Red'}) }
if($tot -eq 0){ Dire '  nessun EA riconosciuto nei modelli (rilancia lo script dal grafico con gli EA attaccati)' Yellow }
Dire '' White; Dire '=== 2) STORICO DEL CONTO E COSA E APERTO ADESSO ===' Cyan
foreach($l in ((Leggi $rep) -split "`r?`n")){ if($l.Trim().Length -eq 0){ continue }; $col='Gray'; if($l -match 'weekend attraversati: [1-9]' -or $l -match '^    \S'){ $col='Yellow' }; if($l -match '^\s+(POSIZIONE|PENDENTE)'){ $col='White' }; if($l -match '^===' -or $l -match 'CONTROLLO VENERDI|OPERAZIONI CHIUSE'){ $col='Cyan' }; Dire $l $col }
Dire '' White
Dire ('VERDETTO CONFIGURAZIONE: ' + $(if($tot -gt 0 -and $ko -eq 0){'TUTTI i ' + $tot + ' EA riconosciuti hanno la chiusura del venerdi attiva (<= 21:30 server).'}elseif($ko -gt 0){$ko.ToString() + ' EA su ' + $tot + ' NON hanno la chiusura del venerdi: correggi prima di venerdi.'}else{'nessun EA verificato'})) $(if($tot -gt 0 -and $ko -eq 0){'Green'}else{'Red'})
Dire 'Nota: in Challenge/Verification il weekend e ammesso (FTMO 05 e 08/12); sul funded Standard no. La chiusura va comunque tenuta attiva.' Gray
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_VENERDI_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
