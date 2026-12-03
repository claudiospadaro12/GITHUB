# MARCATORE_INSTALLA_FTMO_COMBO_v1
# Installa (SHA256 verificati) i 4 EA della combinazione 0,5/0,9/0,9/0,15 e i loro set nel terminale MT5 FTMO e COMPILA gli EA. NON chiude il terminale, NON tocca ordini/posizioni/conto, NON attacca EA ai grafici (si fa a mano). Copie .bak dei file preesistenti diversi.
$ErrorActionPreference='Continue'
$CONTO='510359516'
$cand=New-Object System.Collections.Generic.List[object]
$baseT=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'
  if(Test-Path -LiteralPath $of){ $ip=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim(); if($ip -match 'FTMO' -and (Test-Path -LiteralPath (Join-Path $ip 'terminal64.exe'))){ $cand.Add([pscustomobject]@{Inst=$ip;Dati=$o.FullName}) } } }
if($env:FTMO_DATI){ $dd=$env:FTMO_DATI.TrimEnd('\'); $of=Join-Path $dd 'origin.txt'
  if(-not (Test-Path -LiteralPath $of)){ Write-Host ('MI FERMO: in ' + $dd + ' non c e origin.txt') -ForegroundColor Red; return }
  $ip=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\')
  if(-not (Test-Path -LiteralPath (Join-Path $ip 'terminal64.exe'))){ Write-Host ('MI FERMO: origin.txt indica ' + $ip + ' ma li non c e terminal64.exe') -ForegroundColor Red; return }
  $f=@(Get-ChildItem -LiteralPath (Join-Path $dd 'config'),(Join-Path $dd 'logs') -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 6)
  $trovato=(($f.Count -gt 0) -and [bool]($f | Select-String -SimpleMatch -Pattern $CONTO -List -ErrorAction SilentlyContinue))
  Write-Host ('Terminale: ' + $ip) -ForegroundColor Cyan; Write-Host ('Tracce del conto ' + $CONTO + ' nei file di config/log: ' + $(if($trovato){'SI'}else{'NO'})) -ForegroundColor $(if($trovato){'Green'}else{'Yellow'})
  $r=Read-Host 'E il terminale della challenge FTMO? (s/n)'; if($r -ne 's'){ Write-Host 'Annullato, non ho toccato niente.' -ForegroundColor Yellow; return }
  $cand.Clear(); $cand.Add([pscustomobject]@{Inst=$ip;Dati=$dd}); $env:FTMO_MT5=$ip }
if($env:FTMO_MT5 -and -not $env:FTMO_DATI){ $pp=$env:FTMO_MT5.TrimEnd('\'); $dd=$null
  if(-not (Test-Path -LiteralPath (Join-Path $pp 'terminal64.exe'))){ Write-Host ('MI FERMO: in ' + $pp + ' non c e terminal64.exe') -ForegroundColor Red; return }
  if(Test-Path -LiteralPath (Join-Path $pp 'MQL5')){ $dd=$pp } else { foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $ip=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace "[\r\n\0]",'').Trim().TrimEnd('\'); if($ip -eq $pp){ $dd=$o.FullName } } } }
  if(-not $dd){ Write-Host 'MI FERMO: non trovo la cartella dati di quel terminale.' -ForegroundColor Red; return }
  $cand.Clear(); $cand.Add([pscustomobject]@{Inst=$pp;Dati=$dd}) }
$roots=@('C:\','C:\Program Files','C:\Program Files (x86)','D:\')
if(-not $env:FTMO_MT5){ foreach($r in $roots){ foreach($d in @(Get-ChildItem -LiteralPath $r -Directory -Filter '*FTMO*' -ErrorAction SilentlyContinue)){ if((Test-Path -LiteralPath (Join-Path $d.FullName 'terminal64.exe')) -and (Test-Path -LiteralPath (Join-Path $d.FullName 'MQL5')) -and -not ($cand | Where-Object { $_.Dati -eq $d.FullName })){ $cand.Add([pscustomobject]@{Inst=$d.FullName;Dati=$d.FullName}) } } } }
if($cand.Count -eq 0){ Write-Host 'MI FERMO: non trovo nessun terminale MT5 con FTMO nel nome su questo computer. Se sai la cartella, imposta prima la variabile FTMO_MT5 con il percorso del terminale FTMO (dammi il percorso e ti preparo la riga) e rilancia.' -ForegroundColor Red; return }
$hit=@($cand | Where-Object { $d=$_.Dati; $f=@(Get-ChildItem -LiteralPath (Join-Path $d 'config'),(Join-Path $d 'logs') -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 6); ($f.Count -gt 0) -and ($f | Select-String -SimpleMatch -Pattern $CONTO -List -ErrorAction SilentlyContinue) })
if($env:FTMO_MT5){ $T=$cand[0] } elseif($hit.Count -eq 1){ $T=$hit[0] } else {
  $pool=$(if($hit.Count -gt 1){ $hit } else { $cand }); Write-Host ('Terminali FTMO trovati (' + $(if($hit.Count -gt 1){'tutti col conto ' + $CONTO}else{'nessuno con tracce del conto ' + $CONTO}) + '):') -ForegroundColor Yellow
  for($i=0;$i -lt $pool.Count;$i++){ Write-Host (' [' + $i + '] ' + $pool[$i].Inst + '   dati: ' + $pool[$i].Dati) }
  $s=Read-Host 'Numero del terminale della CHALLENGE (quello col conto 510359516)'; if($s -notmatch '^\d+$' -or [int]$s -ge $pool.Count){ Write-Host 'MI FERMO: scelta non valida.' -ForegroundColor Red; return }; $T=$pool[[int]$s] }
$INST=$T.Inst; $DATI=$T.Dati; $MEE=Join-Path $INST 'metaeditor64.exe'
Write-Host ('Uso: ' + $INST + '   (dati: ' + $DATI + ')') -ForegroundColor Cyan
if(-not (Test-Path -LiteralPath $MEE)){ Write-Host ('MI FERMO: non trovo ' + $MEE) -ForegroundColor Red; return }
if(@(Get-Process -Name metaeditor64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -and $_.Path.StartsWith($INST + '\',[StringComparison]::OrdinalIgnoreCase) }).Count -gt 0){ Write-Host 'MI FERMO: chiudi MetaEditor di questo terminale (il terminale MT5 e i tuoi ordini restano com e).' -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='39bd8ac58e88a81922a9e73947076f42f2d9f9ce'
$LISTA=@(
  @('mql5/Experts/GoldenZoe_H4.mq5','MQL5\Experts\FTMO_COMBO','GoldenZoe_H4.mq5','982306A215715BE189037E158062C82227C55220E2FCCC6F627B1D8B8C4FFD2F'),
  @('mql5/Experts/GoldenArtu.mq5','MQL5\Experts\FTMO_COMBO','GoldenArtu.mq5','8B276DBD1B4CB0F403BEEFF8130701EBEE2CCADB87846A43752870113AACED9D'),
  @('mql5/Experts/Gold_Ichimoku_TK_ATR_EA.mq5','MQL5\Experts\FTMO_COMBO','Gold_Ichimoku_TK_ATR_EA.mq5','39C33EFF2AD9C938272EB29AF9D9BDB06358B53E7D686BF61B8B703A186F26EA'),
  @('ea_factory/generated/EAF_RSIPB_GBPUSD_H.mq5','MQL5\Experts\FTMO_COMBO','EAF_RSIPB_GBPUSD_H.mq5','7BAC25A486017B9E145C25D8ABD5B47FB51E255B1FCFC63DD7B17C33DFC0AA3D'),
  @('ea_factory/mql5/Include/EAF/PropFirmShield.mqh','MQL5\Include\EAF','PropFirmShield.mqh','FA3F9DA8B1F86D3ED63DB4E5BE830303555C028BD02F72D910CAB4AA6B81ECDE'),
  @('ea_factory/mql5/Include/EAF/Blocks.mqh','MQL5\Include\EAF','Blocks.mqh','B9322F10A0EEB7E529314EE810E54971F0DF78E296945B49FD29ABE3CF42079A'),
  @('ea_factory/mql5/Include/EAF/Engine.mqh','MQL5\Include\EAF','Engine.mqh','3DFD25BDD03A20B39C9A4801957295CA658D1B072BB57DF2D78D40EB7C903109'),
  @('mql5/Include/ABTG_PausaGuardian.mqh','MQL5\Include','ABTG_PausaGuardian.mqh','3EC971152E85E0082488CC4243FF45AE09948C191D52AB96050B48F94641A737'),
  @('forward_demo/FTMO_COMBO_05_09_09_015/1_GoldenZoe_FTMO_rischio0.5.set','MQL5\Presets','1_GoldenZoe_FTMO_rischio0.5.set','2C11B52F98CD023A6FC266D8EDA9A2DA69B89AE20EF71FAAF2B244E2485D259A'),
  @('forward_demo/FTMO_COMBO_05_09_09_015/2_GoldenArtu_FTMO_rischio0.9.set','MQL5\Presets','2_GoldenArtu_FTMO_rischio0.9.set','42E5E544B96F172CF3D26BDE407C6350E2903D648F793B4AA828A5FCFF1A756E'),
  @('forward_demo/FTMO_COMBO_05_09_09_015/3_EAF_RSIPB_GBPUSD_H_FTMO_rischio0.9.set','MQL5\Presets','3_EAF_RSIPB_GBPUSD_H_FTMO_rischio0.9.set','D2DFB0815DC6183DAD245409C443926F46BC5316C284D536BB33C9039B1972E3'),
  @('forward_demo/FTMO_COMBO_05_09_09_015/4_Gold_Ichimoku_FTMO_rischio0.15.set','MQL5\Presets','4_Gold_Ichimoku_FTMO_rischio0.15.set','53C723E71A67DAAF10F2F391D687B7AA80C25714C65B94A8105893F6855EF3E7')
)
$W=Join-Path $env:TEMP 'ftmo_combo_install'; New-Item -ItemType Directory -Force -Path $W | Out-Null
foreach($f in $LISTA){ $tmp=Join-Path $W $f[2]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $f[3]){ Write-Host ('MI FERMO: SHA256 diverso per ' + $f[2] + ': ' + $H) -ForegroundColor Red; return } }
foreach($f in $LISTA){ $tmp=Join-Path $W $f[2]; $dd=Join-Path $DATI $f[1]; New-Item -ItemType Directory -Force -Path $dd | Out-Null; $dst=Join-Path $dd $f[2]
  if((Test-Path -LiteralPath $dst) -and ((Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToUpperInvariant() -ne $f[3])){ Copy-Item -LiteralPath $dst -Destination ($dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss')) -Force }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; Write-Host ('Installato: ' + $f[1] + '\' + $f[2]) -ForegroundColor Green }
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$stamp=(Get-Date).ToString('yyyyMMdd_HHmm'); $logTot=Join-Path $od ('FTMO_COMBO_compilazione_' + $stamp + '.log'); $tutti=$true; $somm=New-Object System.Collections.Generic.List[string]
foreach($nome in @('GoldenZoe_H4.mq5','GoldenArtu.mq5','Gold_Ichimoku_TK_ATR_EA.mq5','EAF_RSIPB_GBPUSD_H.mq5')){
  $src=Join-Path $DATI ('MQL5\Experts\FTMO_COMBO\' + $nome); $ex5=[IO.Path]::ChangeExtension($src,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue; $lg=Join-Path $W ($nome + '.log')
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $src + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $tx=''; $esito='NESSUN LOG'; if(Test-Path -LiteralPath $lg){ $b=[IO.File]::ReadAllBytes($lg); $tx=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }); $m=[regex]::Match($tx,'Result:\s*(\d+) error\w*,\s*(\d+) warning\w*'); if($m.Success){ $esito=('errori ' + $m.Groups[1].Value + ', avvisi ' + $m.Groups[2].Value) } }
  $ok=((Test-Path -LiteralPath $ex5) -and $esito -match 'errori 0'); if(-not $ok){ $tutti=$false }
  $somm.Add($nome + ': ' + $esito + $(if($ok){' OK'}else{' NON COMPILATO'})); Write-Host ($nome + ': ' + $esito) -ForegroundColor $(if($ok){'Green'}else{'Red'})
  Add-Content -LiteralPath $logTot -Value ('===== ' + $nome + ' =====') -Encoding UTF8; Add-Content -LiteralPath $logTot -Value (($tx -split "`r?`n" | Where-Object { $_ -match 'error|warning|Result' }) -join "`r`n") -Encoding UTF8 }
Add-Content -LiteralPath $logTot -Value ('TERMINALE: ' + $INST + ' | SOMMARIO: ' + ($somm -join ' | ')) -Encoding UTF8
Write-Host ''
if($tutti){ Write-Host 'TUTTI E 4 GLI EA COMPILANO. Ora i passi a mano (nessun EA e stato attaccato):' -ForegroundColor Green
  Write-Host ' 1) Navigatore -> tasto destro su Expert Advisors -> Aggiorna. Gli EA sono in Expert Advisors\FTMO_COMBO.' -ForegroundColor Cyan
  Write-Host ' 2) NUOVI grafici (non toccare quello XAUUSD M1 con la Bulge): XAUUSD H4 = GoldenZoe_H4 ; XAUUSD H1 = GoldenArtu ; XAUUSD H1 = Gold_Ichimoku_TK_ATR_EA ; GBPUSD H4 = EAF_RSIPB_GBPUSD_H.' -ForegroundColor Cyan
  Write-Host ' 3) In Input -> Carica: scegli il set col numero dell EA (1 Zoe, 2 Artu, 4 Ichimoku, 3 GBPUSD_H) dalla cartella Presets. Spunta Consenti trading algoritmico e tieni il pulsante Algo Trading acceso.' -ForegroundColor Cyan
  Write-Host ' 4) Controlla in Esperti che non ci siano errori e che l ora server sia quella attesa (FTMO = ora italiana + 1).' -ForegroundColor Cyan
} else { Write-Host 'ALCUNI EA NON COMPILANO: allega il log qui sotto.' -ForegroundColor Red }
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (log di compilazione)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $logTot -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $logTot + '"') } catch { }
