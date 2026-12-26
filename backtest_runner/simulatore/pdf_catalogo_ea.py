#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Catalogo riepilogativo degli EA (26/12/2026) in PDF, neutro: senza nomi di prop firm, fornitori del motore, utenti terzi, numeri di conto o magic."""
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
OUT='/home/user/GITHUB/report/CATALOGO_EA_2026-12-26.pdf'
ss=getSampleStyleSheet(); H=ParagraphStyle('h',parent=ss['Heading2'],spaceBefore=6,spaceAfter=4); N=ParagraphStyle('n',parent=ss['Normal'],fontSize=8.5,leading=10.5)
C=ParagraphStyle('c',parent=ss['Normal'],fontSize=7.6,leading=9.2)
def P(t): return Paragraph(t,C)
def tab(rows,widths):
    t=Table([[P('<b>%s</b>'%c) for c in rows[0]]]+[[P(c) for c in r] for r in rows[1:]],colWidths=widths,repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dfe8f0')),('GRID',(0,0),(-1,-1),0.3,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP'),('ROWBACKGROUNDS',(1,0),(-1,-1),[colors.white,colors.HexColor('#f6f8fa')])]))
    return t
W=[3.6*28.35,2.6*28.35,3.2*28.35,3.3*28.35,6.3*28.35,6.2*28.35]
hdr=['EA','Tipo','Mercato / TF','Stato','Dato chiave (tester, costi inclusi)','Limite principale']
A=[hdr,
['GoldenZoe H4 v1.14','Nostro da zero','Oro H4, solo long','Validato','PF 1,52 (2004-26); con chiusura del venerdi 1,26; costi x2 1,09; contro ingressi casuali 98 percentile','Vive del rialzo: nei regimi ostili PF 0,90 (2018 0,43, 2021 0,49)'],
['GoldenArtu v1.03','Nostro da zero','Oro intraday (OCO su compressione)','Validato a tick','PF 2,38 a tick (30 operazioni), 2,41 a 1 minuto; regge tutti i regimi (ostili 1,90, ribasso 2,18)','Pochissime operazioni (30 in 25 mesi)'],
['ClauBigben','Nostro da zero (Factory)','GBPUSD H4, RSI pullback con filtro orario','Categoria B','PF 1,26 / 1,46 / 1,40 (IS/OOS/HO); tick 1,19; regge tre regimi (ostili 1,35)','Un solo forex confermato; rango casuale 98 contro 98,6 richiesto'],
['GoldichiClau v3.12','Nostro da zero','Oro H1, Ichimoku solo long','Categoria B','PF tick 1,41 con chiusura venerdi (17 anni su 23 positivi); ostili 1,09','Stesso mercato di Zoe (corr. 0,44-0,49); dipende dal trend dell oro'],
]
B=[hdr,
['GoldenCla, Max, Tommy, Lory, Niky, Emily','Set nostri su motore di terzi (PROP/MEDIO/ALTO)','Oro H1/H4','Provati nel tester (lotti e venerdi)','PF 1,3-3,0 per anno nel tester; ostili >= 1,10 in 17 set su 18','Con lo slippage reale il guadagno per operazione (circa 2 USD/oncia) e uguale allo slippage: Cla, Max, Lory, Niky, Tommy, Emily degradano (PF 0,3-1,0 nello scenario medio)'],
['ArtuGolden, ZoeGoldie, StefyGold, GoldHarbor, MaxGold, ClauOro','Set nostri su motore di terzi','Oro D1 / H1','Provati (R37)','PF 1,6-2,4, DD 0,84-1,09 x obiettivo, 0 weekend non festivi','Come sopra: sensibili allo slippage (StefyGold, MaxGold, ClauOro tra i piu colpiti)'],
['YenZoe','Set nostro su motore di terzi','USDJPY D1','Promosso','PF 1,73 (2013-19) / 2,13 (2020-26) / tick 2,21; ribasso 2008+2010 1,16','Edge in calo verso il presente; una sola famiglia (varianti correlate 0,8)'],
['DowCla','Set nostro','Dow M15','Provato (R29)','PF 2,76 (2020-26), tick 2,33; ribasso per episodi 2,75','Nel ribasso lungo del 2022 PF 0,82 (30 operazioni); sensibile al ritardo di esecuzione in un caso'],
['ScalpTommy','Set nostro','Dow H1','Provato (R62-R63)','PF 1,34 / 1,46 / tick 1,47; robusto a slippage e ai regimi (ribasso 1,46)','Edge piccolo; 9-22% delle operazioni sotto 2 minuti'],
['DowMax','Set nostro','Dow D1, solo short','Provato (R95)','PF 1,67 / 1,74 / tick 2,26 (29 operazioni)','2022 PF 0,65; Q4 2018 0,52; il piu debole sul ribasso lungo'],
['NasLory','Set nostro','Nasdaq H1','Provato (R33)','PF 1,56 (2024-26), tick 1,25; robusto allo slippage','2013-15 PF 0,78, laterale ~1,0: non regge oltre il rialzo 2024-26'],
['LoryDaq','Set nostro','Nasdaq H1','Categoria B','Tick 1,55-1,57; PF 1,26-1,64 nel rialzo','Ostili 0,94 (2013-16 perde, anche con barre scalate): stesso mercato di NasLory'],
['ZoeNikkey','Set nostro','Nikkei H1','Provato (R49)','PF 1,25 (1 minuto) / 1,38 (tick), DD 0,88-0,89 x obiettivo','In gran parte in campione (periodo di costruzione del set); 26 mesi'],
['JackTsla, ArtùTsla','Set nostri','Tesla H4 / H1','Jack tenuto, Artu B','Con spread reale: Jack PF 1,76 / 1,33; Artu regge i tre regimi (1,49 / 1,23 / 1,72)','Chiusura giornaliera obbligatoria; spread misurato in un solo giorno; non disponibile su tutte le piattaforme'],
['LoryXau, EmilyXau','Set nostri (Gold Bundle)','Oro H1','Emily passa; Lory categoria B','Emily PF 1,66 / 2,67, tick 4,29; Lory B 1,95, tick 1,82','Lory: 1,13 nel 2013-15 (sotto 1,15 richiesto)'],
['AppleLory','Set nostro','Apple H1','Categoria B','PF 1,34 (2018-26), long 1,71','2026 PF 0,43; piccolo (circa 3.000 dollari di nozionale per operazione)'],
['UsoilMax (famiglia)','Set nostri','Petrolio WTI H1/D1','Candidati deboli','Dati su 14 mesi + test su Dukascopy 2012-26: PF aggregato 1,23-1,38','Edge minuscolo (2-8 centesimi per barile); sensibile allo spread; storico BCM corto'],
]
Cc=[hdr,
['ReapKiraGold','EA di terzi + set nostri','Oro H1','PROP e MEDIO ok, ALTO no','Tester: DD per profilo misurato; ALTO -9,3% nel giorno peggiore 2013','Lotto che scala col saldo; ALTO fuori dai limiti'],
['TommyPhantom v2','EA di terzi + set nostri','Oro H1','Provato (R45)','DD peggior anno 1,12-1,21 x obiettivo; tick/1 minuto 0,94','Lotto scala col prezzo'],
['MaxBotOro v3','EA di terzi + set nostri','Oro D1','MEDIO v3 passa (R46)','DD 5,59% (0,93 x 6%), tick 1,37','Solo MEDIO provato a v3'],
['GinoLeoPro, GinoLeoRush','Set nostri su motore di terzi','Oro D1','Passano (R38)','PF 2,0-2,4; DD 0,9-1,06 x obiettivo','Con chiusura dei pendenti del venerdi: costo (PF 2,09 -> 1,89 nel 2020-26)'],
['EuroNiky, YenStefy (Daytrade Pro)','Set nostri su motore di terzi','EURUSD D1 / USDJPY D1','In prova','Senza chiusura del venerdi PF alto; con il venerdi EuroNiky perde il vantaggio','13-86 operazioni attraversano il weekend; USDJPY fragile'],
]
def build():
    d=SimpleDocTemplate(OUT,pagesize=landscape(A4),leftMargin=24,rightMargin=24,topMargin=24,bottomMargin=24,title='Catalogo EA 26/12/2026')
    s=[Paragraph('Catalogo degli EA (aggiornato al 26/12/2026)',ss['Title']),
       Paragraph('Stato = esito di criteri scritti prima dei test. Dati dal tester a 1 minuto e a tick reali dove indicato, con i costi; <b>non sono promesse di rendimento</b>. Tutte le prove sono in simulazione; nessun consiglio su lotti o taglie. Nei regimi ostili (rialzo/ribasso/laterale) alcuni EA reggono, altri vivono solo del rialzo.',N),
       Paragraph('A. EA nostri scritti da zero (MQL5)',H),tab(A,W),
       Paragraph('B. Set nostri (PROP / MEDIO / ALTO) su motore di terzi',H),tab(B,W),
       Paragraph('C. Altri EA di terzi con set nostri',H),tab(Cc,W),
       Spacer(1,6),Paragraph('Note: (1) PF = profit factor netto. (2) "Ostili" = anni di ribasso o laterale; "regge" = PF >= 1,10 e almeno 5 anni su 7 positivi. (3) Lo slippage reale misurato sulle esecuzioni (oro: circa 2 USD/oncia in ingresso) cancella il vantaggio dei set oro a molte piccole operazioni; Nasdaq, Dow e Tesla lo reggono. (4) Il numero di operazioni e spesso piccolo: leggere ogni PF con il suo campione. (5) Le categorie B restano decisioni da confermare con una demo in avanti.',N)]
    d.build(s)
build(); print(OUT)
