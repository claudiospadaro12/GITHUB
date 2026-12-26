from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
OUT='/home/user/GITHUB/report/STIMA_TEMPI_FLOTTA_PER_MASSIMO_2026-12-27.pdf'
ss=getSampleStyleSheet(); B=ss['BodyText']; B.fontSize=9.5; B.leading=13
H1=ParagraphStyle('h1',parent=ss['Title'],fontSize=17,spaceAfter=4); H2=ParagraphStyle('h2',parent=ss['Heading2'],fontSize=12,textColor=colors.HexColor('#8a6d1a'),spaceBefore=10,spaceAfter=4)
S=ParagraphStyle('s',parent=B,fontSize=8.5,leading=11,textColor=colors.HexColor('#444444'))
def tab(data,cw,hl=None):
    t=Table(data,colWidths=cw,repeatRows=1)
    st=[('BACKGROUND',(0,0),(-1,0),colors.HexColor('#8a6d1a')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('FONTSIZE',(0,0),(-1,-1),8.5),('GRID',(0,0),(-1,-1),0.3,colors.HexColor('#bbbbbb')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f6f2e6')]),('VALIGN',(0,0),(-1,-1),'MIDDLE')]
    t.setStyle(TableStyle(st)); return t
P=lambda x,s=B:Paragraph(x,s)
doc=SimpleDocTemplate(OUT,pagesize=A4,leftMargin=1.8*cm,rightMargin=1.8*cm,topMargin=1.6*cm,bottomMargin=1.6*cm,title='Stima dei tempi: coppia e flotta',author='Claudio')
E=[]
E.append(P('Quanto tempo serve per superare una challenge a due fasi',H1))
E.append(P('Stima con le operazioni vere dei nostri EA - 27/12/2026',S)); E.append(Spacer(1,6))
E.append(P('1. Cosa misura questa stima',H2))
E.append(P('Si parte da una challenge su 80.000 con due fasi: <b>+10%</b> e poi <b>+5%</b>, minimo 4 giorni con operazioni per fase, perdita totale massima 10% e perdita giornaliera massima 5%. Come prudenza una partenza si considera fallita se tocca -9,5% totale o -4,7% in un giorno (le soglie del nostro guardiano). Le serie sono le operazioni dei test (tester a 1 minuto e a tick), con tre livelli di slippage: <b>A</b> nessuno (come il tester), <b>B</b> medio, misurato sui fill reali di un conto in corso, <b>C</b> stress (circa il doppio). I tempi sono in giorni di calendario, mediane delle partenze mensili.'))
E.append(P('2. Prima domanda: bastano GoldenArtu + EmilyXau?',H2))
E.append(P('Un documento ricevuto indicava 3-6 mesi per superare la challenge con questa coppia, a un rendimento annuo di +8/+12/+18%. L\'aritmetica non torna: per +15% totale servono circa 22, 15 e 10 mesi a quei rendimenti. Con le operazioni vere (rischio fisso su 80.000, partenze mensili 2020-26, 65 partenze):'))
E.append(tab([['Emily','Slippage','Rend. annuo','Complete','Fallite','Fase 1 (gg)','Due fasi (gg)'],
 ['PROP','A nessuno','+4,2%','41/65','0','890','1.364'],['PROP','meta di B','+2,0%','0/65','0','1.904 (32/65)','-'],['PROP','B medio','-0,2%','0/65','0','mai raggiunta','-'],['PROP','C stress','-5,4%','0/65','52','-','-'],
 ['MEDIO','A','+6,1%','62/65','0','609','947'],['MEDIO','B medio','-1,7%','0/65','41','-','-']],[2*cm,2.4*cm,2.3*cm,2*cm,1.6*cm,3*cm,3*cm]))
E.append(Spacer(1,4)); E.append(P('Lettura: anche senza slippage la coppia impiega circa 3,7 anni; con lo slippage medio misurato il profilo PROP non arriva mai al +10% e il profilo MEDIO fallisce nel 63% delle partenze. Il guadagno di EmilyXau per operazione e dello stesso ordine dello slippage dell\'oro: e questo il punto debole, non il numero di operazioni.'))
E.append(PageBreak())
E.append(P('3. Seconda domanda: la flotta come e caricata',H2))
E.append(P('12 gambe con le serie giornaliere (equity al minuto): GoldenZoe, GoldenArtu, GoldenEmily, YenZoe, DowCla, StefyGold, NasLory, LoryDaq, ScalpTommy, DowMax, JackTsla, ArtuTsla, con i lotti attualmente impostati. Mancano GoldichiClau e ClauBigben (nessuna serie a tick); alcuni profili sono assunti.'))
E.append(P('<b>Finestra con indici e oro in rialzo (ott 2024 - ott 2026, 13 partenze):</b>'))
E.append(tab([['Slippage','Complete','Fallite','Fase 1 (gg)','Due fasi (gg)'],['A nessuno','13/13','0','37','73'],['B medio','13/13','0','62','108'],['C stress','12/13','1','111','158']],[3*cm,3*cm,2.5*cm,3.5*cm,4*cm]))
E.append(Spacer(1,6)); E.append(P('<b>Finestra in calo (ott 2021 - dic 2022, 6 partenze, senza LoryDaq e NasLory che li\' non hanno serie):</b>'))
C8=ParagraphStyle('c8',parent=B,fontSize=8.5,leading=10.5)
E.append(tab([[P(x,C8) for x in r] for r in [['Slippage','Complete (regola prudente)','Complete se il guardiano chiude e prosegue','Note'],['A nessuno','2/6','6/6 in 139 gg','le 4 fallite sono lo stesso giorno (06/04/2022): minimo flottante -4,9% con chiusura -3,5%'],['B medio','0/6','0/6','la flotta non arriva al +10%'],['C stress','0/6','0/6','-']]],[2.4*cm,3.4*cm,4*cm,7*cm]))
E.append(Spacer(1,6))
E.append(P('Lettura: nel rialzo la flotta passa le due fasi in 2,5-5 mesi con tutti gli scenari di slippage; nel calo con slippage medio non passa. Il vantaggio rispetto alla coppia viene dalla diversificazione (oro, indici USA, Dow, USDJPY, Tesla) e dal numero di operazioni, non da un\'unica gamba. <b>Il risultato dipende dal regime del mercato piu che dal numero di EA</b>: i tempi corti valgono per finestre favorevoli.'))
E.append(P('4. Limiti da tenere presenti',H2))
for t in ['Una finestra in rialzo con soli 13 inizi (sovrapposti) e una in calo con 6: campione piccolo.','Serie delle gambe con profitti chiusi e minimi al minuto; lotti scalati in modo lineare (il lotto reale scala col prezzo).','Slippage B misurato su pochi fill (8 sull\'oro, a prezzi alti): a prezzi bassi non e mai stato misurato.','Set in campione (scelti dal fornitore o da noi sulle stesse storie) e GoldichiClau / ClauBigben non inclusi.','Nessun filtro notizie e nessun costo di richiusura del guardiano.','Sono stime di tempi, non previsioni di guadagno: nessuna indicazione sulle taglie; la scelta resta di Claudio.']:
    E.append(P('- '+t))
E.append(P('5. Cosa servirebbe per migliorare la stima',H2))
E.append(P('Piu fill reali dell\'oro a prezzi diversi, le serie a tick di GoldichiClau e ClauBigben, un secondo periodo in calo con LoryDaq e NasLory (storico del Nasdaq 2021-22 da importare) e la verifica a conto in corso dopo qualche settimana di operazioni.'))
doc.build(E)
