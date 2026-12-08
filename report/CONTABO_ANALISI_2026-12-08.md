# CONTABO – analisi VPS per 4-6 terminali MT5 (sola lettura)

Data lettura: 08/12/2026 (ora di Roma). Prezzi indicati IVA inclusa salvo dove scritto "IVA esclusa", tariffa mensile per abbonamento di 24 mesi.
Nota di metodo: non ho effettuato accessi al pannello Contabo, quindi tutti i dati del tuo piano attuale sono NON TROVATO sul pannello. Non ho acquistato né cambiato nulla.

---

## 1. Il tuo piano attuale

- Nome esatto, prezzo, durata e data di rinnovo: **NON TROVATO** (serve lettura del pannello, che non ho aperto).
- Dalle tue misure: "Cloud VPS 20 SSD", 6 core, 12 GB RAM, 200 GB SSD, 6,30 € server + 15,50 € licenza Windows = 21,80 €/mese, contratto 6 mesi.
- Sul listino pubblico attuale **non compare più un piano chiamato "Cloud VPS 20"**. Il piano con le stesse specifiche è oggi **Cloud VPS 6**, a 7,06 € IVA inclusa senza Windows (fonte: https://contabo.com/en/vps/, letto 08/12/2026). Con Windows, lo stesso piano è a 29,35 € IVA inclusa (fonte: https://contabo.com/en/windows-servers-vps/, letto 08/12/2026).
- Quindi il tuo 21,80 € potrebbe essere un prezzo storico o una tariffa legacy. Va verificato nel pannello, nella sezione fatturazione.

---

## 2. Piani Cloud VPS (condivisi) – listino pubblico

Prezzi Linux da https://contabo.com/en/vps/ (letto 08/12/2026). Prezzi Windows da https://contabo.com/en/windows-servers-vps/ (letto 08/12/2026). IVA esclusa calcolata da me come IVA incl. / 1,22.

| Piano | vCPU | RAM | Disco | Porta | Snapshot | Linux €/mese IVA incl. | Windows €/mese IVA incl. | Windows €/mese IVA escl. | Terminali 3-4 | Terminali 6 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cloud VPS 4 | 4 | 8 GB | 100 GB SSD | 200 Mbit | 1 | 5,76 | 16,79 | 13,76 | No (RAM) | No |
| Cloud VPS 6 | 6 | 12 GB | 200 GB SSD / 100 NVMe | 300 Mbit | 2 | 7,06 | 29,35 | 24,06 | No (RAM, già al limite) | No |
| Cloud VPS 8 | 8 | 24 GB | 300 GB SSD / 150 NVMe | 600 Mbit | 3 | 12,70 | 49,65 | 40,70 | Sì, con margine limitato | No, borderline |
| Cloud VPS 12 | 12 | 48 GB | 400 GB SSD / 200 NVMe | 800 Mbit | 3 | 21,60 | 91,01 | 74,60 | Sì | Sì |
| Cloud VPS 16 | 16 | 64 GB | 500 GB SSD / 250 NVMe | 1 Gbit | 3 | 32,00 | 115,90 | 95,00 | Sì | Sì |
| Cloud VPS 18 | 18 | 96 GB | 600 GB SSD / 300 NVMe | 1 Gbit | 3 | 39,00 | 141,52 | 116,00 | Sì | Sì |

Costo Windows aggiuntivo (differenza IVA escl.): VPS 4 +9,04 €; VPS 6 +18,27 €; VPS 8 +30,29 €; VPS 12 +56,90 €; VPS 16 +68,77 €; VPS 18 +84,03 €. La licenza cresce con il piano.

Condizioni dal listino: contratto iniziale minimo 1 mese, rinnovi di pari durata; prezzo indicato per abbonamento 24 mesi; traffico in entrata illimitato, in uscita illimitato con fair use.

---

## 3. Piani Cloud VDS (core dedicati)

Prezzi da https://contabo.com/en/vps-dedicated/ (letto 08/12/2026, IVA escl. tra parentesi) e https://contabo.com/en/windows-licenses/ (letto 08/12/2026).

| Piano | Core dedicati | RAM | Disco NVMe | Porta | Linux €/mese IVA incl. (IVA escl.) | Windows €/mese IVA incl. (IVA escl.) | Costo Windows aggiuntivo (IVA escl.) | Terminali 3-4 | Terminali 6 |
|---|---|---|---|---|---|---|---|---|---|
| Cloud VDS S | 6 | 24 GB | 180 GB | 250 Mbit | 52,70 (43,20) | 113,70 (93,20) | +50,00 | Sì, con margine ridotto | No (RAM) |
| Cloud VDS M | 8 | 32 GB | 240 GB | 500 Mbit | 66,37 (54,40) | NON TROVATO | NON TROVATO | Sì | Sì, con margine ridotto |
| Cloud VDS L | 12 | 48 GB | 360 GB | 750 Mbit | 93,70 (76,80) | 207,77 (170,30) | +93,50 | Sì | Sì |
| Cloud VDS XL | 16 | 64 GB | 480 GB | 1 Gbit | 125,90 (103,20) | NON TROVATO | NON TROVATO | Sì | Sì |
| Cloud VDS XXL | 24 | 96 GB | 720 GB | 1 Gbit | 184,46 (151,20) | 245,46 (201,20) | +50,00 | Sì | Sì |

Anomalia da verificare: sulle pagine Windows, VDS S e XXL hanno un sovrapprezzo di 50 € IVA escl., mentre VDS L ne ha uno di 93,50 €. Non posso dire quale cifra sia quella che vale per te; va chiesta a Contabo per iscritto.

Il sito (https://contabo.com/en/vps-dedicated/) indica per il VDS "IVA esclusa per i primi 24 mesi" nella vista prezzi, mentre per il Cloud VPS indica "tasse incluse". Conviene confermare nel carrello.

---

## 4. Regola pratica sulla RAM (dai tuoi dati)

Regola richiesta: circa 2-3 GB per terminale MT5 + 3-4 GB per Windows + margine 30-40%.
- 4 terminali: (4 × 3) + 4 = 16 GB; con margine 35% circa 22 GB → **24 GB** è il minimo ragionevole.
- 6 terminali: (6 × 3) + 4 = 22 GB; con margine 35% circa 30 GB → **48 GB** è la soglia comoda.
- Dalla tua misura reale: un terminale fino a 3,4 GB, Chrome oltre 3 GB, RAM al 86% con 6 terminali su 12 GB. Il dato conferma che la RAM è il collo di bottiglia misurato.

Contraddizioni con i dati Contabo: nessuna sulla RAM. Contabo dichiara 99,9% di uptime sul VPS e 99,996% sulla homepage in lingua inglese (https://contabo.com/en-us/, letto come snippet di ricerca, data non verificata).

---

## 5. Opzioni (presentate senza consigli di acquisto)

**Opzione prudente: Cloud VPS 12 con Windows**
- 12 vCPU condivisi, 48 GB RAM, 400 GB SSD, 3 snapshot, 800 Mbit.
- 91,01 € IVA incl./mese (74,60 € IVA escl.) con Windows, tariffa 24 mesi.
- Pro: copre 6 terminali con margine; costo più basso a parità di RAM.
- Rischi: le vCPU sono condivise su hypervisor. Contabo non pubblica lo "steal time" (NON TROVATO). Il tuo "si impalla" potrebbe in parte dipendere dalla CPU condivisa: non posso stabilirlo senza dati.

**Opzione più potente: Cloud VDS L con Windows**
- 12 core dedicati AMD EPYC, 48 GB RAM, 360 GB NVMe, 750 Mbit.
- 207,77 € IVA incl./mese (170,30 € IVA escl.) con Windows, tariffa 24 mesi.
- Pro: core dedicati, CPU non condivisa, stessa RAM della prudente.
- Rischi: costo più che doppio rispetto alla prudente; sovrapprezzo Windows da confermare (vedi anomalia sopra). Se la priorità è la RAM, il VDS non aggiunge RAM rispetto al Cloud VPS 12.

Alternativa intermedia da verificare: Cloud VDS XL (64 GB, 16 core) con Linux a 125,90 € IVA incl.; il prezzo Windows non l'ho trovato.

---

## 6. Upgrade: procedura e rischi

Metodi (fonti: https://contabo.com/blog/upgrade-vps-with-contabo; https://help.contabo.com/support/solutions/articles/103000269722-can-i-change-my-virtual-private-server-vps-plan-; https://contabo.freshdesk.com/en/support/solutions/articles/103000311171-will-there-be-any-compensation-if-i-experience-disruptions-during-the-migration-):

- **Live Migration**: trasferisce l'ambiente, dati e impostazioni compresi. Tempo di fermo breve, costo di servizio. Contabo dichiara per le migrazioni pianificate "meno di 1 minuto" per VPS e "massimo 14 ore" per dedicati.
- **New Deployment**: elimina tutti i dati, crea un'istanza nuova con IP nuovo, gratuito. Va fatto solo con backup completo.
- Il limite di 48 ore che hai indicato **non l'ho trovato** nelle fonti Contabo: NON VERIFICATO.
- Per i VDS il cambio piano passa per email al supporto (fonte terziaria: https://www.temperstack.com/learn/contabo/upgrade-vps-resources/, marzo 2026).
- Per il cambio di regione: Live Migration a una tantum di 33 € (fonte: https://contabo.com/blog/transfer-contabo-vps-to-another-region); New Deployment gratuito con IP nuovo.
- Gli IP IPv4 aggiuntivi e tutti gli IPv6 vengono sostituiti con il cambio (fonte: https://docs.contabo.com/docs/products/Cloud-VPS-and-VDS/migration). Le licenze legate al numero di conto MT5 e il Guardian FTMO vanno ricontrollati (non verificato da Contabo, è un rischio operativo).

Procedura minima consigliata (senza ordini, solo da seguire quando decidi tu):
1. Backup completo delle cartelle MT5 (Terminal e MQL5), dei file dei conti e dei preset, con export esterno.
2. Screenshot delle licenze e dei numeri di conto, e nota degli IP attuali.
3. Scegli Live Migration per mantenere dati e IP dove possibile; New Deployment solo con backup verificato.
4. Pianifica in orario di basso carico e fuori dalle ore di chiusura dei mercati forex.
5. Dopo l'upgrade: avvia un terminale alla volta, verifica connessione al broker, conto, Guardian, EA attivi, allarmi; poi gli altri.
6. Solo dopo la verifica, ripristina i preset e riapri gli altri programmi.

---

## 7. Windows

- Licenza: **inclusa nel prezzo Windows, non acquistabile separatamente**. Non puoi portare una tua licenza su VPS/VDS: solo su dedicati (fonte: https://contabo.freshdesk.com/en/support/solutions/articles/103000270398-can-i-use-my-own-windows-license-on-my-contabo-server-).
- Versioni: Windows Server Standard 2025, 2022, 2019, 2016 (fonte: https://contabo.com/en/windows-servers-vps/).
- Sessioni RDP: due sessioni amministrative incluse; più utenti remoti richiedono RDS CAL, licenza separata, non quotata da Contabo (fonte: https://contabo.com/blog/windows-server-license-vps/).
- Windows 2025: installazione tramite cloud-init (fonte: https://contabo.com/blog/windows-server-2025-what-to-expect).

---

## 8. Regioni, backup, supporto, IP

- Regioni: 9 paesi, 11 location (fonte: https://contabo.com/en/vps/). Non ho trovato l'elenco preciso dei datacenter per città nelle pagine lette. Latenza verso i broker: NON TROVATO (la misurerai tu).
- Backup: snapshot inclusi in base al piano (1–3). Auto Backup è un add-on a pagamento: **prezzo NON TROVATO**. Tempo di ripristino: NON TROVATO.
- Supporto: telefono 365 giorni, 8–23 ora tedesca (snippet da https://www.contabo.com/en, data non verificata). Ticket e chat dal sito. Una fonte terziaria dice che non c'è chat live: contraddizione da verificare (https://learnwithhasan.com/self-hosting-hub/vps-providers/contabo-vps/).
- Uptime: 99,9% dichiarato sulle pagine VPS e VDS. Il valore 99,996% compare sulla homepage inglese e in recensioni terziarie: **non posso confermare quale sia la garanzia contrattuale** senza il testo SLA.
- Fermo del 19/10/2026 per patch: **NON TROVATO** nelle fonti lette. Status page: status.contabo.com (non letto).
- Più IP: IPv4 dedicato e IPv6 standard su ogni piano; IP aggiuntivi a pagamento, **prezzo NON TROVATO**.

---

## 9. Cosa NON ho potuto verificare

- Il tuo piano attuale, prezzo, scadenza e rinnovo (pannello non aperto).
- Prezzo Windows per Cloud VDS M e XL.
- Sovrapprezzo Windows VDS L (anomalia 93,50 € vs 50 €).
- Steal time, latenza verso i broker, garanzia SLA contrattuale.
- Durata reale del fermo in Live Migration (il 48 ore non è confermato).
- Prezzo di Auto Backup e IP aggiuntivi.
- Alternative a Contabo (non richieste per questa analisi).

---

## 10. Domande pronte per il supporto Contabo

**Italiano**
1. Qual è il prezzo mensile IVA inclusa e IVA esclusa per Cloud VPS 12 con Windows Server 2025, contratto 24 mesi? Mi confermate che il Windows è incluso?
2. Per Cloud VDS L con Windows Server, il sovrapprezzo è di 93,50 € IVA escl. o di 50 €? Qual è il prezzo definitivo?
3. Qual è il prezzo Windows per Cloud VDS M e Cloud VDS XL?
4. Quanto dura il fermo in Live Migration per un Cloud VPS e per un VDS? Ci sono documenti scritti con tempi garantiti?
5. Su un VPS con Live Migration, cambiano IP IPv4, IPv6 e le licenze Windows?
6. Qual è lo steal time medio dichiarato sul Cloud VPS? Contabo garantisce CPU dedicata?
7. Qual è la garanzia SLA contrattuale: 99,9% o 99,996%? Dove trovo il testo?
8. Esiste un fermo programmato o una patch prevista in dicembre 2026 o gennaio 2027?
9. Quanto costa un IP IPv4 aggiuntivo e in quale regione?
10. Quanto costa Auto Backup per il piano scelto e con quale frequenza?

**English**
1. What is the monthly price excl. and incl. VAT for Cloud VPS 12 with Windows Server 2025, 24-month term? Is the Windows license included?
2. For Cloud VDS L with Windows Server, is the Windows surcharge 93.50 EUR excl. VAT or 50 EUR? What is the final price?
3. What is the Windows price for Cloud VDS M and Cloud VDS XL?
4. How long is the downtime during Live Migration for a Cloud VPS and for a VDS? Do you provide written time commitments?
5. During a Live Migration, do IPv4, IPv6 and the Windows license change?
6. What is the average CPU steal time on Cloud VPS? Do you guarantee dedicated CPU?
7. What is the contractual SLA: 99.9% or 99.996%? Where is the SLA text?
8. Is any maintenance or patch planned for December 2026 or January 2027?
9. What does an additional IPv4 address cost, and in which region?
10. What does Auto Backup cost for the chosen plan, and how often does it run?

---

## 11. Fonti (letto 08/12/2026, salvo dove indicato)

- https://contabo.com/en/vps/ – Cloud VPS, prezzi Linux
- https://contabo.com/en/vps-dedicated/ – Cloud VDS, prezzi Linux
- https://contabo.com/en/windows-servers-vps/ – Windows VPS, prezzi Windows
- https://contabo.com/en/windows-licenses/ – Windows, prezzi Windows VDS
- https://contabo.com/blog/upgrade-vps-with-contabo – metodi upgrade (ricerca web, data non verificata)
- https://contabo.freshdesk.com/en/support/solutions/articles/103000311171-will-there-be-any-compensation-if-i-experience-disruptions-during-the-migration- – tempi di migrazione (ricerca web, data non verificata)
- https://contabo.freshdesk.com/en/support/solutions/articles/103000270398-can-i-use-my-own-windows-license-on-my-contabo-server- – licenza Windows (ricerca web)
- https://contabo.com/blog/windows-server-license-vps/ – RDS CAL (ricerca web)
- https://contabo.com/blog/transfer-contabo-vps-to-another-region – cambio regione 33 € (ricerca web)
- https://docs.contabo.com/docs/products/Cloud-VPS-and-VDS/migration – IP dopo migrazione (ricerca web)
- https://www.temperstack.com/learn/contabo/upgrade-vps-resources/ – fonte terziaria, marzo 2026
- https://learnwithhasan.com/self-hosting-hub/vps-providers/contabo-vps/ – fonte terziaria, aprile 2026
- https://contabo.com/en-us/ – uptime 99,996% (snippet di ricerca)

Il file è stato preparato nella mia area di lavoro. Non l'ho potuto scrivere direttamente in C:\Users\Master\Desktop\ABTG_RISULTATI\ perché questa sessione non è collegata al tuo PC.
