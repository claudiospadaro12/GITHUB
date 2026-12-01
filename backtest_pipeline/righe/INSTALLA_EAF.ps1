# MARCATORE_INSTALLA_EAF_v1
# Installa i file della EA Factory (SHA256 verificati) nel terminale PRINCIPALE BCM e COMPILA tutti gli EA in MQL5\Experts\EAF. Non apre grafici, non attacca EA, non tocca conti, VPS o ordini. Copie .bak dei file preesistenti.
$ErrorActionPreference='Continue'
if($env:COMPUTERNAME -ne 'DESKTOP-H4D7CAJ'){ Write-Host ('Questa riga e pensata per il PC di backtest DESKTOP-H4D7CAJ. Qui: ' + $env:COMPUTERNAME) -ForegroundColor Yellow }
$INST='C:\Program Files\BCM Markets MT5 Terminal'; $MEE=Join-Path $INST 'metaeditor64.exe'
if(-not (Test-Path -LiteralPath $MEE)){ Write-Host ('MI FERMO: non trovo ' + $MEE) -ForegroundColor Red; return }
$pr=@(Get-Process -Name terminal64,metaeditor64,metatester64 -ErrorAction SilentlyContinue | Where-Object { $_.Path -and $_.Path.StartsWith($INST + '\',[StringComparison]::OrdinalIgnoreCase) })
if($pr.Count -gt 0){ Write-Host 'MI FERMO: il terminale principale BCM o MetaEditor sono aperti. Chiudi SOLO quelli del principale e rilancia (C:\MT5_BCM_Opt puo restare aperto).' -ForegroundColor Red; return }
$DATI=$null; $baseT=Join-Path $env:APPDATA 'MetaQuotes\Terminal'
foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $c0=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace '[\r\n\0]','').Trim(); if($c0.TrimEnd('\') -eq $INST){ $DATI=$o.FullName; break } } }
if(-not $DATI){ Write-Host 'MI FERMO: non trovo la cartella dati del terminale BCM principale.' -ForegroundColor Red; return }
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$PIN='04f4f0ebc0873861663b2df502d81610b8ffcaa7'
$LISTA=@(
  @('ea_factory/mql5/Include/EAF/PropFirmShield.mqh','MQL5\Include\EAF','PropFirmShield.mqh','FA3F9DA8B1F86D3ED63DB4E5BE830303555C028BD02F72D910CAB4AA6B81ECDE'),
  @('ea_factory/mql5/Include/EAF/Blocks.mqh','MQL5\Include\EAF','Blocks.mqh','B9322F10A0EEB7E529314EE810E54971F0DF78E296945B49FD29ABE3CF42079A'),
  @('ea_factory/mql5/Include/EAF/Engine.mqh','MQL5\Include\EAF','Engine.mqh','3DFD25BDD03A20B39C9A4801957295CA658D1B072BB57DF2D78D40EB7C903109'),
  @('mql5/Experts/GoldenZoe_H4.mq5','MQL5\Experts\EAF','GoldenZoe_H4.mq5','982306A215715BE189037E158062C82227C55220E2FCCC6F627B1D8B8C4FFD2F'),
  @('ea_factory/mql5/Experts/EAF_ShieldSmoke.mq5','MQL5\Experts\EAF','EAF_ShieldSmoke.mq5','D4BBFB1D855C3DBEE92BC358DD6F9EDA38C024BB4BE7F5449EBBB4FDDD0AF634'),
  @('ea_factory/generated/EAF_GoldenZoeF.mq5','MQL5\Experts\EAF','EAF_GoldenZoeF.mq5','6ACF359BD255BAD64AF073A22C6120D168B758B2BF5BE1059EACFFDB4855AA44'),
  @('ea_factory/generated/EAF_IBS_D1.mq5','MQL5\Experts\EAF','EAF_IBS_D1.mq5','33C62F4FBEB16165A76B0D3CC9AE676A1B17A988AF4A15EFE13D72112E1D19CA'),
  @('ea_factory/generated/EAF_RSIPB_GBPUSD.mq5','MQL5\Experts\EAF','EAF_RSIPB_GBPUSD.mq5','B5F5291388FB9D58D27026F4B6B2E1128A9BA2369DE52A1C42057537692858B9'),
  @('ea_factory/generated/EAF_RSIPB_GBPUSD_H.mq5','MQL5\Experts\EAF','EAF_RSIPB_GBPUSD_H.mq5','7BAC25A486017B9E145C25D8ABD5B47FB51E255B1FCFC63DD7B17C33DFC0AA3D'),
  @('ea_factory/generated/EAF_GoldenZoeF.set','MQL5\Profiles\Tester','EAF_GoldenZoeF.set','522C2035E247E64E554397530EBE66AA031ED4922F0BEA8610BB1802CFCC7F5E'),
  @('ea_factory/generated/EAF_IBS_D1.set','MQL5\Profiles\Tester','EAF_IBS_D1.set','B061A4C123B6E057ECC8889FC63377E39408B9B247EEB0543669B653D98B617B'),
  @('ea_factory/generated/EAF_RSIPB_GBPUSD.set','MQL5\Profiles\Tester','EAF_RSIPB_GBPUSD.set','5D8399C7FEC2E787009B55C9C5332B8952C68F95E32E4593B90D4A009D076FA2'),
  @('ea_factory/generated/EAF_RSIPB_GBPUSD_H.set','MQL5\Profiles\Tester','EAF_RSIPB_GBPUSD_H.set','790512C12CA84147AEE46362B9D1FC954AB89ED17E6FC3D731FCE9F9871E8F0D')
)
$W=Join-Path $env:TEMP 'eaf_install'; New-Item -ItemType Directory -Force -Path $W | Out-Null
foreach($f in $LISTA){ $tmp=Join-Path $W $f[2]; Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  irm ('https://raw.githubusercontent.com/claudiospadaro12/GITHUB/' + $PIN + '/' + $f[0] + '?cb=' + [Guid]::NewGuid().ToString('N')) -OutFile $tmp
  $H=(Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash.ToUpperInvariant(); if($H -ne $f[3]){ Write-Host ('MI FERMO: SHA256 diverso per ' + $f[2] + ': ' + $H) -ForegroundColor Red; return }
  $dd=Join-Path $DATI $f[1]; New-Item -ItemType Directory -Force -Path $dd | Out-Null; $dst=Join-Path $dd $f[2]
  if(Test-Path -LiteralPath $dst){ $bak=$dst + '.bak_' + (Get-Date).ToString('yyyyMMdd_HHmmss'); Copy-Item -LiteralPath $dst -Destination $bak -Force }
  Copy-Item -LiteralPath $tmp -Destination $dst -Force; Write-Host ('Installato: ' + $f[1] + '\' + $f[2]) -ForegroundColor Green }
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$stamp=(Get-Date).ToString('yyyyMMdd_HHmm'); $logTot=Join-Path $od ('EAF_compilazione_' + $stamp + '.log'); $sommario=New-Object System.Collections.Generic.List[string]; $tutti=$true
foreach($nome in @('GoldenZoe_H4.mq5','EAF_ShieldSmoke.mq5','EAF_GoldenZoeF.mq5','EAF_IBS_D1.mq5','EAF_RSIPB_GBPUSD.mq5','EAF_RSIPB_GBPUSD_H.mq5')){
  $src=Join-Path $DATI ('MQL5\Experts\EAF\' + $nome); $ex5=[IO.Path]::ChangeExtension($src,'.ex5'); Remove-Item -LiteralPath $ex5 -Force -ErrorAction SilentlyContinue
  $lg=Join-Path $W ($nome + '.log')
  [void](Start-Process -FilePath $MEE -ArgumentList ('/compile:"' + $src + '" /include:"' + (Join-Path $DATI 'MQL5') + '" /log:"' + $lg + '"') -PassThru -Wait)
  $esito='NESSUN LOG'; $tx=''
  if(Test-Path -LiteralPath $lg){ $b=[IO.File]::ReadAllBytes($lg); $tx=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }); $m=[regex]::Match($tx,'Result:\s*(\d+) errors?,\s*(\d+) warnings?'); if($m.Success){ $esito=('errori ' + $m.Groups[1].Value + ', avvisi ' + $m.Groups[2].Value) } }
  $ok=((Test-Path -LiteralPath $ex5) -and $esito -match 'errori 0'); if(-not $ok){ $tutti=$false }
  $sommario.Add($nome + ': ' + $esito + $(if($ok){ ' OK' } else { ' NON COMPILATO' }))
  Write-Host ($nome + ': ' + $esito) -ForegroundColor $(if($ok){ 'Green' } else { 'Red' })
  Add-Content -LiteralPath $logTot -Value ('===== ' + $nome + ' =====') -Encoding UTF8; Add-Content -LiteralPath $logTot -Value (($tx -split "`r?`n" | Where-Object { $_ -match 'error|warning|Result' }) -join "`r`n") -Encoding UTF8
}
Add-Content -LiteralPath $logTot -Value ('SOMMARIO: ' + ($sommario -join ' | ')) -Encoding UTF8
Write-Host ''
if($tutti){ Write-Host 'TUTTI GLI EA COMPILANO.' -ForegroundColor Green } else { Write-Host 'ALCUNI EA NON COMPILANO: allega il log qui sotto.' -ForegroundColor Red }
Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (log di compilazione)  ##########' -ForegroundColor Black -BackgroundColor Yellow
Write-Host $logTot -ForegroundColor Black -BackgroundColor Yellow
try { Start-Process explorer.exe -ArgumentList ('/select,"' + $logTot + '"') } catch { }
