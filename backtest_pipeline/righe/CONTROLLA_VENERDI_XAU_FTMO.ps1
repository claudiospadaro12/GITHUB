# MARCATORE_CONTROLLA_VENERDI_XAU_FTMO_v3
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_SpecSimbolo in MQL5\Scripts\ABTG). Legge dal terminale FTMO del VPS le SESSIONI di XAUUSD (o del simbolo scelto) e dice se il venerdi e tornato normale: serve a sapere quando rilanciare R115, R43 e ogni decisioni su orari del venerdi su FTMO. Non tocca ordini, posizioni, EA e non chiude il terminale.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' (imposta FTMO_DATI con la cartella dati del terminale FTMO: File > Apri cartella dati)') -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='ca000dc0112f0d2cd1034b859c1cef243a28134e'; $SHA='77375F218F6149977262BBBB6D1E18B178F3F2B6AE0BA65967856B0534719EB7'
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
$dst=Join-Path $DATI 'MQL5\Scripts\ABTG\ABTG_SpecSimbolo.mq5'
$ex5=[IO.Path]::ChangeExtension($dst,'.ex5')
$serve=$true; if((Test-Path -LiteralPath $dst) -and (Test-Path -LiteralPath $ex5)){ if((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHA){ $serve=$false } }
if($serve){
  $tmp=Join-Path $env:TEMP 'ABTG_SpecSimbolo.mq5'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_SpecSimbolo.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $SHA){ Write-Host ('MI FERMO: SHA256 diverso: ' + $H) -ForegroundColor Red; return }
  New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; Copy-Item -LiteralPath $tmp -Destination $dst -Force
  $of=Join-Path $DATI 'origin.txt'; $INST=$null; if(Test-Path -LiteralPath $of){ $INST=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\') }
  $MEE=$(if($INST){ Join-Path $INST 'metaeditor64.exe' }else{ '' })
  if(-not $MEE -or -not (Test-Path -LiteralPath $MEE)){ Write-Host 'Script copiato ma non trovo MetaEditor: aprilo, compila ABTG_SpecSimbolo (F7) e rilancia la riga.' -ForegroundColor Yellow; return }
  $lg=Join-Path $env:TEMP 'ABTG_SpecSimbolo.log'; Remove-Item -LiteralPath $lg -Force -ErrorAction SilentlyContinue
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $tx=''; if(Test-Path -LiteralPath $lg){ $tx=Leggi $lg }; $m=[regex]::Match($tx,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*')
  if(-not ((Test-Path -LiteralPath $ex5) -and $m.Success -and $m.Groups[1].Value -eq '0')){ Write-Host ('LO SCRIPT NON COMPILA: ' + $tx) -ForegroundColor Red; return }
  Write-Host 'Script installato e compilato (0 errori).' -ForegroundColor Green }
$SYM=$env:SPEC_SIMBOLO; if(-not $SYM){ $SYM='XAUUSD' }
$rep=Join-Path $DATI ('MQL5\Files\ABTG_SPEC_' + $SYM + '.txt')
$cand=Get-ChildItem -LiteralPath (Join-Path $DATI 'MQL5\Files') -Filter 'ABTG_SPEC_*.txt' -ErrorAction SilentlyContinue | Where-Object { ((Get-Date)-$_.LastWriteTime).TotalMinutes -lt 30 } | Sort-Object LastWriteTime -Descending | Select-Object -First 1
if($cand -and -not (Test-Path -LiteralPath $rep -PathType Leaf)){ $rep=$cand.FullName; $SYM=($cand.BaseName -replace '^ABTG_SPEC_','') }
elseif($cand -and ((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalMinutes -ge 30){ $rep=$cand.FullName; $SYM=($cand.BaseName -replace '^ABTG_SPEC_','') }
$fresco=$false; if(Test-Path -LiteralPath $rep){ $fresco=(((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalMinutes -lt 30) }
if(-not $fresco){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (20 secondi, lo script non tocca niente; il terminale FTMO resta aperto, non si tocca):' -ForegroundColor Cyan
  Write-Host (' 1) In MT5 FTMO: Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_SpecSimbolo su un grafico qualsiasi (Input: simbolo ' + $SYM + ' - NELLA FINESTRA degli Input il simbolo di default e JP225.cash: cambialo!).') -ForegroundColor Cyan
  Write-Host ' 2) Compare un avviso "fatto". Poi RILANCIA QUESTA STESSA RIGA: stampa le sessioni e dice se il venerdi e normale.' -ForegroundColor Cyan
  return }
Dire ('SESSIONI ' + $SYM + ' (terminale FTMO del VPS)  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) Cyan
$T=(Leggi $rep); foreach($l in ($T -split "`r?`n")){ if($l.Trim().Length -gt 0){ Dire $l Gray } }
if($T -match 'SIMBOLO NON TROVATO'){ Dire 'Simbolo non trovato: rilancia con $env:SPEC_SIMBOLO=<nome esatto>.' Red }
else {
  Dire '' White; Dire '=== VERDETTO SUL VENERDI ===' Cyan
  $gg=@('dom','lun','mar','mer','gio','ven','sab'); $fine=@{}
  foreach($g in $gg){ $m=[regex]::Match($T,'(?m)^\s*' + $g + ':([^\r\n]*)\r?$'); if($m.Success){ $v=$m.Groups[1].Value.Trim(); $mx=-1; foreach($x in [regex]::Matches($v,'-\s*(\d{1,2}):(\d\d)')){ $o=[int]$x.Groups[1].Value; if($o -gt $mx){ $mx=$o } }; if($v -match '^chiuso' -or $mx -lt 0){ $fine[$g]=-1 } else { $fine[$g]=$mx } } else { $fine[$g]=-2 } }
  Dire ('  ora di fine sessione (ora server): lun ' + $fine['lun'] + ' mar ' + $fine['mar'] + ' mer ' + $fine['mer'] + ' gio ' + $fine['gio'] + ' ven ' + $fine['ven'] + '   (-1 = chiuso, -2 = riga non trovata)') White
  $okMar=($fine['mar'] -ge 21); $okGio=($fine['gio'] -ge 21); $okVen=($fine['ven'] -ge 20)
  if($okMar -and $okGio -and $okVen){ Dire '  VENERDI NORMALE: venerdi aperto fino a ora tarda, come gli altri giorni. le chiusure del venerdi su FTMO su orari del venerdi su FTMO si possono rilanciare (cancella prima le cartelle dei risultati rifatti).' Green }
  elseif($fine['ven'] -eq -1){ Dire '  VENERDI ANCORA CHIUSO nelle sessioni: NON rilanciare R115/R43 (il tester non avrebbe nessun venerdi).' Red }
  elseif($fine['ven'] -eq -2){ Dire '  Riga del venerdi non trovata nel referto: manda il file.' Yellow }
  else { Dire ('  VENERDI ACCORCIATO (fine ' + $fine['ven'] + ':xx contro lun-gio 21+): meglio aspettare, il tester avrebbe un venerdi tagliato.') Yellow }
}
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_SESSIONI_' + $SYM + '_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
