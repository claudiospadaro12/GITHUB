import hashlib,sys
src=open('/home/user/GITHUB/backtest_pipeline/righe/TESTER_GOLDENARTU.ps1',encoding='utf-8').read()
def rep(a,b,n=1):
    global src
    assert src.count(a)==n,(a,src.count(a)); src=src.replace(a,b)
rep("$INST='C:\\Program Files\\BCM Markets MT5 Terminal'","$INST='C:\\MT5_BCM_Tester2'")
L=src.split('\n'); i=[k for k,l in enumerate(L) if l.startswith('$DATI=$null;')][0]
L[i:i+3]=["$DATI=$INST; $baseT=Join-Path $env:APPDATA 'MetaQuotes\\Terminal'",
 "if(-not (Test-Path -LiteralPath (Join-Path $DATI 'MQL5'))){ Fermo ('non trovo la cartella MQL5 in ' + $DATI + ': non sembra un MT5 portable.'); return }",
 "$bs=Join-Path $DATI 'bases'; if(Test-Path -LiteralPath $bs){ Write-Host ('Server/storici presenti in ' + $bs + ': ' + ((Get-ChildItem -LiteralPath $bs -Directory | ForEach-Object { $_.Name }) -join ', ')) -ForegroundColor Cyan } else { Write-Host ('ATTENZIONE: nessuna cartella bases in ' + $DATI + ': il terminale potrebbe non avere mai scaricato storici.') -ForegroundColor Yellow }"]
src='\n'.join(L)
rep("MT5 BCM principale e APERTO","MT5 portable C:\\MT5_BCM_Tester2 e APERTO")
rep("('/compile:\"' + $mq5","('/portable /compile:\"' + $mq5")
rep("('/config:\"' + $iniRun + '\"')","('/portable /config:\"' + $iniRun + '\"')")
rep("MARCATORE_TESTER_GOLDENARTU_v1","MARCATORE_TESTER_GOLDENARTU_PORT_v1")
rep("nel terminale PRINCIPALE BCM","nel terminale PORTABLE C:\\MT5_BCM_Tester2 (il principale puo restare aperto con l'ottimizzazione)")
rep("Corsa 4 'TICK' 240","Corsa 4 'TICK' 420")
open('/home/user/GITHUB/backtest_pipeline/righe/TESTER_GOLDENARTU_PORT.ps1','w',encoding='utf-8',newline='\n').write(src)
print(len(src),hashlib.sha256(src.encode()).hexdigest().upper())
