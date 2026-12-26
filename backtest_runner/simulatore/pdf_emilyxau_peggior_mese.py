# -*- coding: utf-8 -*-
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
R='/home/user/GITHUB/report/'
e=pd.read_csv(R+'EMILYXAU_SLIPPAGE_DATI_2026-12-26.csv'); c=pd.read_csv(R+'EMILYXAU_ARTU_COMBINATO_DATI_2026-12-26.csv'); v=pd.read_csv(R+'EMILYXAU_SLIPPAGE_VOL_DATI_2026-12-26.csv')
OUT=R+'EMILYXAU_PEGGIOR_MESE_CON_SLIPPAGE_2026-12-26.pdf'
ss=getSampleStyleSheet(); H1=ParagraphStyle('h',parent=ss['Title'],fontSize=16,spaceAfter=3)
H2=ParagraphStyle('h2',parent=ss['Heading2'],fontSize=11.5,spaceBefore=8,spaceAfter=3,textColor=colors.HexColor('#1f3a5f'))
P=ParagraphStyle('p',parent=ss['Normal'],fontSize=9,leading=11.8); S=ParagraphStyle('s',parent=P,fontSize=7.8,leading=9.8,textColor=colors.HexColor('#444444'))
BOX=ParagraphStyle('b',parent=P,backColor=colors.HexColor('#fff4d6'),borderPadding=5,spaceBefore=4,spaceAfter=6)
def T(rows,cw,fs=7.6):
    t=Table(rows,colWidths=cw,repeatRows=1); t.setStyle(TableStyle([('FONTSIZE',(0,0),(-1,-1),fs),('GRID',(0,0),(-1,-1),0.3,colors.grey),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dfe7f2')),('TOPPADDING',(0,0),(-1,-1),1.5),('BOTTOMPADDING',(0,0),(-1,-1),1.5)])); return t
f=lambda x,d=2:f'{x:.{d}f}'.replace('.',',')
SCN={'A':'nessuno','B':'medio','C':'stress'}
st=[Paragraph('EmilyXau: peggior mese con lo slippage reale',H1),
 Paragraph('Operazioni vere dei report del tester (R58, 1 minuto 2013-15 e 2020-26, tick 2025-26; conto 80.000), con lo slippage misurato sull\'oro sottratto a ogni operazione - 26/12/2026',S),Spacer(1,5),
 Paragraph('<b>In sintesi.</b> Il peggior <b>mese</b> non e il problema: anche con slippage di stress resta tra 1,4% (PROP) e 6,2% (ALTO). Il problema e l\'<b>erosione cumulata</b>: con lo slippage medio pieno, sulle finestre a 1 minuto EmilyXau chiude in perdita e il drawdown sale a 9-41%. '
  'Il risultato dipende da quanto vale lo slippage vero a prezzi dell\'oro piu bassi, che non e mai stato misurato: la forbice qui sotto va da "regge" a "perde".',BOX)]
st+=[Paragraph('1. EmilyXau da sola, per profilo, finestra e slippage',H2),
 Paragraph('Slippage medio = 1,95 USD/oncia in ingresso (meno quello gia presente nel tester a tick, 0,5) e 0,32 sugli stop; stress = 4,29 e 0,75 (90 percentile). Peggior mese e giorno sono sui profitti CHIUSI (per giorno di uscita), in % di 80.000.',S)]
rows=[['Profilo','Finestra','Slippage','PF','Netto','Peggior mese','Peggior giorno','DD chiuso']]
for _,r in e.iterrows():
    if r.profilo=='MEDIO senza venerdi': continue
    rows.append([r.profilo,r.finestra,SCN[r.scenario],f(r.PF),f(r['netto_%80k'],1)+'%',f(r['peggior_mese%'])+'%',f(r['peggior_giorno%'])+'%',f(r['DD_chiuso%'])+'%'])
st+=[T(rows,[2*cm,2.7*cm,1.9*cm,1.3*cm,1.8*cm,2.4*cm,2.6*cm,2.2*cm])]
st+=[Paragraph('Con "nessuno" il tester a 1 minuto non ha slippage: i numeri coincidono col report (peggior giorno ALTO 2020-26: -3,19%). Con il "medio" le finestre a 1 minuto si capovolgono: il guadagno medio per operazione (circa 2 USD/oncia) e simile allo slippage. La finestra a tick (2025-26), piu fedele ma solo 22 mesi di oro in rialzo, resta positiva con il medio (PF 1,12) e perde con lo stress (PF 0,33).',S)]
st+=[Paragraph('2. Scenario intermedio: slippage scalato sulla volatilita',H2),
 Paragraph('Lo slippage misurato (8 esecuzioni, 2025-26) e stato applicato uguale a tutti gli anni. Nel 2013-15 e nel 2020-24 il range del minuto era circa 0,3-0,7 volte quello di oggi (proxy, non misura di slippage). Scalando lo slippage con quel fattore, EmilyXau e Artu insieme (Artu all\'1% per operazione):',P)]
rows=[['Emily','Finestra','PF Emily','Peggior mese Emily','DD Emily','Peggior mese Emily+Artu','DD Emily+Artu','Netto Emily+Artu']]
for _,r in v.iterrows(): rows.append([r.Emily,r.finestra,f(r.PF_Emily),f(r['peggior_mese_E%'])+'%',f(r['DD_E%'])+'%',f(r['peggior_mese_comb%'])+'%',f(r['DD_comb%'])+'%',f(r['netto_comb%'],1)+'%'])
st+=[T(rows,[1.6*cm,1.9*cm,1.6*cm,2.6*cm,1.9*cm,3.2*cm,2.5*cm,2.4*cm])]
st+=[Paragraph('3. EmilyXau + GoldenArtu (1%) a slippage pieno: peggior mese combinato',H2)]
rows=[['Emily','Finestra','Slippage','Peggior mese','Peggior giorno','DD chiuso','Netto']]
for _,r in c[c['Artu%']==1.0].iterrows(): rows.append([r.Emily,r.finestra,SCN[r.scen],f(r['peggior_mese%'])+'%',f(r['peggior_giorno%'])+'%',f(r['DD_chiuso%'])+'%',f(r['netto%'],1)+'%'])
st+=[T(rows,[1.9*cm,2.7*cm,2*cm,2.5*cm,2.6*cm,2.4*cm,2.2*cm])]
st+=[Paragraph('4. Lettura rispetto alle soglie del documento',H2),
 Paragraph('<b>Peggior mese combinato.</b> Sotto il 5-6% in tutti i casi tranne ALTO con stress nel 2013-15 (-7,2%). A tick con slippage medio il combinato MEDIO e a -0,85% al mese. <b>La soglia dell\'8-9% non e mai raggiunta dal solo mese.</b>',P),
 Paragraph('<b>Erosione cumulata.</b> Il muro del 10% si raggiunge per accumulo: con slippage medio pieno sulle finestre a 1 minuto il drawdown combinato e 9% (PROP), 17-19% (MEDIO) e 29-35% (ALTO), e il netto e negativo; con lo slippage scalato sulla volatilita sale a 2-5% (PROP/MEDIO) e 4-9% (ALTO) con netto positivo; a tick con slippage medio resta 2,3% (MEDIO). '
  '<b>Non e stabilito quale scenario sia quello vero</b>: serve lo slippage misurato su un periodo con oro a prezzi diversi. Finche non lo si ha, i dati sostengono EmilyXau solo nei profili PROP/MEDIO e solo se lo slippage reale e vicino a quello scalato; con quello pieno perde.',BOX),
 Paragraph('<b>Limiti.</b> Perdite sui chiusi (nessun flottante); slippage costante in dollari o scalato con un proxy; 8-10 esecuzioni reali tutte nel 2025-26; GoldenArtu e una replica Python a 1 minuto (342 operazioni); finestre a 1 minuto senza lo slippage proprio del tester a tick; analisi descrittiva senza previsioni scritte prima. Nessun consiglio su taglie.',S)]
SimpleDocTemplate(OUT,pagesize=A4,leftMargin=1.5*cm,rightMargin=1.5*cm,topMargin=1.3*cm,bottomMargin=1.2*cm,title='EmilyXau peggior mese').build(st); print(OUT)
