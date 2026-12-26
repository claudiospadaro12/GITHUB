# -*- coding: utf-8 -*-
"""PDF: risposte alle 6 domande sul Gold Bundle (GoldenArtu v1.03 + EmilyXau) per conto con muro 10% e senza DD giornaliero."""
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
ST='/tmp/claude-0/s/543974571352/scratchpad/artu_stats.csv'
OUT='/home/user/GITHUB/report/RISPOSTE_GOLD_BUNDLE_ARTU_EMILYXAU_2026-12-26.pdf'
a=pd.read_csv(ST)
ss=getSampleStyleSheet()
H1=ParagraphStyle('h1',parent=ss['Title'],fontSize=17,spaceAfter=4)
H2=ParagraphStyle('h2',parent=ss['Heading2'],fontSize=12,spaceBefore=9,spaceAfter=3,textColor=colors.HexColor('#1f3a5f'))
P=ParagraphStyle('p',parent=ss['Normal'],fontSize=9.2,leading=12.2)
S=ParagraphStyle('s',parent=P,fontSize=8,leading=10.2,textColor=colors.HexColor('#444444'))
BOX=ParagraphStyle('b',parent=P,backColor=colors.HexColor('#fff4d6'),borderPadding=5,spaceBefore=4,spaceAfter=6)
def T(rows,cw,hdr=1,fs=8):
    t=Table(rows,colWidths=cw,repeatRows=hdr)
    t.setStyle(TableStyle([('FONTSIZE',(0,0),(-1,-1),fs),('GRID',(0,0),(-1,-1),0.3,colors.grey),
        ('BACKGROUND',(0,0),(-1,hdr-1),colors.HexColor('#dfe7f2')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2)])); return t
def g(w,sc,r,col):
    x=a[(a.finestra==w)&(a.scenario==sc)&(a['rischio%']==r)].iloc[0]; return x[col]
st=[]
st+= [Paragraph('Risposte alle domande sul Gold Bundle',H1),
 Paragraph('GoldenArtu v1.03 ed EmilyXau su un conto funded con muro del 10% totale e senza drawdown giornaliero - 26/12/2026',S),Spacer(1,6),
 Paragraph('<b>Premessa da correggere.</b> Il documento dice che GoldenArtu ed EmilyXau sono gli unici due set oro che reggono sia lo slippage reale sia i regimi ostili. '
  'Dalle nostre misure vale solo per GoldenArtu, e con un limite (vedi risposta 6). <b>EmilyXau nei regimi ostili va bene, ma con lo slippage reale perde il vantaggio.</b>',BOX)]
# 1
st+= [Paragraph('1. Drawdown massimo storico, peggior giorno e peggior mese',H2)]
st+= [Paragraph('<b>EmilyXau</b> (tester, 1 minuto, conto 80.000, lotto fisso; DD = picco-minimo dell\'equity; senza slippage reale):',P)]
st+= [T([['Profilo','Lotto','DD 2013-15 (oro in calo)','DD 2020-26 (rialzo)','Peggior giorno chiuso 2013-15 / 2020-26'],
  ['PROP','0,10','1,19%','2,18%','non misurato'],['MEDIO','0,20','2,38%','4,36%','non misurato'],['ALTO','0,34','4,05%','7,41%','-3,99% / -3,19%']],[2.3*cm,1.6*cm,4*cm,3.6*cm,5.6*cm]),
  Paragraph('Il peggior <b>mese</b> di EmilyXau non e mai stato calcolato (servono i report del tester a livello di operazione, che non ho piu in mano). Un limite superiore: la perdita di un mese non puo superare il DD massimo, quindi nel 2020-26 e al piu 2,18% (PROP), 4,36% (MEDIO), 7,41% (ALTO).',S)]
st+= [Spacer(1,5),Paragraph('<b>GoldenArtu</b> (replica Python a 1 minuto, 342 operazioni dal 2004; perdita in % di 80.000, rischio fisso per operazione, minimo flottante del giorno; peggior mese su mesi di calendario):',P)]
rows=[['Finestra','Slippage','Rischio','PF','Peggior mese','Peggior giorno','DD sui chiusi']]
for w in ['2020-2026 (rialzo)','2013-2015 (ribasso)','2024-09..2026-11']:
    for sc in ['A senza','B medio']:
        for r in (0.5,0.9,1.0):
            if sc=='A senza' and r!=0.9: continue
            rows.append([w,sc.split()[1] if sc!='A senza' else 'nessuno',f'{r}%'.replace('.',','),f"{g(w,sc,r,'PF'):.2f}".replace('.',','),
              f"{g(w,sc,r,'peggior_mese%'):.2f}%".replace('.',','),f"{g(w,sc,r,'peggior_giorno%'):.2f}%".replace('.',','),f"{g(w,sc,r,'DD_chiuso%'):.2f}%".replace('.',',')])
st+= [T(rows,[4.2*cm,2*cm,1.8*cm,1.4*cm,2.6*cm,2.8*cm,2.6*cm])]
st+= [Paragraph('Slippage "medio" = 1,95 USD/oncia in ingresso e 0,32 in uscita sugli stop, misurati sulla challenge reale. Lo applico uguale a tutti gli anni: nel 2013-15 (oro intorno a 1.200) e piu duro di quanto sarebbe realmente. Il peggior giorno e flottante (minimo dentro la giornata).',S)]
# 2
st+= [Paragraph('2. Con che rischio e misurato il drawdown',H2),
 Paragraph('<b>EmilyXau</b>: lotto <b>fisso</b> (0,10 / 0,20 / 0,34 su 80.000), non un rischio % per trade; il lotto non cambia col saldo. <b>GoldenArtu</b>: rischio % sul saldo, provato a 0,5% e 0,9% (la tabella sopra riporta anche 1,0%, scalato in modo lineare). '
  'Per riportare i numeri al vostro 1% per trade: Artu scala linearmente (stesse operazioni, perdite proporzionali); Emily si porta al vostro rischio solo scalando il lotto, e con lotto fisso il suo "1%" dipende dal prezzo dell\'oro.',P)]
# 3
st+= [Paragraph('3. Frequenza di GoldenArtu',H2),
 Paragraph('Circa <b>1,2-1,3 operazioni al mese</b> (342 in 23 anni; 99 nel 2020-26; 30 a tick in 27 mesi del tester, cioe circa 1,1 al mese). Ricavo con rischio 0,9%: circa 2% l\'anno senza slippage, circa 1,2% con slippage medio nel 2020-26. '
  '<b>Da solo e troppo lento per recuperare capitale</b> o per un obiettivo: serve in coppia. EmilyXau fa circa 10-11 operazioni al mese (892 in 79 mesi nel 2020-26; 199 in 19 mesi a tick).',P)]
# 4
st+= [Paragraph('4. Correlazione GoldenArtu - EmilyXau',H2),
 T([['Finestra','Frequenza','Correlazione','Intervallo 90%','Osservazioni'],
  ['2020-26 (tester)','mensile','-0,07','-0,29 / 0,15','79 mesi'],['2020-26 (tester)','settimanale','0,01','-0,09 / 0,12','344 settimane'],
  ['2025-26 a tick','mensile','0,07','-0,40 / 0,51','19 mesi (poco campione)'],['2025-26 a tick','settimanale','0,12','-0,09 / 0,33','83 settimane']],[3.4*cm,2.6*cm,2.4*cm,3.2*cm,5.2*cm]),
 Paragraph('Sui profitti chiusi le due sono <b>scorrelate</b> (a differenza di Zoe e Goldichi, 0,44-0,49). Questo non toglie il rischio comune: sono entrambe oro, e un movimento improvviso li colpisce nello stesso giorno. La correlazione dei profitti chiusi non misura la coincidenza dei minimi flottanti; per EmilyXau non ho il flottante.',S)]
# 5
st+= [Paragraph('5. Guardiano',H2),
 Paragraph('Il nostro guardiano <b>non frena in modo graduale</b>: ha soglie fisse e, quando scatta, chiude tutto e blocca il giorno (lockdown). Oggi e impostato a 4,7% giornaliero e 9,5% totale. Per un muro del 10% senza limite giornaliero si puo mettere la soglia totale piu bassa (ad esempio 7%), ma resta una soglia unica: non esiste un taglio dell\'aggressivita tra il 6 e il 7%. '
  'GoldenArtu e GoldenZoe non leggono il guardiano, e i set UBS (EmilyXau) non possono leggerlo: vale solo il lockdown. Il "frenare prima" si ottiene a mano, passando a un profilo con lotti piu piccoli. '
  'Nei test a 1 Step il guardiano a 2,8% non e mai scattato nelle combinazioni ammesse: protegge dal giorno-disastro, non dal logoramento.',P)]
# 6
st+= [Paragraph('6. Slippage reale dell\'oro (circa 2 USD/oncia)',H2),
 Paragraph('Il PF 4,29 a tick di EmilyXau e <b>al netto dei soli costi del tester</b> (circa 0,5 USD/oncia di slippage di ingresso gia simulato), non dei circa 2 reali. Rielaborando le operazioni con lo slippage misurato:',P),
 T([['Set','PF tester','PF slippage medio','PF stress (p90)','Verdetto'],
  ['EmilyXau MEDIO (1 minuto, 2013-26)','2,71','0,58','0,16','degrada: il guadagno per operazione e simile allo slippage'],
  ['GoldenArtu (report tester a tick)','2,24','1,94','1,63','sensibile, regge']],[5.2*cm,2*cm,3*cm,2.6*cm,5*cm]),
 Spacer(1,3),
 Paragraph('<b>Il limite di GoldenArtu.</b> Il PF 1,94 vale sui 27 mesi 2024-26 (stop piu larghi, oro volatile). Nella replica 2004-2026 con lo stesso slippage in dollari: PF 2,03 senza slippage, <b>1,51</b> col medio, 1,06 nello stress nel 2020-26; nel 2013-15 (oro in calo e stop piu corti) <b>1,11</b> col medio e 0,65 nello stress. '
  'Con gli stop corti lo slippage fisso in dollari pesa di piu; lo slippage a prezzi bassi non e mai stato misurato (potrebbe essere minore), quindi e un caso sfavorevole, non una stima.',P)]
# conclusione
st+= [Paragraph('Il numero chiave: peggior mese combinato Artu + Emily',H2),
 Paragraph('Limite superiore prudente (somma del peggior mese di GoldenArtu all\'1% e del DD massimo di EmilyXau, senza slippage su Emily; la correlazione bassa lo rende quasi sicuramente piu alto del reale):',P),
 T([['Emily','DD max Emily 2020-26','Artu 1,0% peggior mese (medio)','Somma (limite superiore)','Lettura sulle soglie del documento'],
  ['PROP 0,10','2,18%','2,17%','4,4%','sotto il 5-6%: margine ampio'],
  ['MEDIO 0,20','4,36%','2,17%','6,5%','tra 6 e 8%: guardiano che frena presto'],
  ['ALTO 0,34','7,41%','2,17%','9,6%','vicino al 10%: non adatto']],[2.2*cm,3.2*cm,4*cm,3.2*cm,5.2*cm]),
 Paragraph('Se si applica lo slippage reale a EmilyXau il suo DD sale molto (nello scenario stress oltre il 30% dei chiusi su ogni profilo): <b>i numeri della tabella per Emily sono quindi ottimistici</b>. Con lo slippage reale l\'ipotesi "set oro Emily + Artu" non e supportata dai nostri dati; resta valida come coppia solo se lo slippage e piu basso del misurato.',BOX),
 Paragraph('<b>Alternative.</b> Nell\'oro, con slippage e regimi insieme, i nostri dati non mostrano un altro set che regga pienamente entrambi: GoldenZoe H4 resta sopra 1,15 nello stress ma nei regimi ostili e 0,90; GinoLeo Pro/Rush scendono sotto 1 nello stress. Le gambe che reggono lo slippage sono non-oro (DowCla, NasLory, ScalpTommy, gli Tesla).',P),
 Paragraph('<b>Limiti.</b> Replica a 1 minuto (non tick) per Artu su 23 anni; EmilyXau: report del tester fino al 2026-11, senza serie mensile in questo momento; slippage da 8-10 esecuzioni reali, tutte nel 2025-26; costanti in dollari; nessun flottante per Emily. Nessun consiglio su taglie o scelta del conto: decide Claudio.',S)]
SimpleDocTemplate(OUT,pagesize=A4,leftMargin=1.6*cm,rightMargin=1.6*cm,topMargin=1.4*cm,bottomMargin=1.4*cm,title='Risposte Gold Bundle').build(st)
print(OUT)
