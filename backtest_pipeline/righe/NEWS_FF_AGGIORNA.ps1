# MARCATORE_NEWS_FF_AGGIORNA_v1
# Scarica il calendario ForexFactory (feed JSON settimanale: scorsa, corrente, prossima), tiene le notizie ad alto e medio impatto e scrive
# Common\Files\abtg_news_ff_utc.csv (Data Ora;Impatto;Valuta;Titolo, orari in UTC) per il filtro news degli EA (ABTG_NewsFilter.mqh).
# NON tocca terminali, EA, ordini o conti. Unico file scritto fuori dalla cartella Common di MT5: il report in Desktop\ABTG_RISULTATI e (se lo accetti) l'attivita pianificata.
# Il file vecchio resta se il download fallisce o da' troppo poche notizie. Nome diverso da abtg_news.csv di proposito: quello e usato da altri EA con un altro fuso orario.
param([switch]$Silenzioso)
$ErrorActionPreference='Continue'
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$common=Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files'
New-Item -ItemType Directory -Force -Path $common | Out-Null
$dest=Join-Path $common 'abtg_news_ff_utc.csv'
$feeds=@('https://nfs.faireconomy.media/ff_calendar_thisweek.json','https://nfs.faireconomy.media/ff_calendar_nextweek.json','https://nfs.faireconomy.media/ff_calendar_lastweek.json')
$new=New-Object System.Collections.Generic.List[object]; $esiti=New-Object System.Collections.Generic.List[string]
foreach($u in $feeds){
  $ok=$false
  for($try=1;$try -le 3 -and -not $ok;$try++){
    try{
      $r=Invoke-WebRequest -Uri $u -UseBasicParsing -TimeoutSec 30 -Headers @{ 'User-Agent'='Mozilla/5.0 (ABTG calendar updater)' }
      $js=$r.Content | ConvertFrom-Json
      $n0=$new.Count
      foreach($it in @($js)){
        if(-not $it.date){ continue }
        $imp=([string]$it.impact).Trim(); if($imp -notin @('High','Medium')){ continue }
        $c=([string]$it.country).Trim().ToUpperInvariant(); if($c.Length -ne 3){ continue }
        $utc=$null
        if($it.date -is [datetime]){ $utc=$it.date.ToUniversalTime() } else { try{ $utc=[DateTimeOffset]::Parse([string]$it.date,[Globalization.CultureInfo]::InvariantCulture).UtcDateTime }catch{ continue } }
        $t=([string]$it.title).Replace(';',',').Replace("`r",' ').Replace("`n",' ').Trim()
        $new.Add([pscustomobject]@{Utc=$utc;Imp=$imp;Ccy=$c;Title=$t})
      }
      $esiti.Add(($u.Split('/')[-1]) + ': ok, ' + ($new.Count-$n0) + ' notizie High/Medium'); $ok=$true
    } catch { if($try -eq 3){ $esiti.Add(($u.Split('/')[-1]) + ': ERRORE ' + $_.Exception.Message) } else { Start-Sleep -Seconds (3*$try) } }
  }
  Start-Sleep -Seconds 2
}
# righe gia nel file (ultimi 60 giorni) per non perdere lo storico recente
$old=New-Object System.Collections.Generic.List[object]
if(Test-Path -LiteralPath $dest){
  foreach($ln in @(Get-Content -LiteralPath $dest -Encoding Default | Select-Object -Skip 1)){
    $p=$ln -split ';',4; if($p.Count -lt 4){ continue }
    $d=[datetime]::MinValue; if(-not [datetime]::TryParseExact($p[0],'yyyy.MM.dd HH:mm',[Globalization.CultureInfo]::InvariantCulture,[Globalization.DateTimeStyles]::AssumeUniversal -bor [Globalization.DateTimeStyles]::AdjustToUniversal,[ref]$d)){ continue }
    if($d -lt (Get-Date).ToUniversalTime().AddDays(-60)){ continue }
    $old.Add([pscustomobject]@{Utc=$d;Imp=$p[1];Ccy=$p[2];Title=$p[3]})
  }
}
$tutti=(@($new.ToArray()) + @($old.ToArray())) | Sort-Object Utc,Ccy,Title
$visti=@{}; $righe=New-Object System.Collections.Generic.List[string]
foreach($e in $tutti){ $k=$e.Utc.ToString('yyyyMMddHHmm') + '|' + $e.Ccy + '|' + $e.Title; if($visti.ContainsKey($k)){ continue }; $visti[$k]=1
  $righe.Add($e.Utc.ToString('yyyy.MM.dd HH:mm',[Globalization.CultureInfo]::InvariantCulture) + ';' + $e.Imp + ';' + $e.Ccy + ';' + $e.Title) }
$scritto=$false; $nota=''
if($new.Count -lt 20){ $nota='NON sovrascritto: il download ha dato solo ' + $new.Count + ' notizie (servono almeno 20). Resta il file precedente.' }
else{
  $tmp=$dest + '.tmp'
  [IO.File]::WriteAllText($tmp,(('Data Ora;Impatto;Valuta;Titolo' + "`r`n") + ($righe -join "`r`n") + "`r`n"),[Text.Encoding]::GetEncoding(1252))
  Move-Item -LiteralPath $tmp -Destination $dest -Force; $scritto=$true; $nota='Scritto ' + $righe.Count + ' righe in ' + $dest
}
$od=Join-Path ([Environment]::GetFolderPath('Desktop')) 'ABTG_RISULTATI'; New-Item -ItemType Directory -Force -Path $od | Out-Null
$rep=Join-Path $od ('NEWS_FF_' + (Get-Date).ToString('yyyyMMdd_HHmm') + '.txt')
$L=New-Object System.Collections.Generic.List[string]
$L.Add('NEWS_FF_AGGIORNA ' + (Get-Date).ToString('yyyy-MM-dd HH:mm:ss') + ' (ora del PC) | UTC ' + (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm'))
$esiti | ForEach-Object { $L.Add($_) }; $L.Add($nota)
if(Test-Path -LiteralPath $dest){ $fi=Get-Item -LiteralPath $dest; $L.Add('File: ' + $fi.FullName + ' | ' + $fi.Length + ' byte | modificato ' + $fi.LastWriteTime.ToString('yyyy-MM-dd HH:mm')) }
$fut=@($tutti | Where-Object { $_.Utc -gt (Get-Date).ToUniversalTime() -and $_.Imp -eq 'High' } | Select-Object -First 15)
$L.Add('Prossime notizie High (UTC | server BCM [GMT+1] | server FTMO [GMT+2, +3 con ora legale USA]):')
foreach($e in $fut){ $u=$e.Utc; $us=($u.Month -ge 4 -and $u.Month -le 10) -or ($u.Month -eq 3 -and $u.Day -ge 8) -or ($u.Month -eq 11 -and $u.Day -le 1); $ftmo=$u.AddHours($(if($us){3}else{2}))
  $L.Add(('  ' + $u.ToString('MM-dd HH:mm') + ' | ' + $u.AddHours(1).ToString('HH:mm') + ' | ' + $ftmo.ToString('HH:mm') + ' | ' + $e.Ccy + ' ' + $e.Title)) }
$L.Add('(la colonna FTMO e approssimata nei giorni di cambio ora; l EA converte con la regola esatta)')
[IO.File]::WriteAllLines($rep,$L,[Text.Encoding]::UTF8)
Write-Host ($L -join "`r`n") -ForegroundColor $(if($scritto){'Green'}else{'Yellow'})
if(-not $Silenzioso){
  $ps=Join-Path $env:LOCALAPPDATA 'ABTG\NEWS_FF_AGGIORNA.ps1'
  if(-not (Get-ScheduledTask -TaskName 'ABTG_NEWS_FF' -ErrorAction SilentlyContinue)){
    $r=Read-Host 'Registro l aggiornamento automatico ogni 6 ore (attivita pianificata ABTG_NEWS_FF, solo mentre sei collegato)? (s/n)'
    if($r -eq 's' -and $PSCommandPath){ try{
      New-Item -ItemType Directory -Force -Path (Split-Path $ps) | Out-Null; Copy-Item -LiteralPath $PSCommandPath -Destination $ps -Force
      $a=New-ScheduledTaskAction -Execute 'powershell.exe' -Argument ('-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "' + $ps + '" -Silenzioso')
      $tr=New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(5) -RepetitionInterval (New-TimeSpan -Hours 6) -RepetitionDuration (New-TimeSpan -Days 3650)
      $pr=New-ScheduledTaskPrincipal -UserId ($env:USERDOMAIN + '\' + $env:USERNAME) -LogonType Interactive
      $se=New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
      Register-ScheduledTask -TaskName 'ABTG_NEWS_FF' -Action $a -Trigger $tr -Principal $pr -Settings $se -Force | Out-Null
      Write-Host ('Attivita pianificata ABTG_NEWS_FF registrata (ogni 6 ore). Script locale: ' + $ps) -ForegroundColor Green
    } catch { Write-Host ('Non sono riuscito a registrare l attivita: ' + $_.Exception.Message) -ForegroundColor Red } }
  } else { Write-Host 'Attivita pianificata ABTG_NEWS_FF gia presente.' -ForegroundColor Cyan }
  Write-Host '##########  FILE DA ALLEGARE ALLA CHAT (report del calendario)  ##########' -ForegroundColor Black -BackgroundColor Yellow
  Write-Host $rep -ForegroundColor Black -BackgroundColor Yellow
  try { Start-Process explorer.exe -ArgumentList ('/select,"' + $rep + '"') } catch { }
}
