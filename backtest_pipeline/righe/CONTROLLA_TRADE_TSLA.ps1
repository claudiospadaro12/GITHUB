# MARCATORE_CONTROLLA_TRADE_TSLA_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_TradeCheck in MQL5\Scripts\ABTG). Legge sul terminale FTMO posizioni, ordini pendenti e deal di TSLA: volume, commissione, swap, magic, e confronta i volumi con le azioni attese di KiraTsla/ArtuTsla/JackTsla. Non tocca ordini, posizioni, EA e non chiude il terminale.
$ErrorActionPreference='Continue'
$DATI=$env:FTMO_DATI; if(-not $DATI){ $DATI=Join-Path $env:APPDATA 'MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756' }
if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Write-Host ('MI FERMO: non trovo ' + $DATI + ' (se il terminale e un altro imposta FTMO_DATI)') -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='1e81c8a0f787b97374babf3806e396f308c952c6'; $SHA='AE54D42FB6C3883981E89FF65247B2D4115BF8FBE4DEB1A236373BFFDE22C51E'
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
$dst=Join-Path $DATI 'MQL5\Scripts\ABTG\ABTG_TradeCheck.mq5'
$ex5=[IO.Path]::ChangeExtension($dst,'.ex5')
$serve=$true; if((Test-Path -LiteralPath $dst) -and (Test-Path -LiteralPath $ex5)){ if((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHA){ $serve=$false } }
if($serve){
  $tmp=Join-Path $env:TEMP 'ABTG_TradeCheck.mq5'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_TradeCheck.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $SHA){ Write-Host ('MI FERMO: SHA256 diverso: ' + $H) -ForegroundColor Red; return }
  New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; Copy-Item -LiteralPath $tmp -Destination $dst -Force
  $of=Join-Path $DATI 'origin.txt'; $INST=$null; if(Test-Path -LiteralPath $of){ $INST=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\') }
  $MEE=$(if($INST){ Join-Path $INST 'metaeditor64.exe' }else{ '' })
  if(-not $MEE -or -not (Test-Path -LiteralPath $MEE)){ Write-Host 'Script copiato ma non trovo MetaEditor: aprilo, compila ABTG_TradeCheck (F7) e rilancia la riga.' -ForegroundColor Yellow; return }
  $lg=Join-Path $env:TEMP 'ABTG_TradeCheck.log'; Remove-Item -LiteralPath $lg -Force -ErrorAction SilentlyContinue
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $tx=''; if(Test-Path -LiteralPath $lg){ $tx=Leggi $lg }; $m=[regex]::Match($tx,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*')
  if(-not ((Test-Path -LiteralPath $ex5) -and $m.Success -and $m.Groups[1].Value -eq '0')){ Write-Host ('LO SCRIPT NON COMPILA: ' + $tx) -ForegroundColor Red; return }
  Write-Host 'Script installato e compilato (0 errori).' -ForegroundColor Green }
$SYM=$env:SPEC_SIMBOLO; if(-not $SYM){ $SYM='TSLA' }
$rep=Join-Path $DATI ('MQL5\Files\ABTG_TRADECHECK_' + $SYM + '.txt')
$pronto=$false; $testo=''
if(Test-Path -LiteralPath $rep){ $eta=((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalMinutes; $testo=Leggi $rep; if($eta -lt 60 -and $testo.Length -gt 50){ $pronto=$true } }
if(-not $pronto){
  Write-Host ''
  Write-Host 'ORA FAI QUESTO (lo script legge soltanto, non tocca niente):' -ForegroundColor Cyan
  Write-Host ' 1) In MT5: Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_TradeCheck su un grafico qualsiasi (Input: simbolo TSLA, giorni 30). Compare un avviso "fatto".' -ForegroundColor Cyan
  Write-Host ' 2) Rilancia QUESTA STESSA riga: mostra e salva il referto. Lancia lo script DOPO che JackTsla ha aperto un ordine (anche solo pendente: il volume si legge dall ordine) e, per la commissione, dopo almeno una chiusura (anche un trade manuale TSLA va bene: la commissione e per simbolo).' -ForegroundColor Cyan
  return }
Dire ('TRADE CHECK ' + $SYM + '  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) Cyan
foreach($riga in ($testo -split "`r?`n")){ if($riga.Trim().Length -gt 0){ $col='Gray'; if($riga -match 'DIVERSO'){ $col='Red' } elseif($riga -match 'atteso \d+: OK'){ $col='Green' } elseif($riga -match '^===|RIEPILOGO'){ $col='Cyan' }; Dire $riga $col } }
Dire '' White
Dire 'Il giudizio finale lo faccio io da questo file: allegalo.' Yellow
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('FTMO_TRADECHECK_' + $SYM + '_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
