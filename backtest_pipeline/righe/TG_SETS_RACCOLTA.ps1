# =====================================================================
#  MARCATORE_TG_SETS_RACCOLTA_v1
#  v1 (11/12/2026). SOLA LETTURA di un EXPORT di Telegram Desktop (HTML con i FILE
#  scaricati) del topic "My new set files that have potential" (o di un intero
#  gruppo UBS). Raccoglie TUTTO quello che puo contenere set:
#   - legge ogni messaggio (messages*.html di ogni cartella) e scrive il testo di
#     TUTTI i post con data, autore, risposta a, allegati e link;
#   - apre ogni allegato .zip (anche zip DENTRO zip, fino a 4 livelli) e, se trova
#     7-Zip o WinRAR sul PC, anche .rar e .7z; raccoglie ogni file .set;
#   - elenca gli allegati che Telegram NON ha scaricato (file troppo grandi o
#     export senza file) e i link esterni (Drive, Dropbox, Mega, WeTransfer...);
#   - crea UNO zip principale (testi, elenchi, inventario dei set con i parametri
#     chiave, tutti i .set unici) e, se serve, zip "altri documenti" da <= 25 MB.
#  COSA NON FA: non esegue, non apre e non copia eseguibili (.exe .ex5 .dll ...),
#  non cancella niente fuori dalla sua cartella di lavoro, non invia nulla in rete,
#  non tocca MT5, conti o VPS. ASCII PURO (PS 5.1 legge i .ps1 come ANSI).
# =====================================================================
param(
  [string]$Cartella = '',
  [int]$MaxArchivioMB = 1500,
  [int]$MaxDocMB = 8
)
$ErrorActionPreference = 'Stop'
$INV = [Globalization.CultureInfo]::InvariantCulture
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem

function Muori($m) {
  Write-Host ''
  Write-Host ('FERMO: ' + $m) -ForegroundColor Red
  Write-Host 'Nessun file e stato toccato fuori dalla cartella di lavoro.' -ForegroundColor Red
  exit 1
}
function Pulisci-Nome([string]$s, [int]$max = 80) {
  if([string]::IsNullOrEmpty($s)){ return 'x' }
  $t = [regex]::Replace($s, '[^A-Za-z0-9._-]', '_')
  $t = $t.Trim('._')
  if($t.Length -eq 0){ return 'x' }
  if($t.Length -gt $max){ $t = $t.Substring(0, $max) }
  return $t
}
function Testo-Pulito([string]$h) {
  if([string]::IsNullOrEmpty($h)){ return '' }
  $t = [regex]::Replace($h, '<br\s*/?>', "`n")
  $ev = [Text.RegularExpressions.MatchEvaluator]{
    param($m)
    $lab = ($m.Groups[2].Value -replace '<[^>]+>', '')
    $u = [Net.WebUtility]::HtmlDecode($m.Groups[1].Value)
    if($lab.Trim() -eq $u.Trim()){ return $u }
    return ($lab + ' [' + $u + ']')
  }
  $t = [regex]::Replace($t, '<a [^>]*?href="(https?://[^"]+)"[^>]*>(.*?)</a>', $ev, [Text.RegularExpressions.RegexOptions]::Singleline)
  $t = [regex]::Replace($t, '<[^>]+>', '')
  return ([Net.WebUtility]::HtmlDecode($t)).Trim()
}
function Una-Riga([string]$s, [int]$n = 300) {
  if([string]::IsNullOrEmpty($s)){ return '' }
  $t = ($s -replace '[\r\n]+', ' / ') -replace '\s{2,}', ' '
  if($t.Length -gt $n){ $t = $t.Substring(0, $n) + '...' }
  return $t
}
function Trova-File($lista) {
  foreach($p in $lista){ if($p -and (Test-Path -LiteralPath $p)){ return $p } }
  return ''
}

Write-Host '====================================================================='
Write-Host ' RACCOLTA SET DA UN EXPORT DI TELEGRAM (sola lettura)'
Write-Host (' pc   : ' + $env:COMPUTERNAME)
Write-Host (' ora  : ' + (Get-Date).ToString('yyyy-MM-dd HH:mm:ss', $INV))
Write-Host '====================================================================='

# ---- 1) trovo l export
$radici = @()
if($Cartella -ne ''){
  if(-not (Test-Path -LiteralPath $Cartella)){ Muori ('la cartella indicata non esiste: ' + $Cartella) }
  $radici += (Get-Item -LiteralPath $Cartella)
} else {
  $cerca = @((Join-Path $env:USERPROFILE 'Downloads\Telegram Desktop'), (Join-Path $env:USERPROFILE 'Downloads'), [Environment]::GetFolderPath('Desktop'), [Environment]::GetFolderPath('MyDocuments'))
  foreach($c in $cerca){
    if(Test-Path -LiteralPath $c){
      $radici += @(Get-ChildItem -LiteralPath $c -Directory -Filter 'ChatExport_*' -ErrorAction SilentlyContinue)
    }
  }
  $radici = @($radici | Sort-Object LastWriteTime -Descending)
}
if($radici.Count -eq 0){ Muori 'non trovo nessuna cartella ChatExport_* (in Download\Telegram Desktop, Download, Desktop, Documenti). Fai prima l export (istruzioni nel messaggio) oppure passa -Cartella <percorso>.' }
$exp = $radici[0].FullName
Write-Host ('[1] export scelto (il piu recente): ' + $exp) -ForegroundColor Green
if($radici.Count -gt 1){ Write-Host ('    altri export trovati: ' + (($radici | Select-Object -Skip 1 | ForEach-Object { $_.Name }) -join ', ') + ' (se vuoi un altro: -Cartella <percorso>)') }
$htmls = @(Get-ChildItem -LiteralPath $exp -Recurse -File -Filter 'messages*.html' -ErrorAction SilentlyContinue | Where-Object { $_.FullName -notmatch '\\(css|js|images)\\' })
if($htmls.Count -eq 0){ Muori ('in ' + $exp + ' non ci sono file messages*.html: e un export in formato JSON? Rifai l export scegliendo HTML.') }
$nFilesDir = 0
foreach($h in $htmls){ $fd = Join-Path $h.DirectoryName 'files'; if(Test-Path -LiteralPath $fd){ $nFilesDir++ } }
Write-Host ('    file messages*.html: ' + $htmls.Count + '; cartelle files trovate accanto: ' + $nFilesDir)

# ---- 2) cartelle di lavoro
$stamp = (Get-Date).ToString('yyyyMMdd_HHmmss', $INV)
$out = Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'
[void](New-Item -ItemType Directory -Force -Path $out)
$lav = Join-Path $env:USERPROFILE ('abtg_tgsets\' + $stamp)
$stg = Join-Path $lav 'zip_principale'
$dirSet = Join-Path $stg 'set'
$dirAltri = Join-Path $lav 'altri_documenti'
$dirTmp = Join-Path $lav 'tmp'
$dirNonAperti = Join-Path $lav 'archivi_non_aperti'
foreach($d in @($stg, $dirSet, $dirAltri, $dirTmp, $dirNonAperti)){ [void](New-Item -ItemType Directory -Force -Path $d) }

# ---- 3) strumenti per rar / 7z
$prog = @($env:ProgramFiles, ${env:ProgramFiles(x86)})
$cand7 = @(); $candRar = @()
foreach($p in $prog){ if($p){ $cand7 += (Join-Path $p '7-Zip\7z.exe'); $candRar += (Join-Path $p 'WinRAR\UnRAR.exe'); $candRar += (Join-Path $p 'WinRAR\WinRAR.exe') } }
$cmd7 = Get-Command '7z.exe' -ErrorAction SilentlyContinue; if($cmd7){ $cand7 = @($cmd7.Source) + $cand7 }
$cmdU = Get-Command 'UnRAR.exe' -ErrorAction SilentlyContinue; if($cmdU){ $candRar = @($cmdU.Source) + $candRar }
$T7 = Trova-File $cand7
$TRAR = Trova-File $candRar
Write-Host ('[2] 7-Zip: ' + $(if($T7){ $T7 } else { 'NON trovato' }) + ' | WinRAR/UnRAR: ' + $(if($TRAR){ $TRAR } else { 'NON trovato' }))

# ---- 4) leggo tutti i messaggi
$msgs = New-Object System.Collections.ArrayList
$nonScar = New-Object System.Collections.ArrayList
$linkExt = New-Object System.Collections.ArrayList
$ctxPerFile = @{}
$ordine = @($htmls | Sort-Object { $_.DirectoryName }, { $n = [regex]::Match($_.Name, '\d+'); if($n.Success){ [int]$n.Value } else { 1 } })
$utf8 = New-Object Text.UTF8Encoding($false)
$dominiArch = 'drive\.google|docs\.google|dropbox|mediafire|mega\.nz|mega\.co|wetransfer|we\.tl|onedrive|1drv\.ms|sendspace|pixeldrain|github\.com|gofile|filedropper|box\.com|transfer\.sh|swisstransfer|icedrive'
foreach($hf in $ordine){
  $base = $hf.DirectoryName
  $raw = [IO.File]::ReadAllText($hf.FullName, $utf8)
  $titolo = ''
  $mt = [regex]::Match($raw, '<div class="page_header">.*?<div class="text bold">\s*(.*?)\s*</div>', 'Singleline')
  if($mt.Success){ $titolo = Testo-Pulito $mt.Groups[1].Value }
  $sezione = $base.Substring([math]::Min($exp.Length, $base.Length)).TrimStart('\')
  if($sezione -eq ''){ $sezione = '.' }
  $chunks = [regex]::Split($raw, '(?=<div class="message (?:default|service))')
  $ultimoAutore = ''
  foreach($c in $chunks){
    if(-not $c.StartsWith('<div class="message')){ continue }
    if($c.StartsWith('<div class="message service')){ continue }
    $id = ''
    $m = [regex]::Match($c, 'id="message(-?\d+)"'); if($m.Success){ $id = $m.Groups[1].Value }
    $aut = ''
    $m = [regex]::Match($c, '<div class="from_name">\s*(.*?)\s*</div>', 'Singleline')
    if($m.Success){ $aut = Testo-Pulito $m.Groups[1].Value; $ultimoAutore = $aut } else { $aut = $ultimoAutore }
    $dataS = ''; $dt = $null
    $m = [regex]::Match($c, 'class="pull_right date details" title="([^"]*)"')
    if($m.Success){
      $dataS = $m.Groups[1].Value
      try { $dt = [datetime]::ParseExact($dataS.Substring(0, 19), 'dd.MM.yyyy HH:mm:ss', $INV) } catch { $dt = $null }
    }
    $rep = ''
    $m = [regex]::Match($c, 'href="#go_to_message(\d+)"'); if($m.Success){ $rep = $m.Groups[1].Value }
    $testi = @()
    foreach($tm in [regex]::Matches($c, '<div class="text">(.*?)</div>', 'Singleline')){ $testi += (Testo-Pulito $tm.Groups[1].Value) }
    $testo = ($testi -join "`n").Trim()
    $files = @()
    foreach($fm in [regex]::Matches($c, 'class="media clearfix pull_left block_link media_file" href="([^"]+)"')){
      $href = [Net.WebUtility]::HtmlDecode($fm.Groups[1].Value)
      $leaf = [Uri]::UnescapeDataString(($href -replace '\\', '/').Split('/')[-1])
      $files += @{ href = $href; leaf = $leaf; path = (Join-Path $base (($href -replace '/', '\')))  }
    }
    if($c -match '(?i)not included'){
      $tl = @(); foreach($x in [regex]::Matches($c, '<div class="title bold">\s*(.*?)\s*</div>', 'Singleline')){ $tl += (Testo-Pulito $x.Groups[1].Value) }
      $sz = @(); foreach($x in [regex]::Matches($c, '<div class="status details">\s*(.*?)\s*</div>', 'Singleline')){ $sz += (Testo-Pulito $x.Groups[1].Value) }
      [void]$nonScar.Add([pscustomobject]@{ sezione = $sezione; msg_id = $id; data = $dataS; autore = $aut; titolo = ($tl -join ' | '); dimensione = ($sz -join ' | '); testo_post = (Una-Riga $testo) })
    }
    $links = @()
    foreach($lm in [regex]::Matches($c, 'href="(https?://[^"]+)"')){ $u = [Net.WebUtility]::HtmlDecode($lm.Groups[1].Value); if($links -notcontains $u){ $links += $u } }
    foreach($u in $links){
      $arch = 'no'; if($u -match $dominiArch){ $arch = 'SI (possibile archivio/download)' }
      [void]$linkExt.Add([pscustomobject]@{ sezione = $sezione; msg_id = $id; data = $dataS; autore = $aut; url = $u; possibile_download = $arch; testo_post = (Una-Riga $testo 200) })
    }
    [void]$msgs.Add([pscustomobject]@{ sezione = $sezione; titolo = $titolo; id = $id; dataS = $dataS; dt = $dt; autore = $aut; rep = $rep; testo = $testo; files = $files; links = $links })
  }
}
Write-Host ('[3] messaggi letti: ' + $msgs.Count + ' (in ' + $ordine.Count + ' file html); allegati NON scaricati da Telegram: ' + $nonScar.Count + '; link esterni: ' + $linkExt.Count) -ForegroundColor Green

# testo di un messaggio per id (per le risposte) e testo "di contesto" per gli allegati senza didascalia
$perId = @{}
foreach($m2 in $msgs){ if($m2.id -ne ''){ $perId[$m2.sezione + '|' + $m2.id] = $m2 } }
function Contesto([object]$m2, [int]$idx) {
  $t = $m2.testo
  if($t -eq ''){
    for($k = $idx - 1; $k -ge [math]::Max(0, $idx - 5); $k--) {
      $p = $msgs[$k]
      if($p.autore -eq $m2.autore -and $p.testo -ne '' -and $p.sezione -eq $m2.sezione){ $t = '(msg precedente) ' + $p.testo; break }
    }
  }
  if($t -eq '' -and $m2.rep -ne ''){
    $q = $perId[$m2.sezione + '|' + $m2.rep]
    if($q){ $t = '(risposta a) ' + $q.testo }
  }
  return $t
}

# ---- 5) testo di tutti i post
$sb = New-Object Text.StringBuilder
$elAll = New-Object System.Collections.ArrayList
for($i = 0; $i -lt $msgs.Count; $i++){
  $m2 = $msgs[$i]
  $rr = ''
  if($m2.rep -ne ''){
    $q = $perId[$m2.sezione + '|' + $m2.rep]
    if($q){ $rr = ' | risposta a #' + $m2.rep + ' (' + $q.autore + '): ' + (Una-Riga $q.testo 140) } else { $rr = ' | risposta a #' + $m2.rep }
  }
  [void]$sb.AppendLine('#' + $m2.id + ' | ' + $m2.dataS + ' | ' + $m2.autore + ' | [' + $m2.sezione + ' ' + $m2.titolo + ']' + $rr)
  if($m2.testo -ne ''){ [void]$sb.AppendLine($m2.testo) }
  $ctx = @{ id = $m2.id; sezione = $m2.sezione; data = $m2.dataS; autore = $m2.autore; testo = (Una-Riga (Contesto $m2 $i)) }
  if($m2.dt){ $ctx.dataComp = $m2.dt.ToString('yyyyMMdd', $INV) } else { $ctx.dataComp = '00000000' }
  foreach($f in $m2.files){
    [void]$sb.AppendLine('   [ALLEGATO] ' + $f.leaf + ' -> ' + $f.href)
    $ctxPerFile[$f.path.ToLowerInvariant()] = $ctx
    $esiste = Test-Path -LiteralPath $f.path
    $dim = ''
    if($esiste){ $dim = (Get-Item -LiteralPath $f.path).Length }
    [void]$elAll.Add([pscustomobject]@{ sezione = $m2.sezione; msg_id = $m2.id; data = $m2.dataS; autore = $m2.autore; allegato = $f.leaf; presente_su_disco = $(if($esiste){ 'si' } else { 'NO' }); byte = $dim; testo_post = $ctx.testo })
  }
  foreach($u in $m2.links){ [void]$sb.AppendLine('   [LINK] ' + $u) }
  [void]$sb.AppendLine('')
}
[IO.File]::WriteAllText((Join-Path $stg 'messaggi_testo.txt'), $sb.ToString(), $utf8)
$elAll | Export-Csv -LiteralPath (Join-Path $stg 'allegati_elenco.csv') -Delimiter ';' -NoTypeInformation -Encoding UTF8
$mancanti = @($elAll | Where-Object { $_.presente_su_disco -eq 'NO' })
$mancanti | Export-Csv -LiteralPath (Join-Path $stg 'allegati_MANCANTI_su_disco.csv') -Delimiter ';' -NoTypeInformation -Encoding UTF8
$nonScar | Export-Csv -LiteralPath (Join-Path $stg 'allegati_NON_scaricati.csv') -Delimiter ';' -NoTypeInformation -Encoding UTF8
$linkExt | Export-Csv -LiteralPath (Join-Path $stg 'link_esterni.csv') -Delimiter ';' -NoTypeInformation -Encoding UTF8

# ---- 6) apro gli archivi, raccolgo i set
$ESTENSIONI_ARCH = @('.zip', '.rar', '.7z')
$DOCS = @('.txt', '.md', '.pdf', '.docx', '.doc', '.xlsx', '.xls', '.csv', '.htm', '.html', '.xml', '.ini', '.json', '.tpl', '.chr')
$BLOCCATE = @('.exe', '.ex5', '.ex4', '.dll', '.msi', '.bat', '.cmd', '.ps1', '.vbs', '.js', '.jar', '.scr', '.lnk', '.com', '.mq5', '.mq4', '.mqh', '.apk', '.sh')
$script:cont = @{ zip = 0; altriArch = 0; annidati = 0; setTot = 0; setUnici = 0; nonAperti = 0 }
$script:shaVisti = @{}
$script:altriExt = @{}
$script:righeArch = New-Object System.Collections.ArrayList
$script:righeSet = New-Object System.Collections.ArrayList
$script:nomiUsati = @{}

function Registra([string]$tipo, [string]$nome, $dim, [string]$catena, [string]$esito) {
  [void]$script:righeArch.Add([pscustomobject]@{ tipo = $tipo; nome = $nome; byte = $dim; origine = $catena; esito = $esito })
}
function Leggi-Set([string]$path) {
  $b = [IO.File]::ReadAllBytes($path)
  $enc = 'utf8'
  if($b.Length -ge 2 -and $b[0] -eq 0xFF -and $b[1] -eq 0xFE){ $t = [Text.Encoding]::Unicode.GetString($b); $enc = 'utf16le' }
  elseif($b.Length -ge 2 -and $b[0] -eq 0xFE -and $b[1] -eq 0xFF){ $t = [Text.Encoding]::BigEndianUnicode.GetString($b); $enc = 'utf16be' }
  else {
    $z = 0; $n = [math]::Min(400, $b.Length)
    for($i = 1; $i -lt $n; $i += 2){ if($b[$i] -eq 0){ $z++ } }
    if($z -gt ($n / 4)){ $t = [Text.Encoding]::Unicode.GetString($b); $enc = 'utf16le_senza_bom' } else { $t = [Text.Encoding]::UTF8.GetString($b) }
  }
  $d = @{}
  $np = 0
  foreach($l in ($t -split "`r?`n")){
    if($l.Length -lt 3 -or $l.StartsWith(';')){ continue }
    $ix = $l.IndexOf('=')
    if($ix -lt 1){ continue }
    $k = $l.Substring(0, $ix).Trim()
    $v = $l.Substring($ix + 1)
    $jx = $v.IndexOf('||'); if($jx -ge 0){ $v = $v.Substring(0, $jx) }
    $d[$k] = $v.Trim()
    $np++
  }
  $d['_enc'] = $enc
  $d['_np'] = $np
  return $d
}
function Val($d, [string[]]$nomi) {
  foreach($n in $nomi){ foreach($k in $d.Keys){ if($k -ieq $n -or $k.EndsWith('_' + $n, [StringComparison]::OrdinalIgnoreCase)){ return [string]$d[$k] } } }
  return ''
}
function Registra-Set([string]$path, [string]$nomeOrig, [string]$catena, [string]$interno, [hashtable]$ctx) {
  $script:cont.setTot++
  $sha = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash
  $dup = $script:shaVisti.ContainsKey($sha)
  $copia = ''
  if(-not $dup){
    $orig = ''
    if($catena -ne ''){ $orig = ($catena -split ' > ')[0] }
    $nn = ('{0}_{1}__{2}__{3}' -f $ctx.dataComp, (Pulisci-Nome $ctx.autore 20), (Pulisci-Nome $orig 40), (Pulisci-Nome $nomeOrig 70))
    if($nn.Length -gt 170){ $nn = $nn.Substring(0, 170) }
    $k = 1; $cand = $nn
    while($script:nomiUsati.ContainsKey($cand.ToLowerInvariant())){ $k++; $cand = $nn + '_' + $k }
    $script:nomiUsati[$cand.ToLowerInvariant()] = 1
    $copia = 'set\' + $cand + '.set'
    Copy-Item -LiteralPath $path -Destination (Join-Path $dirSet ($cand + '.set')) -Force
    $script:shaVisti[$sha] = $copia
    $script:cont.setUnici++
  } else { $copia = $script:shaVisti[$sha] }
  $p = Leggi-Set $path
  [void]$script:righeSet.Add([pscustomobject]@{
    sha256 = $sha; set = $nomeOrig; copia_nello_zip = $copia; duplicato = $(if($dup){ 'si (stessi byte di sopra)' } else { 'no' })
    origine = $catena; percorso_interno = $interno; msg_id = $ctx.id; data = $ctx.data; autore = $ctx.autore; testo_post = $ctx.testo
    byte = (Get-Item -LiteralPath $path).Length; codifica = $p['_enc']; n_parametri = $p['_np']
    ForceSymbol = (Val $p @('ForceSymbol')); magic = (Val $p @('EA_MagicNumber', 'MagicNumber')); commento = (Val $p @('EA_Comment', 'Comment'))
    Run_Strategy = (Val $p @('Run_Strategy')); StartLots = (Val $p @('StartLots')); Risk = (Val $p @('Risk'))
    Exit_stop = (Val $p @('Exit_stop')); Exit_limit = (Val $p @('Exit_limit'))
    HL_L = (Val $p @('HL_strength_L')); HL_R = (Val $p @('HL_strength_R')); countback = (Val $p @('countback'))
    KillOpen = (Val $p @('KillOpen')); FridayEnd = (Val $p @('FridayEnd')); TimeZones = (Val $p @('UseTradingTimeZones'))
  })
}
function Copia-Doc([string]$path, [string]$nome, [string]$catena, [hashtable]$ctx) {
  $len = (Get-Item -LiteralPath $path).Length
  if($len -gt ($MaxDocMB * 1MB)){ Registra 'documento' $nome $len $catena ('NON copiato (> ' + $MaxDocMB + ' MB)'); return }
  $nn = ('{0}_{1}__{2}' -f $ctx.dataComp, (Pulisci-Nome $ctx.autore 20), (Pulisci-Nome $nome 100))
  $cand = $nn; $k = 1
  while($script:nomiUsati.ContainsKey($cand.ToLowerInvariant())){ $k++; $cand = $nn + '_' + $k }
  $script:nomiUsati[$cand.ToLowerInvariant()] = 1
  Copy-Item -LiteralPath $path -Destination (Join-Path $dirAltri $cand) -Force
  Registra 'documento' $nome $len $catena 'copiato in altri_documenti'
}
function Processa-File([string]$path, [string]$nomeOrig, [string]$catena, [string]$interno, [hashtable]$ctx, [int]$depth) {
  $fi = Get-Item -LiteralPath $path
  $ext = $fi.Extension.ToLowerInvariant()
  if($ext -eq '.set'){ Registra-Set $path $nomeOrig $catena $interno $ctx; return }
  if($ESTENSIONI_ARCH -contains $ext){ Apri-Archivio $path $nomeOrig $catena $ctx $depth; return }
  if($BLOCCATE -contains $ext){ Registra 'eseguibile/sorgente' $nomeOrig $fi.Length $catena 'NON toccato (solo elencato)'; return }
  if($DOCS -contains $ext){ Copia-Doc $path $nomeOrig $catena $ctx; return }
  if(-not $script:altriExt.ContainsKey($ext)){ $script:altriExt[$ext] = 0 }
  $script:altriExt[$ext]++
}
function Apri-Archivio([string]$path, [string]$nomeOrig, [string]$catena, [hashtable]$ctx, [int]$depth) {
  $fi = Get-Item -LiteralPath $path
  $ext = $fi.Extension.ToLowerInvariant()
  $cat2 = $nomeOrig; if($catena -ne ''){ $cat2 = $catena + ' > ' + $nomeOrig }
  if($depth -gt 4){ Registra 'archivio' $nomeOrig $fi.Length $catena 'NON aperto: oltre 4 livelli'; return }
  if($fi.Length -gt ($MaxArchivioMB * 1MB)){ $script:cont.nonAperti++; Registra 'archivio' $nomeOrig $fi.Length $catena ('NON aperto: piu di ' + $MaxArchivioMB + ' MB (rilancia con -MaxArchivioMB piu alto)'); return }
  if($depth -gt 0){ $script:cont.annidati++ }
  $tmp = Join-Path $dirTmp ([Guid]::NewGuid().ToString('N').Substring(0, 8))
  [void](New-Item -ItemType Directory -Force -Path $tmp)
  $mappa = @{}
  $ok = $true
  $esito = 'aperto'
  try {
    if($ext -eq '.zip'){
      $script:cont.zip++
      $arc = [IO.Compression.ZipFile]::OpenRead($path)
      try {
        $i = 0
        foreach($en in $arc.Entries){
          $leaf = $en.Name
          if([string]::IsNullOrEmpty($leaf)){ continue }
          $i++
          $e2 = [IO.Path]::GetExtension($leaf).ToLowerInvariant()
          $vuole = ($e2 -eq '.set') -or ($ESTENSIONI_ARCH -contains $e2) -or ($DOCS -contains $e2)
          if(-not $vuole){
            if($BLOCCATE -contains $e2){ Registra 'eseguibile/sorgente' $leaf $en.Length $cat2 'NON estratto (solo elencato)' }
            else { if(-not $script:altriExt.ContainsKey($e2)){ $script:altriExt[$e2] = 0 }; $script:altriExt[$e2]++ }
            continue
          }
          $lim = $MaxDocMB * 1MB; if($ESTENSIONI_ARCH -contains $e2){ $lim = $MaxArchivioMB * 1MB }
          if($e2 -eq '.set'){ $lim = 5MB }
          if($en.Length -gt $lim){ Registra 'file' $leaf $en.Length $cat2 'NON estratto (troppo grande)'; continue }
          $dst = Join-Path $tmp (('{0:0000}__' -f $i) + (Pulisci-Nome $leaf 120))
          try { [IO.Compression.ZipFileExtensions]::ExtractToFile($en, $dst, $true); $mappa[$dst] = $en.FullName }
          catch { Registra 'file' $leaf $en.Length $cat2 ('ERRORE estrazione (password o danneggiato?): ' + $_.Exception.Message) }
        }
      } finally { $arc.Dispose() }
    } else {
      $script:cont.altriArch++
      $tool = ''; $argv = $null
      if($ext -eq '.rar'){
        if($TRAR){ $tool = $TRAR; $argv = @('x', '-y', '-o+', '-ibck', $path, ($tmp + '\')) }
        elseif($T7){ $tool = $T7; $argv = @('x', '-y', ('-o' + $tmp), $path) }
      } else {
        if($T7){ $tool = $T7; $argv = @('x', '-y', ('-o' + $tmp), $path) }
      }
      if($tool -eq ''){
        $script:cont.nonAperti++
        Registra 'archivio' $nomeOrig $fi.Length $catena ('NON aperto: manca 7-Zip/WinRAR sul PC (' + $ext + '); copiato tal e quale se <= 25 MB')
        if($fi.Length -le 25MB){ Copy-Item -LiteralPath $path -Destination (Join-Path $dirNonAperti ((Pulisci-Nome $ctx.autore 20) + '__' + (Pulisci-Nome $nomeOrig 100))) -Force }
        $ok = $false
      } else {
        & $tool @argv | Out-Null
        if($LASTEXITCODE -ne 0){ $esito = 'aperto con avvisi (codice ' + $LASTEXITCODE + ')' }
      }
    }
    if($ok){
      foreach($f in @(Get-ChildItem -LiteralPath $tmp -Recurse -File -ErrorAction SilentlyContinue)){
        $int = ''; if($mappa.ContainsKey($f.FullName)){ $int = $mappa[$f.FullName] } else { $int = $f.FullName.Substring($tmp.Length).TrimStart('\') }
        $nm = $f.Name -replace '^\d{4}__', ''
        if($mappa.ContainsKey($f.FullName)){ $nm = ($int -replace '\\', '/').Split('/')[-1] }
        Processa-File $f.FullName $nm $cat2 $int $ctx ($depth + 1)
      }
      Registra 'archivio' $nomeOrig $fi.Length $catena $esito
    }
  } catch {
    $script:cont.nonAperti++
    Registra 'archivio' $nomeOrig $fi.Length $catena ('ERRORE: ' + $_.Exception.Message)
  } finally {
    try { Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue } catch { }
  }
}

$cartelleFiles = @($htmls | ForEach-Object { $_.DirectoryName } | Select-Object -Unique)
$daFare = @{}
foreach($cf in $cartelleFiles){
  $fd = Join-Path $cf 'files'
  if(Test-Path -LiteralPath $fd){ foreach($f in @(Get-ChildItem -LiteralPath $fd -Recurse -File -ErrorAction SilentlyContinue)){ $daFare[$f.FullName.ToLowerInvariant()] = $f } }
}
# anche i file indicati nell html ma in cartelle diverse da .\files
foreach($m2 in $msgs){ foreach($f in $m2.files){ if((Test-Path -LiteralPath $f.path) -and -not $daFare.ContainsKey($f.path.ToLowerInvariant())){ $daFare[$f.path.ToLowerInvariant()] = (Get-Item -LiteralPath $f.path) } } }
Write-Host ('[4] allegati su disco da esaminare: ' + $daFare.Count) -ForegroundColor Green
$k = 0
foreach($f in @($daFare.Values | Sort-Object LastWriteTime)){
  $k++
  $ctx = $ctxPerFile[$f.FullName.ToLowerInvariant()]
  if(-not $ctx){ $ctx = @{ id = ''; sezione = ''; data = ''; autore = 'sconosciuto'; testo = '(file non collegato a un messaggio)'; dataComp = '00000000' } }
  if(($k % 10) -eq 0 -or $f.Extension -match '(?i)\.(zip|rar|7z)$'){ Write-Host ('    ' + $k + '/' + $daFare.Count + '  ' + $f.Name) }
  try { Processa-File $f.FullName $f.Name '' '' $ctx 0 }
  catch { Registra 'allegato' $f.Name $f.Length '' ('ERRORE: ' + $_.Exception.Message) }
}

$script:righeArch | Export-Csv -LiteralPath (Join-Path $stg 'contenuto_archivi.csv') -Delimiter ';' -NoTypeInformation -Encoding UTF8
$script:righeSet | Export-Csv -LiteralPath (Join-Path $stg 'set_inventario.csv') -Delimiter ';' -NoTypeInformation -Encoding UTF8
$altri = ($script:altriExt.GetEnumerator() | Sort-Object Name | ForEach-Object { $_.Name + '=' + $_.Value }) -join ', '

# ---- 7) riepilogo e zip
$nNonAp = @($script:righeArch | Where-Object { $_.esito -like 'NON aperto*' -or $_.esito -like 'ERRORE*' }).Count
$rie = @()
$rie += 'RACCOLTA SET DA TELEGRAM -- ' + $stamp
$rie += 'export: ' + $exp
$rie += 'messaggi letti: ' + $msgs.Count + ' (file html: ' + $ordine.Count + ')'
$rie += 'allegati su disco: ' + $daFare.Count + '; citati nei post ma MANCANTI su disco: ' + $mancanti.Count + ' (vedi allegati_MANCANTI_su_disco.csv: file troppo grandi o export senza file: rifare l export con il limite dimensione al massimo); segnalati da Telegram come non scaricati: ' + $nonScar.Count
$rie += 'zip aperti: ' + $script:cont.zip + ' (di cui annidati: ' + $script:cont.annidati + '); rar/7z visti: ' + $script:cont.altriArch + '; archivi NON aperti o con errore: ' + $nNonAp
$rie += 'file .set trovati: ' + $script:cont.setTot + '; UNICI (byte diversi): ' + $script:cont.setUnici
$rie += 'link esterni nei post: ' + $linkExt.Count + ' (vedi link_esterni.csv: possibili zip su Drive/Dropbox/Mega da scaricare a mano)'
$rie += 'altre estensioni viste e non copiate (conteggio): ' + $altri
$rie += 'NON considerati: foto, video, vocali (nell export non c e nulla da leggere se non li hai inclusi): gli screenshot dei backtest NON sono nello zip.'
[IO.File]::WriteAllText((Join-Path $stg 'RIEPILOGO.txt'), (($rie -join "`r`n") + "`r`n"), $utf8)
$zMain = Join-Path $out ('TG_SETS_' + $stamp + '.zip')
if(Test-Path -LiteralPath $zMain){ Remove-Item -LiteralPath $zMain -Force }
[IO.Compression.ZipFile]::CreateFromDirectory($stg, $zMain, [IO.Compression.CompressionLevel]::Optimal, $false)

# zip "altri documenti" e archivi non aperti, a pezzi da <= 25 MB non compressi
$parti = @()
function Zippa-Cartella([string]$dir, [string]$prefisso) {
  $files = @(Get-ChildItem -LiteralPath $dir -File -ErrorAction SilentlyContinue | Sort-Object Name)
  if($files.Count -eq 0){ return }
  $n = 0; $acc = 0; $za = $null
  foreach($f in $files){
    if($null -eq $za -or ($acc + $f.Length) -gt 25MB){
      if($za){ $za.Dispose() }
      $n++
      if($n -gt 12){ Write-Host ('    ATTENZIONE: troppi documenti, mi fermo a 12 pezzi (' + $prefisso + ')') -ForegroundColor Yellow; return }
      $zp = Join-Path $out ($prefisso + '_' + $stamp + '_P' + $n + '.zip')
      $za = [IO.Compression.ZipFile]::Open($zp, 'Create')
      $script:parti += $zp
      $acc = 0
    }
    [void][IO.Compression.ZipFileExtensions]::CreateEntryFromFile($za, $f.FullName, $f.Name, [IO.Compression.CompressionLevel]::Optimal)
    $acc += $f.Length
  }
  if($za){ $za.Dispose() }
}
$script:parti = @()
Zippa-Cartella $dirAltri 'TG_ALTRI'
Zippa-Cartella $dirNonAperti 'TG_ARCHIVI_NON_APERTI'
try { Remove-Item -LiteralPath $dirTmp -Recurse -Force -ErrorAction SilentlyContinue } catch { }

Write-Host ''
$rie | ForEach-Object { Write-Host $_ }
Write-Host ''
Write-Host ('File prodotto principale: ' + $zMain) -ForegroundColor Green
Write-Host ('>>> ALLEGA QUESTO ZIP ALLA CHAT: ' + $zMain + ' <<<') -ForegroundColor Black -BackgroundColor Yellow
foreach($zp in $script:parti){ Write-Host ('>>> ALLEGA ANCHE: ' + $zp + ' <<<') -ForegroundColor Black -BackgroundColor Yellow }
Write-Host ('(cartella di lavoro, si puo cancellare dopo: ' + $lav + ')')
Start-Process explorer.exe -ArgumentList ('/select,"' + $zMain + '"')
Write-Host 'STATO: RACCOLTA_OK'
