#!/usr/bin/env python3
"""Genera backtest_pipeline/righe/INSTALLA_EAF.ps1 (installa i file della Factory nel terminale principale BCM e compila gli EA)
e report/RIGA_INSTALLA_EAF.txt (riga corta con SHA256). Uso: python3 ea_factory/make_installer.py <PIN commit dei file>"""
import sys, hashlib, os, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
pin = sys.argv[1]
def sha(p): return hashlib.sha256(open(os.path.join(R, p), 'rb').read()).hexdigest().upper()
FILES = [('ea_factory/mql5/Include/EAF/' + n, 'MQL5\\Include\\EAF', n) for n in ('PropFirmShield.mqh', 'Blocks.mqh', 'Engine.mqh')]
EXPERTS = ['mql5/Experts/GoldenZoe_H4.mq5', 'ea_factory/mql5/Experts/EAF_ShieldSmoke.mq5', 'ea_factory/generated/EAF_GoldenZoeF.mq5', 'ea_factory/generated/EAF_IBS_D1.mq5', 'ea_factory/generated/EAF_RSIPB_GBPUSD.mq5', 'ea_factory/generated/EAF_RSIPB_GBPUSD_H.mq5']
FILES += [(p, 'MQL5\\Experts\\EAF', os.path.basename(p)) for p in EXPERTS]
FILES += [('ea_factory/generated/' + n, 'MQL5\\Profiles\\Tester', n) for n in ('EAF_GoldenZoeF.set', 'EAF_IBS_D1.set', 'EAF_RSIPB_GBPUSD.set', 'EAF_RSIPB_GBPUSD_H.set')]
lista = ',\n  '.join("@('%s','%s','%s','%s')" % (p, d, n, sha(p)) for p, d, n in FILES)
comp = ','.join("'%s'" % os.path.basename(p) for p in EXPERTS)
ps = r"""# MARCATORE_INSTALLA_EAF_v1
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
$PIN='@@PIN@@'
$LISTA=@(
  @@LISTA@@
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
foreach($nome in @(@@COMP@@)){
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
""".replace('@@PIN@@', pin).replace('@@LISTA@@', lista).replace('@@COMP@@', comp)
open(os.path.join(R, 'backtest_pipeline/righe/INSTALLA_EAF.ps1'), 'w', newline='\n').write(ps)
print('ps1 scritto; file installati:', len(FILES))
