from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
out='report/TABELLA_SLIPPAGE_SCENARI_PER_EMILIANO_2026-12-21.pdf'
ss=getSampleStyleSheet(); N=ParagraphStyle('n',parent=ss['Normal'],fontSize=8.5,leading=11)
S=ParagraphStyle('s',parent=N,fontSize=7.5,leading=9.5); H=ParagraphStyle('h',parent=ss['Heading2'],fontSize=13)
def P(t,st=S): return Paragraph(t,st)
doc=SimpleDocTemplate(out,pagesize=landscape(A4),leftMargin=1.4*cm,rightMargin=1.4*cm,topMargin=1.2*cm,bottomMargin=1.2*cm,title='Slippage e superamento della fase di valutazione: tre scenari')
st=[]
st.append(Paragraph('Slippage dell\'oro e superamento della fase di valutazione: tre scenari a confronto',H))
st.append(Paragraph('Simulazione Monte Carlo (5.000 percorsi, blocchi di 4 settimane) di un portafoglio di 6-7 gambe automatiche su un conto da 80.000, con obiettivo +10%, perdita massima giornaliera 5%, perdita totale 10% e una protezione interna che chiude tutto a -4,7% nel giorno. Si misura la quota di percorsi che raggiungono l\'obiettivo e la mediana dei giorni impiegati. Lo slippage reale e stato misurato su 8 ingressi a mercato dell\'oro (media 1,95 USD/oncia, mediana 0,90): si usano due scale, <b>x0,36</b> (mediana) e <b>x0,78</b> (media). I tre scenari differiscono solo per come lo slippage cambia fra un anno e l\'altro.',N))
st.append(Spacer(1,5))
hdr=['Finestra storica (regime dell\'oro)','Senza slippage','A. Costante in dollari\nx0,36 | x0,78','B. Proporzionale al prezzo dell\'oro\nx0,36 | x0,78','C. Scalato sulla volatilita\nx0,36 | x0,78']
rows=[
['2025-26, prezzi simulati a tick, 7 gambe (oro in forte rialzo)','99,9% - 70 gg','99,9% | 98,8%\n(78 | 97 gg)','non calcolato','99,9% | 98,9%\n(76 | 92 gg)'],
['2021-2026, 6 gambe (rialzo, laterale e calo)','99,9% - 101 gg','98,6% | 67,4%\n(149 | 229 gg)\nfallite 0,8% | 18,1%','non calcolato','99,7% | 98,1%\n(121 | 158 gg)\nfallite 0,2% | 1,1%'],
['2021-22, 7 gambe (oro laterale/in calo)','100% - 0 fallite','95,6% | 35,6%\n(165 | 229 gg)\nfallite 2,4% | 50,3%','99,4% | 88,8%\n(131 | 194 gg)\nfallite 0,5% | 5,9%','99,7% | 96,4%\n(123 | 162 gg)\nfallite 0,3% | 2,2%'],
['2013-15, solo 3 gambe (oro in calo)','94,4%','1,9% | 0%\nfallite 53% | 100%','56,6% | 7,4%\nnon finite 42% | 68%','75,6% | 35,0%\n(344 | 395 gg)\nnon finite 24% | 61%'],
]
data=[[P('<b>%s</b>'%h.replace('\n','<br/>'),S) for h in hdr]]+[[P(c.replace('\n','<br/>')) for c in r] for r in rows]
t=Table(data,colWidths=[6.4*cm,2.8*cm,5.2*cm,5.2*cm,5.2*cm],repeatRows=1)
t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.4,colors.grey),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8eef7')),('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(4,1),(4,-1),colors.HexColor('#f3f9ee')),('BACKGROUND',(2,1),(2,-1),colors.HexColor('#fbf1ee'))]))
st.append(t); st.append(Spacer(1,6))
st.append(Paragraph('<b>Come leggere.</b> A (rosso) e lo scenario pessimistico: lo slippage di dicembre 2026, quando l\'oro vale circa 3.700 e si muove molto, applicato uguale anche nel 2013-22. C (verde) e l\'ottimistico: lo slippage segue la volatilita del minuto, che nel 2021-22 e circa 0,3 volte quella di oggi e nel 2013-15 circa 0,2-0,3. B sta in mezzo (scalato sul prezzo dell\'oro). Il valore vero sta fra A e C e non e misurabile oggi: nessun ingresso reale esiste a prezzi bassi.',N))
st.append(Spacer(1,4))
st.append(Paragraph('<b>Cosa dice.</b> (1) Con l\'oro in rialzo (2025-26) lo scenario non conta: si passa quasi sempre. (2) Su 2021-26 l\'esito a slippage medio va da 67% (A) a 98% (C): la differenza e tutta nell\'ipotesi sullo slippage a prezzi bassi. (3) Nel 2013-15, con sole 3 gambe e oro in calo, anche lo scenario migliore lascia il 24-61% dei percorsi senza raggiungere +10% in 600 giorni: serve un portafoglio piu ampio e non solo sull\'oro.',N))
st.append(Spacer(1,4))
st.append(Paragraph('<b>Limiti.</b> Lo slippage e misurato su 8 ingressi (5 episodi indipendenti); lo scenario C usa la volatilita del minuto come proxy (non misura latenza e liquidita); stessa scala applicata a indici, yen e azioni; i set sono ottimizzati sugli stessi periodi (in campione); nessun flottante intraday; 5 gambe del portafoglio completo non sono nella simulazione; dati a 1 minuto salvo la prima riga (tick). Non e una previsione di rendimento: confronta ipotesi sullo slippage.',N))
doc.build(st)
