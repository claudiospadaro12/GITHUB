import hashlib,sys
src=open('/home/user/GITHUB/backtest_pipeline/righe/TESTER_GOLDENARTU.ps1',encoding='utf-8').read()
def rep(a,b,n=1):
    global src
    assert src.count(a)==n,(a,src.count(a)); src=src.replace(a,b)
rep("$INST='C:\\Program Files\\BCM Markets MT5 Terminal'; $EXE=Join-Path $INST 'terminal64.exe'",
"$cand=@('C:\\MT5_BCM_Tester2','C:\\MT5_BCM_Opt'); if($env:GA_INST){ $cand=@($env:GA_INST) + $cand }; $INST=$null; foreach($c in $cand){ if((-not $INST) -and (Test-Path -LiteralPath (Join-Path $c 'terminal64.exe'))){ $INST=$c } }\n"
"if(-not $INST){ Write-Host 'MT5 portable cercati e NON trovati: C:\\MT5_BCM_Tester2, C:\\MT5_BCM_Opt. Cartelle con terminal64.exe che vedo:' -ForegroundColor Yellow; foreach($r in @('C:\\',[Environment]::GetFolderPath('Desktop'),(Join-Path $env:USERPROFILE 'Documents'),'D:\\')){ if(Test-Path -LiteralPath $r){ foreach($d in @(Get-ChildItem -LiteralPath $r -Directory -ErrorAction SilentlyContinue)){ if(Test-Path -LiteralPath (Join-Path $d.FullName 'terminal64.exe')){ Write-Host ('   ' + $d.FullName) -ForegroundColor Yellow } } } }; Fermo 'nessun MT5 portable trovato: mandami lo screenshot di questa finestra.'; return }\n"
"Write-Host ('Uso il terminale portable: ' + $INST) -ForegroundColor Cyan; $EXE=Join-Path $INST 'terminal64.exe'")
L=src.split('\n'); i=[k for k,l in enumerate(L) if l.startswith('$DATI=$null;')][0]
L[i:i+3]=["$PORT=Test-Path -LiteralPath (Join-Path $INST 'MQL5'); $PF=$(if($PORT){'/portable '}else{''}); $DATI=$null; $baseT=Join-Path $env:APPDATA 'MetaQuotes\\Terminal'",
 "if($PORT){ $DATI=$INST } else { foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $c0=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace '[\\r\\n\\0]','').Trim(); if($c0 -ieq $INST){ $DATI=$o.FullName } } } }",
 "if(-not $DATI){ Fermo ('non trovo i dati di ' + $INST + ': ne cartella MQL5 dentro (portable) ne origin.txt in AppData (installazione normale). Mandami lo screenshot.'); return }",
 "Write-Host ('Modo: ' + $(if($PORT){'portable'}else{'installazione normale'}) + '; cartella dati ' + $DATI) -ForegroundColor Cyan; $bs=Join-Path $DATI 'bases'; if(Test-Path -LiteralPath $bs){ Write-Host ('Server/storici presenti: ' + ((Get-ChildItem -LiteralPath $bs -Directory | ForEach-Object { $_.Name }) -join ', ')) -ForegroundColor Cyan } else { Write-Host 'ATTENZIONE: nessuna cartella bases: il terminale potrebbe non avere mai scaricato storici.' -ForegroundColor Yellow }"]
# --- conto per il tester: Login/Server dal config del terminale scelto, altrimenti da quello principale (la password NON si scrive: e quella salvata dal terminale)
k=[n for n,l in enumerate(L) if l.startswith("Write-Host ('Modo: '")][0]
L[k+1:k+1]=[
 "function LeggiCfg($d){ $r=@{}; $f=Join-Path $d 'config\\common.ini'; if(Test-Path -LiteralPath $f){ $b=[IO.File]::ReadAllBytes($f); $tx=$(if($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254){ [Text.Encoding]::Unicode.GetString($b) } else { [Text.Encoding]::UTF8.GetString($b) }); foreach($kk in @('Login','Server')){ $m=[regex]::Match($tx,'(?im)^\\s*' + $kk + '\\s*=\\s*(.+?)\\s*$'); if($m.Success){ $r[$kk]=$m.Groups[1].Value.Trim() } } }; return $r }",
 "$acc=LeggiCfg $DATI; $fonte='del terminale scelto'",
 "if((-not $acc['Login']) -or (-not $acc['Server'])){ $MAIN='C:\\Program Files\\BCM Markets MT5 Terminal'; foreach($o in @(Get-ChildItem -LiteralPath $baseT -Directory -ErrorAction SilentlyContinue)){ $of=Join-Path $o.FullName 'origin.txt'; if(Test-Path -LiteralPath $of){ $c0=((Get-Content -LiteralPath $of -Raw -Encoding Unicode) -replace '[\\r\\n\\0]','').Trim(); if($c0 -ieq $MAIN){ $acc=LeggiCfg $o.FullName; $fonte='copiato dal terminale principale' } } } }",
 "if((-not $acc['Login']) -or (-not $acc['Server'])){ Fermo 'non trovo Login e Server in nessun config\\common.ini: apri il terminale scelto, accedi al conto demo BCM con Salva password e rilancia.'; return }",
 "Write-Host ('Conto per il tester: ' + $acc['Login'] + ' su ' + $acc['Server'] + ' (' + $fonte + ').') -ForegroundColor Cyan",
 "$ss=Read-Host ('Password del conto demo ' + $acc['Login'] + ' (resta SOLO su questo PC: non viene scritta nello zip ne inviata; il file di configurazione temporaneo viene cancellato a fine corsa. Invio vuoto = provo con quella salvata nel terminale)') -AsSecureString; $pw=''; if($ss.Length -gt 0){ $pw=[Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($ss)) }",
]
src='\n'.join(L)
rep("MT5 BCM principale e APERTO","il terminale scelto (vedi riga sopra) e APERTO")
rep("('/compile:\"' + $mq5","($PF + '/compile:\"' + $mq5")
rep("('/config:\"' + $iniRun + '\"')","($PF + '/config:\"' + $iniRun + '\"')")
rep("MARCATORE_TESTER_GOLDENARTU_v1","MARCATORE_TESTER_GOLDENARTU_PORT_v1")
rep("nel terminale PRINCIPALE BCM","nel terminale PORTABLE (C:\\MT5_BCM_Tester2, altrimenti C:\\MT5_BCM_Opt; il principale puo restare aperto)")
rep("Corsa 4 'TICK' 240","Corsa 4 'TICK' 420")
src=src.replace("$L=@('[Tester]',","$L=@('[Common]',('Login=' + $acc['Login']),('Server=' + $acc['Server']),'[Tester]',")
src=src.replace("  Set-Content -LiteralPath $iniRun -Value ($L -join \"`r`n\") -Encoding Unicode","  if($pw){ $L=@($L[0..2]) + @('Password=' + $pw) + @($L[3..($L.Count-1)]) }\n  Set-Content -LiteralPath $iniRun -Value ($L -join \"`r`n\") -Encoding Unicode")
assert "Password=' + $pw" in src
src=src.replace("  Copy-Item -LiteralPath $iniRun -Destination $raccolta -Force\n}","  ($L | Where-Object { $_ -notlike 'Password=*' }) | Set-Content -LiteralPath (Join-Path $raccolta (Split-Path $iniRun -Leaf)) -Encoding Unicode; Remove-Item -LiteralPath $iniRun -Force -ErrorAction SilentlyContinue\n}")
assert "notlike 'Password=*'" in src
open('/home/user/GITHUB/backtest_pipeline/righe/TESTER_GOLDENARTU_PORT.ps1','w',encoding='utf-8',newline='\n').write(src)
print(len(src),hashlib.sha256(src.encode()).hexdigest().upper())
