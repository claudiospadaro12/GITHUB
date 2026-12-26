"""PDF per Massimo: slippage dell'oro, cosa abbiamo misurato (neutro: senza prop firm, sfide in corso, fornitore del motore, utenti terzi, magic)."""
import os, numpy as np, pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..', 'report')
OUT = os.path.join(R, 'SLIPPAGE_ORO_PER_MASSIMO_2026-12-27.pdf')
df = pd.read_csv(os.path.join(R, 'EMILYXAU_TRADES_R58_DATI_2026-12-27.csv'), parse_dates=['e', 'x'])
df['prof'] = df.job.str.extract(r'S2(HH|P|M|A)')[0]; df['win'] = df.job.str[-1]
MUL = 93.0; SX = 0.32
def pf(g, se, sx=SX):
    cost = np.maximum(se - g.tsl, 0) * g.lot * MUL + np.where(g.sl, sx * g.lot * MUL, 0)
    x = g.net - cost; neg = -x[x < 0].sum(); return x[x > 0].sum() / neg
gT = df[(df.prof == 'M') & (df.win == 'T')]; gB = df[(df.prof == 'M') & (df.win == 'B')]
ss = getSampleStyleSheet(); B = ss['BodyText']; B.fontSize = 9.5; B.leading = 13
H1 = ParagraphStyle('h1', parent=ss['Title'], fontSize=17, spaceAfter=4)
H2 = ParagraphStyle('h2', parent=ss['Heading2'], fontSize=12, textColor=colors.HexColor('#8a6d1a'), spaceBefore=10, spaceAfter=4)
S = ParagraphStyle('s', parent=B, fontSize=8.5, leading=11, textColor=colors.HexColor('#444444'))
C8 = ParagraphStyle('c8', parent=B, fontSize=8.5, leading=10.5)
P = lambda x, s=B: Paragraph(x, s)
def tab(data, cw, hl=()):
    t = Table(data, colWidths=cw, repeatRows=1)
    st = [('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#8a6d1a')), ('TEXTCOLOR', (0, 0), (-1, 0), colors.white), ('FONTSIZE', (0, 0), (-1, -1), 8.5),
          ('GRID', (0, 0), (-1, -1), 0.3, colors.HexColor('#bbbbbb')), ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f6f1e4')]), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')]
    for r in hl: st.append(('BACKGROUND', (0, r), (-1, r), colors.HexColor('#ffe9a8')))
    t.setStyle(TableStyle(st)); return t
doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=1.8*cm, rightMargin=1.8*cm, topMargin=1.6*cm, bottomMargin=1.6*cm, title='Slippage dell\'oro: cosa abbiamo misurato', author='Claudio')
E = []
E.append(P('Slippage dell\'oro: cosa abbiamo misurato e cosa cambia', H1))
E.append(P('Dati al 26/12/2026 - nessuna indicazione su lotti o taglie', S)); E.append(Spacer(1, 6))
E.append(P('1. La domanda', H2))
E.append(P('Lo slippage reale dell\'oro sugli <b>ingressi a ordine stop</b> e sotto, vicino o sopra il guadagno medio per operazione dei nostri set sull\'oro (in particolare EmilyXau)? Se e sotto il set regge, se e sopra il set viene eroso. Il tester a 1 minuto non simula lo slippage (a tick ne contiene circa 0,5 USD/oncia), per questo lo misuriamo sui fill reali.'))
E.append(P('2. Cosa abbiamo misurato', H2))
E.append(tab([['Misura', 'Valore'],
 ['Campione', '104 operazioni (deal) del conto operativo, 02-26/12/2026'],
 ['Ingressi su ordine stop dell\'oro', '11, in 7 episodi (due set che entrano nello stesso minuto contano come un episodio)'],
 ['Slippage di ingresso, media', '1,57 USD/oncia (intervallo al 90%: 0,54 - 2,98)'],
 ['Slippage di ingresso, mediana', '0,67 USD/oncia (0,30 - 2,33); il peggiore 7,94 (uno spike)'],
 ['Per set', 'GoldenEmily 6 ingressi, media 1,94; StefyGold 5 ingressi, media 1,12'],
 ['Slippage sulle uscite a stop loss', '0,32 USD/oncia (10 fill)'],
 ['Ritardo fra il livello toccato e il fill', '158 - 1.778 ms (mediana 809 ms)'],
 ['Prezzo dell\'oro nei fill', '3.569 - 3.829 USD'],
 ['Commissione oro', 'circa 2,4 EUR per lotto e per lato']], [6*cm, 11.4*cm]))
E.append(Spacer(1, 4))
E.append(P('<b>Verdetto oggi: NON DECIDIBILE.</b> La regola scritta prima chiede almeno 20 ingressi e 10 episodi; ne abbiamo 11 e 7. Dopo l\'aggiornamento del 26/12 la media e scesa da 1,95 a 1,57, ma l\'intervallo e ancora largo: contiene sia valori che fanno reggere il set sia valori che lo erodono.'))
E.append(P('3. Quanto dipende il risultato dallo slippage (EmilyXau, profilo MEDIO)', H2))
rows = [['Slippage di ingresso (USD/oncia)', 'PF a tick 2025-26', 'PF a 1 minuto 2020-26']]
hl = []
for i, se in enumerate([0, 0.5, 1.0, 1.57, 1.95, 2.5, 3.0], 1):
    rows.append([('%.2f%s' % (se, ' (media misurata)' if se == 1.57 else (' (media del 21/12)' if se == 1.95 else ''))).replace('.', ','), ('%.2f' % pf(gT, se)).replace('.', ','), ('%.2f' % pf(gB, se)).replace('.', ',')])
    if se in (1.57,): hl.append(i)
E.append(tab(rows, [7*cm, 5*cm, 5.4*cm], hl))
E.append(Spacer(1, 3))
E.append(P('Uscite a stop calcolate con 0,32 USD/oncia (a slippage zero anche in uscita il PF e 4,35 a tick e 2,71 a 1 minuto: e il valore "senza slippage" della tabella della sezione 4). Slippage di pareggio (PF 1,00 / 1,15 / 1,50): a tick <b>2,18 / 1,90 / 1,39</b>; a 1 minuto 0,96 / 0,74 / 0,36. Guadagno medio per operazione, al netto dei costi del tester: 2,09 USD/oncia a tick e 1,24 a 1 minuto: la regola "sotto 2 USD il set regge" vale solo a tick e solo in parte.', S))
E.append(P('<b>Lettura:</b> a tick, con la media attuale (1,57) il PF e 1,36, tra il pareggio e la soglia di robustezza; a 1 minuto lo stesso slippage porta il PF sotto 1. Il risultato dipende da quale tester descrive meglio la realta, e questo lo dice solo il campione che cresce.'))
E.append(PageBreak())
E.append(P('4. Come reggono gli altri set allo stesso slippage', H2))
E.append(P('Operazioni vere del tester, ricalcolate con lo slippage misurato il 21/12 (oro: 1,95 in ingresso e 0,32 in uscita; indici e azioni con i valori misurati sui fill disponibili). "Stress" = 90 percentile dei fill. PF sulle finestre di prova di ciascun set.', S))
E.append(tab([['Set', 'Senza slippage', 'Medio', 'Stress', 'Esito'],
 ['EmilyXau MEDIO (oro H1)', '2,71', '0,58', '0,16', 'degrada'],
 ['GoldenEmily MEDIO (oro H1)', '2,04', '0,67', '0,22', 'degrada'],
 ['StefyGold PROP (oro H1)', '1,55', '0,31', '0,05', 'degrada'],
 ['ClauOro MEDIO (oro D1)', '1,59', '0,61', '0,24', 'degrada'],
 ['GoldenArtu (oro, 2020-26)', '2,03', '1,51', '1,06', 'sensibile'],
 ['NasLory MEDIO (Nasdaq)', '1,42', '1,34', '1,23', 'robusto'],
 ['DowCla MEDIO (Dow)', '2,38', '2,30', '2,19', 'robusto'],
 ['ScalpTommy MEDIO (Dow)', '1,48', '1,40', '1,35', 'robusto'],
 ['JackTsla MEDIO (azione)', '1,82', '1,76', '1,72', 'robusto'],
 ['ArtuTsla MEDIO (azione)', '1,42', '1,33', '1,30', 'robusto']], [6.4*cm, 3*cm, 2.4*cm, 2.4*cm, 3.2*cm]))
E.append(Spacer(1, 4))
E.append(P('Lettura: i set sull\'oro con molti trade piccoli (guadagno per operazione dello stesso ordine dello slippage) sono i piu esposti; GoldenArtu, con pochi trade e un guadagno per operazione piu grande, resta sopra 1,5 con lo slippage medio. Indici e azioni sono poco sensibili. Per EmilyXau la tabella a tick (sezione 3) e piu favorevole di quella a 1 minuto qui sopra, perche il tester a tick contiene gia parte dello slippage.'))
E.append(P('5. E ai prezzi dell\'oro piu bassi?', H2))
E.append(P('I fill reali esistono solo con l\'oro a 3.570-3.830: sui prezzi bassi non c\'e nessuna misura. Come indizio, il movimento di un minuto nelle ore di lavoro (90 percentile) e in dollari circa 0,3 volte quello di dicembre 2026 nel 2021-22 e 0,2-0,3 volte nel 2013-15; in punti base e piu stabile (0,4-1,0 volte). Se lo slippage segue la volatilita, a prezzi bassi sarebbe piu piccolo; e un indizio sulla volatilita, <b>non una misura dello slippage</b>.'))
E.append(P('6. Come chiudiamo la questione', H2))
for t in ['Regole fisse scritte prima: <b>NON DECIDIBILE</b> sotto 20 ingressi stop dell\'oro o 10 episodi; <b>REGGE</b> se il PF a tick di EmilyXau MEDIO e almeno 1,50 con la media e almeno 1,15 col limite alto dell\'intervallo al 90%; <b>AL LIMITE</b> fra 1,15 e 1,50; <b>EROSO</b> sotto 1,15.',
          'Una volta a settimana (venerdi sera o sabato) esportiamo i fill del conto, li uniamo al campione per numero di deal e rilanciamo l\'analisi. Prossimo aggiornamento: 03/01/2027.',
          'Con il ritmo attuale (circa 3 ingressi stop a settimana, spesso nello stesso minuto) servono diverse settimane per arrivare a 20 ingressi e 10 episodi.']:
    E.append(P('- ' + t))
E.append(P('7. Limiti', H2))
for t in ['Campione piccolo e correlato (stessi minuti), un solo broker, un solo mese molto volatile; la media di 1,95 del 21/12 conteneva uno spike da 7,94.',
          'Ordini a mercato e limite non misurati; lo slippage varia con la volatilita del minuto e con le notizie.',
          'EmilyXau come set non e ancora operativa sul conto: il suo PF e calcolato con le sue operazioni del tester e lo slippage dell\'oro in generale.',
          'I PF sono lordi di imposte e non includono ritardi di esecuzione (misurati a parte su dieci set: effetto piccolo, un solo caso sensibile).']:
    E.append(P('- ' + t))
doc.build(E); print(OUT)
