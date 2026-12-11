# MARCATORE_PREPARA_FTMO_K115_v1
# PER IL VPS (terminale FTMO della challenge). Copia in MQL5\Presets i 18 set della flotta reale a rischio x1,15 (K115) e in ritirata R76 (K115_RIT), SHA256 verificati sul commit inchiodato; i set originali non si toccano (nomi diversi). NON attacca EA, NON tocca ordini, NON chiude il terminale.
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
Dire ('FLOTTA K115 + RITIRATA R76  ' + (Get-Date).ToString('yyyy-MM-dd HH:mm') + '   dati: ' + $DATI) Cyan
$of=Join-Path $DATI 'origin.txt'; if(Test-Path -LiteralPath $of){ Dire ('terminale: ' + (((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim())) Gray }

$PIN='388f34dda1e7eefc487a36c2483b70c1de7d8a9a'
$SET=@(
 @('12_NasLory_MEDIO_FTMO_K115.set','0263E8EA3FFB18CF34A711E76B617F18847F2E1678E172038E12F7DB75C5DE08'),
 @('12_NasLory_MEDIO_FTMO_K115_RIT.set','872AFDACE482B81F2F43E4D7364C14B214398A6ED4BA2904A82E6FB0B28E5279'),
 @('1_GoldenZoe_FTMO_K115.set','0580210EF57EBBDC78A2CA26FA6B8A5951C97B29BEC9F2F1D99C8C95F375C4FE'),
 @('1_GoldenZoe_FTMO_K115_RIT.set','B321000FD9A38829534559B9644913B4CC558AB93CE83EB3F4791B934F194B95'),
 @('2_GoldenArtu_FTMO_K115.set','FABF861B9DC25D3D469F64296AEB036C9B2028E320D06E83D7A819A247E1BE15'),
 @('2_GoldenArtu_FTMO_K115_RIT.set','88818D787008F12DA6505D9C58FACB50330B810153D3E64D17F9FD495503E3D4'),
 @('3_ClauBigben_FTMO_K115.set','0F7B9F4C68D908D077F5F6C540A8977B5023318FB9AAA6CC59B7FAC5D959BC5F'),
 @('3_ClauBigben_FTMO_K115_RIT.set','59670E2C00685ACB258BD7D0C35F95E245501260FB818A6EB2E7EF3D9732B774'),
 @('4_GoldichiClau_FTMO_K115.set','BABB570306F6F7829ED3540E46E0B5623566E225CC6E78236ECBA6AA4A44C984'),
 @('4_GoldichiClau_FTMO_K115_RIT.set','A448FFDFDD9D9AD451BEA52FB127E8037BFAF569194C030A64DD800EA18B3C08'),
 @('6_GoldenEmily_MEDIO_FTMO_K115.set','75D73A96FCCB9C0DB305B6085484DDD531C70FE9428B0A0887E069DC8748B005'),
 @('6_GoldenEmily_MEDIO_FTMO_K115_RIT.set','3C107DD2DADDBFFF3A8D51F6E58EB0BFB9588D1709B0DE71CB6EB49FA0CF6176'),
 @('7_YenZoe_MEDIO_FTMO_K115.set','88248C3D4DC7AFD8D608348CFF31BEDCCCDF66C938F073FC3B40FB03D15C669F'),
 @('7_YenZoe_MEDIO_FTMO_K115_RIT.set','F812E41498191797A18445FD6E8DA6A05E62986887A7860D345DF9B25C2856F3'),
 @('8_DowCla_MEDIO_FTMO_K115.set','642E7865E5C438883D0D437D3BA1800B8FC1610815410A04C1AFE0CFBEF6ACD6'),
 @('8_DowCla_MEDIO_FTMO_K115_RIT.set','87B09C7AB20B841F22C40C074DDEB382F93A40E47E223D9FE87BEFDE3985086C'),
 @('9_StefyGold_PROP_FTMO_K115.set','80F5B0D8733958BB0F08360866A544F3EE5191876D752844F9793079392D0B4D'),
 @('9_StefyGold_PROP_FTMO_K115_RIT.set','AAADF1A03705CAAB62767EE25267809A8A9A578AABB974C46AB94DF345DD3C73'))
$W=Join-Path $env:TEMP 'ftmo_k115'; New-Item -ItemType Directory -Force -Path $W | Out-Null; $okDl=$true
foreach($f in $SET){ $tmp=Join-Path $W $f[0]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  try { irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/forward_demo/FTMO_FLOTTA_K115/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp } catch { Dire ('  ERRORE scaricando ' + $f[0] + ': ' + $_.Exception.Message) Red; $okDl=$false; continue }
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $f[1]){ Dire ('  SHA256 DIVERSO ' + $f[0] + ': ' + $H) Red; $okDl=$false } }
if(-not $okDl){ Dire 'MI FERMO: download o SHA256 non validi, non ho copiato nulla.' Red; return }
$pd=Join-Path $DATI 'MQL5\Presets'; New-Item -ItemType Directory -Force -Path $pd | Out-Null
foreach($f in $SET){ $dst=Join-Path $pd $f[0]; $tmp=Join-Path $W $f[0]
  if((Test-Path -LiteralPath $dst) -and ((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -eq $f[1])){ Dire ('  gia presente e identico  ' + $f[0]) Gray; continue }
  if(Test-Path -LiteralPath $dst){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss')) -Force; Dire ('  (copia .bak del file preesistente diverso) ' + $f[0]) Yellow }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; Dire ('  COPIATO  ' + $f[0]) Green }
Dire '' White
Dire 'FATTO. Sono SOLO copiati in MQL5\Presets. Adesso a mano, A CONTO PIATTO (nessuna posizione ne pendente): per ognuno dei 9 EA -> grafico -> tasto destro -> Expert Advisor -> Proprieta -> Dati in ingresso -> Carica -> il file *_K115.set (il livello normale; i *_K115_RIT.set solo se l equity chiude a 76.000 o meno). Magic e Guardian non si toccano.' Yellow
Dire ('Cartella set: ' + $pd) Yellow
