"""PDF guadagni ipotetici in EUR su conto finanziato 80k e 160k (dati di funded_annuo.py, 07/12/2026). Uso: python3 funded_pdf.py"""
import pandas as pd
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
R='report/'; OUT=R+'FUNDED_GUADAGNI_EURO_80K_160K_2026-12-07.pdf'
r=pd.read_csv(R+'FUNDED_ANNUO_RIEPILOGO_2026-12-07.csv'); a=pd.read_csv(R+'FUNDED_ANNUO_ANNI_RIEPILOGO_2026-12-07.csv')
N={'Max':'GoldenMax','Emily':'GoldenEmily','Lory':'GoldenLory','Niky':'GoldenNiky','Yen':'YenZoe','Dow':'DowCla','base':'4 EA attuali'}
def nome(c): return ' + '.join(N.get(x,x) for x in c.split('+'))
def eur(p,cap): return f"{p/100*cap:,.0f}".replace(',','.')
r=r.sort_values('med',ascending=False).reset_index(drop=True)
sel=set(r.head(6).index)|set(r[(r.guard==0)&(r.wd<=5)].head(6).index)|set(r[r.combo=='base'].index)
main=r.loc[sorted(sel)]
ss=getSampleStyleSheet(); ss.add(ParagraphStyle('p',parent=ss['Normal'],fontSize=8,leading=10)); ss.add(ParagraphStyle('c',parent=ss['Normal'],fontSize=7,leading=8.5)); ss.add(ParagraphStyle('ch',parent=ss['Normal'],fontSize=7,leading=8.5,textColor=colors.white))
def row(i,x):
    dip = x.guard>0
    return [str(i+1),Paragraph(nome(x.combo),ss['c']),x.profilo_gambe if x.profilo_gambe!='-' else '-',f"x{x.mult_base:g}",
      f"{x.med:.1f}%",eur(x.med,80000),eur(x.med/12,80000),eur(x.med,160000),eur(x.med/12,160000),
      f"{x['med_2020-21']:.0f}% / {x['med_2024-25']:.0f}%",f"{x.wd:.1f}%"+(' *' if dip else '')]
H=['#','Combinazione','Gambe','Base','Annuo %\n(mediano)','80k\nEUR/anno','80k\nEUR/mese','160k\nEUR/anno','160k\nEUR/mese','Prudente / ottimista\n(2020-21 / 2024-25)','Giorno peggiore\nsenza guardiano']
CW=[8*mm,62*mm,14*mm,11*mm,17*mm,18*mm,17*mm,19*mm,18*mm,36*mm,26*mm]
def tab(rows):
    t=Table([[Paragraph(h.replace('\n','<br/>'),ss['ch']) for h in H]]+rows,colWidths=CW,repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1f3a5f')),('FONTSIZE',(0,1),(-1,-1),7),('GRID',(0,0),(-1,-1),0.25,colors.grey),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f1f4f8')]),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('ALIGN',(3,1),(-1,-1),'RIGHT')]))
    return t
doc=SimpleDocTemplate(OUT,pagesize=landscape(A4),leftMargin=12*mm,rightMargin=12*mm,topMargin=12*mm,bottomMargin=12*mm,title='Guadagni ipotetici conto finanziato 80k e 160k',author='ABTG')
S=[]
S.append(Paragraph('<b>Guadagni ipotetici in EURO su conto finanziato: 80.000 e 160.000</b>',ss['Title']))
S.append(Paragraph('Dopo aver superato la challenge a due step. Dati del 07/12/2026: <b>stime da simulazione, NON una promessa di profitto e NON un consiglio su taglie o rischio</b>. Decide Claudio.',ss['p']))
S.append(Spacer(1,3*mm))
S.append(Paragraph('<b>Come leggere i numeri</b><br/>'
 '&bull; <b>Metodo:</b> 67 finestre di 12 mesi, una per ogni mese di partenza da 01/2020 a 07/2025 (dati fino al 31/07/2026), saldo iniziale 80.000, lotti proporzionali al saldo (composto), guardiano a 4,7% giornaliero e stop definitivo a -9,5% totale. "Annuo %" = <b>mediana</b> del guadagno LORDO nei 12 mesi (le finestre si sovrappongono: i casi indipendenti sono circa 6).<br/>'
 '&bull; <b>160k:</b> stessa percentuale dell\'80k, importi in euro raddoppiati (lotti x2). Non e una simulazione separata: assume che spread, slippage e margine non cambino. Il Guardian va impostato con StartBalance 160000.<br/>'
 '&bull; <b>Mese:</b> = annuo diviso 12 (media semplice). I singoli mesi variano molto, ci sono mesi in perdita: non e un incasso mensile garantito.<br/>'
 '&bull; <b>Lordo:</b> NON e applicata la divisione dei profitti con la prop (da verificare sul contratto), ne tasse, ne costi di VPS. I costi di trading sono quelli dei simulatori/tester (BCM), non misurati su FTMO: la pagina 3 mostra la prova con costi doppi.<br/>'
 '&bull; <b>Un solo regime:</b> 2020-26 con oro in forte rialzo (2024-25 circa +80%). "Prudente" = partenze 2020-21 (oro piatto/in calo), "ottimista" = 2024-25. In un periodo di oro in calo i numeri possono essere molto peggiori (a 2013-15 nessuna miscela dei Golden superava il 53% di passate in challenge).<br/>'
 '&bull; <b>*</b> = il giorno peggiore senza guardiano supera il 5% (limite FTMO): la combinazione dipende dal Guardian v1.18 attivo sul conto; Zoe e Artu non lo leggono e non c\'e fail-safe se si ferma.<br/>'
 '&bull; <b>4 EA attuali</b> = GoldenZoe 0,5% + GoldenArtu 0,9% + ClauBigben 0,5% + GoldichiClau 0,15% (moltiplicatore x0,5 / x1 / x1,5). Le "gambe" PROP/MEDIO/ALTO sono i set nostri di GoldenEmily, GoldenMax, GoldenLory, GoldenNiky, YenZoe, DowCla.',ss['p']))
S.append(Spacer(1,3*mm))
S.append(Paragraph('<b>1. Combinazioni principali</b> (le 6 con il guadagno piu alto + le 6 migliori che NON dipendono dal guardiano + i 4 EA attuali da soli)',ss['p']))
S.append(Spacer(1,2*mm))
S.append(tab([row(i,x) for i,x in main.iterrows()]))
S.append(PageBreak())
# anni
S.append(Paragraph('<b>2. Anno per anno, combinazioni principali</b> (guadagno lordo % di 80k, anni di calendario dal 1 gennaio; EUR = % x capitale)',ss['p']))
S.append(Spacer(1,2*mm))
ah=['#','Combinazione','Gambe','Base']+['2020','2021','2022','2023','2024','2025']+['Media %','Media 80k EUR/anno','Media 160k EUR/anno','Peggior anno %']
def key(x): return (x.combo,x.profilo_gambe,x.mult_base)
am={key(x):x for x in a.itertuples()}
rows=[]
for i,x in main.iterrows():
    y=a[(a.combo==x.combo)&(a.profilo_gambe==x.profilo_gambe)&(a.mult_base==x.mult_base)]
    if y.empty: continue
    y=y.iloc[0]
    rows.append([str(i+1),Paragraph(nome(x.combo),ss['c']),x.profilo_gambe,f"x{x.mult_base:g}"]+[f"{y[str(k)]:.0f}%" for k in range(2020,2026)]+[f"{y.media:.1f}%",eur(y.media,80000),eur(y.media,160000),f"{y['min']:.1f}%"])
t=Table([[Paragraph(h,ss['ch']) for h in ah]]+rows,colWidths=[8*mm,58*mm,14*mm,11*mm]+[13*mm]*6+[16*mm,24*mm,24*mm,18*mm],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1f3a5f')),('FONTSIZE',(0,1),(-1,-1),7),('GRID',(0,0),(-1,-1),0.25,colors.grey),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f1f4f8')]),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('ALIGN',(3,1),(-1,-1),'RIGHT')]))
S.append(t)
S.append(Spacer(1,3*mm))
S.append(Paragraph('Il 2025 e l\'anno con l\'oro in rialzo piu forte e pesa molto sulla media: senza quell\'anno le medie scendono. I 4 EA attuali da soli hanno avuto un anno in perdita (2021: -4,7%).',ss['p']))
S.append(PageBreak())
c2=pd.read_csv(R+'FUNDED_COSTI2_DATI_2026-12-07.csv')
S.append(Paragraph('<b>3. Prova con COSTI DOPPI</b> (sensibilita di primo ordine, NON una nuova simulazione)',ss['p']))
S.append(Spacer(1,2*mm))
S.append(Paragraph('<b>Metodo:</b> per le gambe Golden, YenZoe e DowCla ho letto dai report veri del tester le <b>commissioni</b> (oro e USDJPY circa 1,8 EUR per lotto; Dow e indici 0) e lo <b>swap</b> (misurati) e ho aggiunto lo <b>spread assunto</b> (oro 0,30 USD, USDJPY 1,5 pip, Dow 1,8 punti: ipotesi, non misura) x lotti x valore per punto; poi ho raddoppiato il totale, cioe sottratto una seconda volta lo stesso importo, scalato per i lotti del profilo. Per i <b>4 EA attuali</b> i costi sono dentro i simulatori Python (0,35 USD per operazione + swap 5,5%): dai test della Factory con costi x2 il PF cala di 13-19% e il netto si dimezza circa, quindi ho tolto il 50% del loro contributo (ipotesi). Gli importi sono lordi, composti solo in parte, ordine di grandezza.',ss['p']))
S.append(Spacer(1,2*mm))
H3=['#','Combinazione','Gambe','Base','Annuo % costi attuali','Costi extra gambe %','Costi extra base %','Annuo % COSTI DOPPI','80k EUR/anno','80k EUR/mese','160k EUR/anno','160k EUR/mese','Giorno peggiore']
rows3=[]
for i,x in main.iterrows():
    y=c2[(c2.combo==x.combo)&(c2.profilo==x.profilo_gambe)&(c2.mult==x.mult_base)].iloc[0]
    rows3.append([str(i+1),Paragraph(nome(x.combo),ss['c']),x.profilo_gambe,f"x{x.mult_base:g}",f"{y.med:.1f}%",f"-{y.extraX:.1f}",f"-{y.extraBase:.1f}",f"{y.med_costi2:.1f}%",eur(y.med_costi2,80000),eur(y.med_costi2/12,80000),eur(y.med_costi2,160000),eur(y.med_costi2/12,160000),f"{x.wd:.1f}%"+(' *' if x.guard>0 else '')])
t3=Table([[Paragraph(h,ss['ch']) for h in H3]]+rows3,colWidths=[8*mm,58*mm,14*mm,11*mm,19*mm,17*mm,17*mm,21*mm,18*mm,17*mm,19*mm,17*mm,20*mm],repeatRows=1)
t3.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#7a2e2e')),('FONTSIZE',(0,1),(-1,-1),7),('GRID',(0,0),(-1,-1),0.25,colors.grey),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f8f1f1')]),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('ALIGN',(3,1),(-1,-1),'RIGHT')]))
S.append(t3)
S.append(Spacer(1,3*mm))
S.append(Paragraph('<b>Cosa dice:</b> con costi doppi i guadagni annui scendono di circa un quarto-un terzo nelle combinazioni con molte gambe; i 4 EA attuali da soli (x1) passano da 7,5% a circa 3,8%. L\'ordine delle combinazioni cambia poco. Non coperti: slippage, ritardi, costi di FTMO diversi da quelli di BCM (il tester usa BCM), costi di richiusura del guardiano. Il numero vero si legge dallo storico del conto dopo una settimana di operazioni.',ss['p']))
S.append(PageBreak())
S.append(Paragraph('<b>4. Tutte le 60 combinazioni simulate</b> (ordinate per guadagno annuo mediano; * = dipende dal guardiano)',ss['p']))
S.append(Spacer(1,2*mm))
S.append(tab([row(i,x) for i,x in r.iterrows()]))
S.append(Spacer(1,3*mm))
S.append(Paragraph('Fonti: report/FUNDED_ANNUO_STIMA_2026-12-07.md, FUNDED_ANNUO_ANNI_2026-12-07.md, script backtest_runner/simulatore/funded_annuo.py e funded_pdf.py. Limiti dei set: non provati nel tester con i lotti dei profili FTMO; set di terzi (Wim/community) per le gambe; drawdown flottante non simulato oltre il minimo giornaliero. Nessun consiglio su taglie.',ss['p']))
doc.build(S); print(OUT)
