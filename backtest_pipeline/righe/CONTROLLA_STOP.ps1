# MARCATORE_CONTROLLA_STOP_v1
# SOLA LETTURA (salvo copiare e compilare lo script ABTG_StopCheck in MQL5\Scripts\ABTG). Per ogni magic elenca le posizioni e gli ordini pendenti con SL/TP presenti sul SERVER del broker e, se esiste una fotografia ABTG_DumpCharts recente, i valori di useVirtualStops e VirtualSL_Safety_Hardstop_dist degli Input del grafico. Serve a capire se gli stop dei set UBS sono veri (SL sul server) o virtuali (SL = 0). Non tocca ordini, posizioni, EA o grafici e non chiude il terminale.
$ErrorActionPreference='Continue'
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='90d7d999cb66b786d53c57aea232a0f8eb154a64'; $SHA='0F510C6EB8D1148FFF0932033AD9F139B7BA260D414784DCFF75485BDB85E0AB'
$R=New-Object System.Collections.Generic.List[string]
function Dire($t,$c){ $script:R.Add($t); Write-Host $t -ForegroundColor $c }
function Leggi($p){ try { $fs=[IO.File]::Open($p,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite); try{ $ms=New-Object IO.MemoryStream; $fs.CopyTo($ms); $b=$ms.ToArray() } finally { $fs.Dispose() } } catch { return '' }; if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ $t=[Text.Encoding]::Unicode.GetString($b) } else { $t=[Text.Encoding]::UTF8.GetString($b) }; return $t.Replace([string][char]0,'').Replace([string][char]0xFEFF,'') }
function ParseEA($tx){ $inE=$false; $inI=$false; $nm=''; $inp=@{}
  foreach($l in ($tx -split "`r?`n")){ $l=$l.Trim()
    if($l -eq '<expert>'){ $inE=$true; continue }; if($l -eq '</expert>'){ $inE=$false; continue }
    if($inE){ if($l -eq '<inputs>'){ $inI=$true; continue }; if($l -eq '</inputs>'){ $inI=$false; continue }
      if($inI){ $i=$l.IndexOf('='); if($i -gt 0){ $inp[$l.Substring(0,$i)]=$l.Substring($i+1) } } elseif($l.StartsWith('name=') -and $nm -eq ''){ $nm=$l.Substring(5) } } }
  return [pscustomobject]@{Ea=$nm;Inp=$inp} }
function Num($v){ $x=0.0; if([double]::TryParse(([string]$v).Trim(),[Globalization.NumberStyles]::Float,[Globalization.CultureInfo]::InvariantCulture,[ref]$x)){ return $x }; return 0.0 }
$cand=New-Object System.Collections.Generic.List[string]
if($env:ABTG_DATI){ $cand.Add($env:ABTG_DATI) } else { foreach($id in @('59EF0F89033F6F9CFF5584BD0E143756','E23E1504A8D02A22179395F0652B86B6')){ $c=Join-Path $env:APPDATA ('MetaQuotes\Terminal\' + $id); if(Test-Path -LiteralPath (Join-Path $c 'MQL5')){ $cand.Add($c) } } }
if($cand.Count -eq 0){ Write-Host 'MI FERMO: non trovo nessun terminale (imposta $env:ABTG_DATI con la cartella dati del terminale da controllare)' -ForegroundColor Red; return }
Dire ('CONTROLLO STOP SUL SERVER  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm')) Cyan
$pendenti=0
foreach($DATI in $cand){
  Dire '' White; Dire ('=== TERMINALE ' + (Split-Path $DATI -Leaf) + ' ===') Cyan
  $dst=Join-Path $DATI 'MQL5\Scripts\ABTG\ABTG_StopCheck.mq5'; $ex5=[IO.Path]::ChangeExtension($dst,'.ex5')
  $serve=$true; if((Test-Path -LiteralPath $dst) -and (Test-Path -LiteralPath $ex5)){ if((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $SHA){ $serve=$false } }
  if($serve){
    $tmp=Join-Path $env:TEMP 'ABTG_StopCheck.mq5'; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
    irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/mql5/Scripts/ABTG_StopCheck.mq5?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
    $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $SHA){ Dire ('  MI FERMO: SHA256 diverso: ' + $H) Red; continue }
    New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null; Copy-Item -LiteralPath $tmp -Destination $dst -Force
    $of=Join-Path $DATI 'origin.txt'; $INST=$null; if(Test-Path -LiteralPath $of){ $INST=((Leggi $of) -replace "[\r\n\0]",'').Trim().TrimEnd('\') }
    $MEE=''; if($INST){ $MEE=Join-Path $INST 'metaeditor64.exe' }
    if(-not $MEE -or -not (Test-Path -LiteralPath $MEE)){ Dire '  Script copiato ma non trovo MetaEditor: aprilo, compila ABTG_StopCheck (F7) e rilancia la riga.' Yellow; continue }
    $lg=Join-Path $env:TEMP 'ABTG_StopCheck.log'; Remove-Item -LiteralPath $lg -Force -ErrorAction SilentlyContinue
    [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $dst + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
    $tx=''; if(Test-Path -LiteralPath $lg){ $tx=Leggi $lg }; $m=[regex]::Match($tx,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*')
    if(-not ((Test-Path -LiteralPath $ex5) -and $m.Success -and $m.Groups[1].Value -eq '0')){ Dire ('  LO SCRIPT NON COMPILA: ' + $tx) Red; continue }
    Dire '  Script installato e compilato (0 errori).' Green }
  $rep=Join-Path $DATI 'MQL5\Files\ABTG_STOPCHECK.txt'; $testo=''; $eta=9999
  if(Test-Path -LiteralPath $rep){ $eta=[int]((Get-Date)-(Get-Item -LiteralPath $rep).LastWriteTime).TotalMinutes; $testo=Leggi $rep }
  if($eta -gt 60 -or $testo.Length -lt 20){
    $pendenti++
    Dire '  ORA FAI QUESTO su questo terminale (lo script legge soltanto):' Cyan
    Dire '   1) MT5: Navigatore -> Script -> tasto destro Aggiorna -> trascina ABTG\ABTG_StopCheck su un grafico qualsiasi. Compare un avviso "fatto".' Cyan
    Dire '   2) Meglio se in quel momento ci sono ordini pendenti o posizioni aperte dei set UBS (i pendenti si piazzano all orario del set). Per conoscere anche gli Input (useVirtualStops, hard SL) lancia prima ABTG_DumpCharts e poi questo script entro 20 minuti.' Cyan
    Dire '   3) Rilancia QUESTA STESSA riga.' Cyan
    continue }
  # fotografia dei grafici (Input)
  $uvs=@{}; $fonte='nessuna fotografia ABTG_DumpCharts recente: Input non letti'
  $idx=Join-Path $DATI 'MQL5\Files\ABTG_DUMP_INDEX.csv'
  if(Test-Path -LiteralPath $idx){ $etaI=[int]((Get-Date)-(Get-Item -LiteralPath $idx).LastWriteTime).TotalMinutes
    if($etaI -le 20){ $dirT=@((Join-Path $DATI 'MQL5\Profiles\Templates'),(Join-Path $DATI 'Profiles\Templates'))
      foreach($riga in ((Leggi $idx) -split "`r?`n" | Select-Object -Skip 1)){ $f=$riga -split ';'; if($f.Count -lt 6){ continue }
        $tp=$null; foreach($d in $dirT){ $c=Join-Path $d $f[4]; if(Test-Path -LiteralPath $c){ $tp=$c; break } }; if(-not $tp){ continue }
        $e=ParseEA (Leggi $tp)
        if($e.Inp.ContainsKey('useVirtualStops')){ $mg=[string]$e.Inp['EA_MagicNumber']; if(-not $uvs.ContainsKey($mg)){ $uvs[$mg]=[pscustomobject]@{Sim=$f[2];Tf=($f[3] -replace '^PERIOD_','');V=[string]$e.Inp['useVirtualStops'];Hard=[string]$e.Inp['VirtualSL_Safety_Hardstop_dist']} } } }
      $fonte='fotografia ABTG_DumpCharts di ' + $etaI + ' minuti fa' } }
  $righe=@(); $intest=''
  foreach($riga in ($testo -split "`r?`n")){ if($riga.StartsWith('ABTG_StopCheck')){ $intest=$riga } elseif($riga.StartsWith('POS;') -or $riga.StartsWith('ORD;')){ $f=$riga -split ';'; if($f.Count -ge 12){ $righe+=[pscustomobject]@{Tipo=$f[0];Simbolo=$f[2];Magic=$f[3];Lato=$f[4];Sl=(Num $f[7]);Tp=(Num $f[8]);Dist=(Num $f[9]);Pct=(Num $f[10]);Comm=$f[11]} } } }
  Dire ('  Report: ' + $intest.Replace(';',' ')) Gray
  Dire ('  Fonte Input: ' + $fonte) Gray
  if($righe.Count -eq 0){ Dire '  Nessuna posizione ne ordine pendente adesso: non si puo dire nulla. Rilancia lo script quando ci sono pendenti o posizioni dei set UBS.' Yellow; continue }
  foreach($g in ($righe | Group-Object Magic | Sort-Object { [int64](Num $_.Name) })){
    $it=@($g.Group); $n=$it.Count; $npos=@($it | Where-Object { $_.Tipo -eq 'POS' }).Count; $nord=$n-$npos
    $conSl=@($it | Where-Object { $_.Sl -gt 0 }).Count; $conTp=@($it | Where-Object { $_.Tp -gt 0 }).Count
    $pcts=@($it | Where-Object { $_.Sl -gt 0 } | ForEach-Object { $_.Pct } | Sort-Object); $med=''; if($pcts.Count -gt 0){ $med=('{0:N2}' -f $pcts[[int][math]::Floor($pcts.Count/2)]) + '%' }
    $inp=''; if($uvs.ContainsKey($g.Name)){ $u=$uvs[$g.Name]; $inp='  | Input: useVirtualStops=' + $u.V + ', hard SL=' + $u.Hard }
    $nome=($it[0].Comm -split '\s+')[0]
    $riass='  magic ' + $g.Name + ' (' + $it[0].Simbolo + ', ' + $nome + '): ' + $npos + ' posizioni, ' + $nord + ' pendenti | SL sul server ' + $conSl + '/' + $n + ', TP ' + $conTp + '/' + $n + $(if($med){ ', distanza SL mediana ' + $med }else{ '' }) + $inp
    if($conSl -eq $n){ Dire ($riass + '  -> STOP VERO sul server') Green } elseif($conSl -eq 0){ Dire ($riass + '  -> NESSUNO SL sul server (stop virtuale o assente)') Yellow } else { Dire ($riass + '  -> MISTO') Yellow } }
  Dire '  Lettura: SL > 0 su tutte le righe di un set UBS = lo stop e sul broker (virtuale spento o hard SL attivo); SL = 0 = lo stop e solo dentro l EA e, se l hard SL e 0, non c e protezione da disconnessione (manuale UBS pag. 23 e 38). Un set con SL > 0 e useVirtualStops spento non usa l hard SL.' Gray }
Dire '' White
if($pendenti -gt 0){ Dire ('Per ' + $pendenti + ' terminale/i manca ancora il referto: segui i passi sopra e rilancia.') Yellow }
Dire 'Il giudizio lo faccio io da questo file: allegalo.' Yellow
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$out=Join-Path $od ('STOP_CONTROLLO_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt'); Set-Content -LiteralPath $out -Value $R -Encoding UTF8
Write-Host ''
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $out -ForegroundColor Black -BackgroundColor Yellow
try{ Start-Process explorer.exe -ArgumentList ('/select,"' + $out + '"') }catch{}
