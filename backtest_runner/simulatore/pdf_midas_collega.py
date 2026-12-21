from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
OUT='/home/user/GITHUB/report/MIDAS_MISURE_PER_LA_COLLEGA_2026-12-23.pdf'
ss=getSampleStyleSheet()
H1=ParagraphStyle('H1',parent=ss['Heading1'],fontSize=17,spaceAfter=6,textColor=colors.HexColor('#16324f'))
H2=ParagraphStyle('H2',parent=ss['Heading2'],fontSize=12.5,spaceBefore=10,spaceAfter=4,textColor=colors.HexColor('#16324f'))
B=ParagraphStyle('B',parent=ss['BodyText'],fontSize=9.6,leading=13.2,spaceAfter=4)
S=ParagraphStyle('S',parent=B,fontSize=8.2,leading=10.5,textColor=colors.HexColor('#444444'))
C=ParagraphStyle('C',parent=B,fontSize=8.3,leading=10.4,spaceAfter=0)
CH=ParagraphStyle('CH',parent=C,textColor=colors.white,fontName='Helvetica-Bold')
def P(t,st=B): return Paragraph(t,st)
def tab(rows,widths,head=True):
    data=[[P(str(c),CH if (head and i==0) else C) for c in r] for i,r in enumerate(rows)]
    t=Table(data,colWidths=widths,repeatRows=1)
    st=[('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#b8c2cc')),('VALIGN',(0,0),(-1,-1),'TOP'),
        ('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]
    if head: st.append(('BACKGROUND',(0,0),(-1,0),colors.HexColor('#16324f')))
    for i in range(1,len(rows)):
        if i%2==0: st.append(('BACKGROUND',(0,i),(-1,i),colors.HexColor('#f2f5f8')))
    t.setStyle(TableStyle(st)); return t
def footer(c,d):
    c.saveState(); c.setFont('Helvetica',7.5); c.setFillColor(colors.HexColor('#666666'))
    c.drawString(2*cm,1.1*cm,'Midas - misure sull\'oro, dicembre 2026. Analisi di verifica, non consulenza: nessuna indicazione su dimensioni o rischio.')
    c.drawRightString(A4[0]-2*cm,1.1*cm,'pag. %d'%d.page); c.restoreState()
doc=SimpleDocTemplate(OUT,pagesize=A4,leftMargin=2*cm,rightMargin=2*cm,topMargin=1.8*cm,bottomMargin=1.8*cm,title='Midas - cosa abbiamo misurato',author='')
W=A4[0]-4*cm
s=[]
s+= [P('Midas sull\'oro: cosa abbiamo misurato',H1),
P('Riepilogo per la collega che ci ha mandato i suoi parametri e le risposte sul codice. Scopo: capire se la strategia, tradotta in regole meccaniche, ha un vantaggio che si ripete fuori dalla finestra in cui il tuo backtest e stato fatto (11/02-17/12/2026). Tutti i numeri sono nostri, ottenuti in Python su dati storici; non sono il tuo bot e non sostituiscono un test sul tuo indicatore.'),
P('In sintesi',H2),
P('1) Con le regole da te descritte, sul nostro storico 2017-2026 il Profit Factor netto resta sotto 1 in tutti gli anni dal 2018 al 2024; solo nel 2025-26 si avvicina a 1. 2) Il tuo risultato (18 ingressi, PF 1,72) e un campione molto piccolo in una finestra con oro in rialzo: da solo non basta a dire che il vantaggio esiste. 3) Cambiare la definizione del ciclo non cambia il quadro (vedi sotto). 4) Non possiamo escludere che il tuo indicatore vero produca segnali diversi dalla nostra ricostruzione: per saperlo serve provare il tuo bot, o il tuo indicatore, nel tester.')]
s+= [P('1. Come abbiamo misurato',H2),
tab([['Voce','Scelta'],
['Dati','Oro (XAUUSD) a 1 minuto, 2017/2018 - novembre 2026; orologio del server convertito in UTC (ora legale USA inclusa)'],
['Periodi','IS (apprendimento) 2017/18-2022; OOS (verifica) 2023-24; HO (ultima finestra) 2025-26. Il 2025-26 e il periodo in cui l\'oro e salito di piu'],
['Costi','0,35 USD per oncia a giro (spread + commissione); prove di sensibilita a 0,20 e 0,70. Nessuno slippage'],
['Soglie decise prima','PF netto >= 1,25 in IS e >= 1,15 in OOS, almeno 200 operazioni, almeno meta degli anni in positivo, controllo con ingressi casuali (rango >= 95)'],
['Cosa e "lordo"','PF a costo zero: mostra se esiste un vantaggio prima dei costi'],
['Ciclo','Ricostruzione nostra (4 stocastici pesati meno SMA9), concorde col segno del ciclo vero nel 80-92% dei casi; NON e il tuo indicatore']],[3.3*cm,W-3.3*cm])]
s+= [P('2. Le versioni provate',H2),
P('Prima abbiamo tradotto le regole del corso/live (V4), poi le tue (V5 dai parametri, V6 dalle risposte sul codice). PF netto = dopo i costi; i numeri tra parentesi sono le operazioni.',B),
tab([['Versione e regole','PF netto IS','PF netto OOS','PF netto HO','Lordo IS / OOS / HO'],
['V4 - regole della live: flip SAR + Supertrend + medie 9/21/50 + trend M15/H1 + 3 cicli M1/M5/M15; finestre 09-12:30 e 14-17:30 IT','0,38','0,42','0,46','0,99 / 0,79 / 0,65'],
['V4 solo 14:30-19:00 IT, mar-gio (regola riportata da altri)','0,41 (55)','0,23 (16)','1,95 (10)','1,09 / 0,47 / 2,59'],
['V4 con candele Heikin Ashi','-','-','-','lordo IS 0,85-0,96 (nessuna cella supera la soglia)'],
['V4 solo 06:30-09:00 IT','0,34 (127)','0,79 (47)','1,05 (23)','1,09 / 1,64 / 1,69'],
['V4 solo 07:00-09:00 IT','0,35 (101)','0,70 (42)','0,77 (18)','1,12 / 1,42 / 1,16'],
['V4 con il ciclo VERO (solo M15/M5/M1, parte del periodo)','-','-','-','1,08 / 1,11 / 0,89 (76/43/23)'],
['V5 - tuoi parametri su M3, sessione 00-04 UTC (ciclo ricostruito)','0,77 (651)','0,54 (283)','1,08 (72)','1,04 / 0,74 / 1,40'],
['V6a - tue risposte sul codice (cicli M3+M15+H1, ciclo M3 girato <= 2 barre, pila EMA, EMA200 direzionale, SAR +-0,10, chiusura 16:00 NY)','0,81 (395)','0,55 (179)','0,86 (48)','1,08 / 0,75 / 1,14'],
['V6b come V6a con ciclo girato <= 3 barre','0,86 (502)','0,50 (217)','0,94 (55)','1,15 / 0,69 / 1,24'],
['V6c come V6a senza la pila EMA 9/21/50','0,80 (406)','0,55 (187)','0,78 (50)','1,07 / 0,76 / 1,04']],
[W*0.43,W*0.12,W*0.12,W*0.12,W*0.21]),
P('Nessuna versione supera le soglie. Il vantaggio lordo e vicino a 1 e i costi lo portano sotto 1: con stop di 1-3 USD il costo pesa circa il 13% del rischio per operazione.',S)]
s+= [P('3. La tua configurazione, nel dettaglio (V6a)',H2),
P('Per anno, PF netto (operazioni): 2017 1,15 (35) - 2018 0,71 (85) - 2019 0,98 (98) - 2020 0,75 (44) - 2021 0,69 (46) - 2022 0,70 (87) - 2023 0,41 (93) - 2024 0,73 (86) - 2025 0,87 (39) - 2026 0,80 (9). Un solo anno su dieci e sopra 1.'),
P('<b>Replica della tua finestra</b> (11/02-17/12/2026, escluso il 3 luglio): 8 operazioni, PF netto 0,70, a costo zero 1,05 (V6b, ciclo entro 3 barre: 11 operazioni, 0,97 netto / 1,34 lordo). Tu hai 18 ingressi con PF 1,72. Non riproduciamo ne il numero ne il PF: puo dipendere dal tuo ciclo reale, dai parametri sulle soglie di spread e stop (a noi non noti: abbiamo usato un tetto di 4 USD) e dai costi del tuo broker.'),
P('<b>Controllo con ingressi casuali</b> (stesso stato dei filtri, senza il flip del SAR): nel 2017-22 il flip batte il caso (PF 0,81 contro 0,67 mediano), nel 2023-24 no (0,55 contro 0,70). Quindi il segnale d\'ingresso non aggiunge un vantaggio stabile.')]
s+= [P('4. E se il tuo indicatore di ciclo fosse diverso?',H2),
P('Abbiamo ripetuto V6a cambiando solo il filtro dei cicli, e confrontato con un filtro casuale che lascia passare la stessa quota di segnali.'),
tab([['Filtro cicli','Operazioni IS / OOS','PF netto IS','PF netto OOS'],
['ricostruzione nostra','395 / 179','0,81','0,55'],
['nessun ciclo','1388 / 602','0,71','0,67'],
['solo stocastico veloce (5,3)','271 / 136','0,78','0,74'],
['solo stocastico lento (75,20)','39 / 11','0,75','1,01 (campione troppo piccolo)'],
['pendenza invece del segno','17 / 4','0,71','0,07 (campione troppo piccolo)'],
['filtro casuale, stessa quota (30 prove)','-','mediana 0,73 (max 0,93)','mediana 0,65 (max 0,98)']],[W*0.38,W*0.2,W*0.2,W*0.22]),
P('Lettura: senza ciclo o con un filtro scelto a caso i risultati sono simili. Il ciclo, almeno nelle definizioni che possiamo costruire, non e cio che decide l\'esito. Un indicatore molto diverso da uno stocastico composito resta non misurato.',S)]
s+= [P('5. Perche il tuo risultato puo essere diverso dal nostro',H2),
P('Elenco di cause possibili, non di certezze: (a) 18 operazioni sono poche: con un PF vero vicino a 1 si ottengono facilmente valori come 1,7 per caso; (b) la tua finestra (febbraio-dicembre 2026) e un periodo con oro in forte rialzo e poi inversione, favorevole alle strategie con entrate a favore del trend; (c) il tuo indicatore di ciclo e le soglie su spread/stop potrebbero selezionare segnali diversi dai nostri; (d) costi del tuo broker diversi dai nostri 0,35 USD; (e) se il tuo bot usa parametri ottimizzati diversi da quelli descritti nel manuale, il confronto con le regole "da manuale" non e omogeneo.')]
s+= [P('6. Limiti delle nostre misure',H2),
P('Ciclo ricostruito e non il tuo; nessuno slippage; dati a 1 minuto (non tick); soglie su spread e distanza dello stop non note; orologio del server ricostruito dalle regole dell\'ora legale; numero di prove fatte (circa 108 celle sul tema Midas): piu prove aumentano la probabilita di falsi positivi, quindi un eventuale risultato positivo andrebbe ricontrollato su dati nuovi. Le conclusioni valgono per l\'oro 2017-2026, non per altri strumenti.',B)]
s+= [KeepTogether([P('7. Per un confronto davvero fedele servirebbe',H2),
tab([['Cosa','Perche'],
['Il codice sorgente del bot (.mq5) e il file dei parametri usato nel backtest','Per replicare le regole alla lettera, comprese le soglie su spread e stop'],
['L\'elenco delle 18 operazioni (data/ora, direzione, prezzo di ingresso/uscita)','Per confrontarle una per una con quelle che troviamo noi'],
['Il nome esatto dell\'indicatore di ciclo (file) e i suoi parametri','Per usarlo nel tester al posto della nostra ricostruzione'],
['Il nome del server e l\'orario del Market Watch rispetto all\'ora italiana','Per allineare la sessione 00:00-04:00 UTC'],
['Un backtest sullo stesso bot con tick reali nel 2023-2025','E il periodo di verifica che oggi non abbiamo sul tuo indicatore']],[W*0.52,W*0.48]),
Spacer(1,6)]),
P('Resta a disposizione un test del tuo bot nel tester con il tuo indicatore su un periodo piu lungo: e l\'unico modo per sapere se il vantaggio e reale o dipende dalla finestra scelta.',B)]
doc.build(s,onFirstPage=footer,onLaterPages=footer)
print(OUT)
