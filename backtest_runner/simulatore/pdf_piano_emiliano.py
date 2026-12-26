from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, PageBreak, Image, CondPageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('DV', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVB', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
NAVY = colors.HexColor('#1f3a5f')
LIGHT = colors.HexColor('#eef3f9')
GRID = colors.HexColor('#b8c4d4')
GREY = colors.HexColor('#555555')

B = ParagraphStyle('b', fontName='DV', fontSize=9.2, leading=13, spaceAfter=4)
BL = ParagraphStyle('bl', parent=B, leftIndent=9, bulletIndent=0, spaceAfter=2.5)
H1 = ParagraphStyle('h1', fontName='DVB', fontSize=14.5, leading=18, spaceBefore=4, spaceAfter=5, textColor=NAVY)
H2 = ParagraphStyle('h2', fontName='DVB', fontSize=10.5, leading=14, spaceBefore=6, spaceAfter=3, textColor=NAVY)
TT = ParagraphStyle('tt', fontName='DVB', fontSize=24, leading=29, textColor=NAVY, spaceAfter=6)
ST = ParagraphStyle('st', fontName='DV', fontSize=12, leading=17, textColor=GREY, spaceAfter=10)
T = ParagraphStyle('t', fontName='DV', fontSize=7.9, leading=10.2)
TH = ParagraphStyle('th', fontName='DVB', fontSize=7.9, leading=10.2, textColor=colors.white)
NOTE = ParagraphStyle('n', fontName='DV', fontSize=8.8, leading=12.3)


def p(x, s=B):
    return Paragraph(x, s)


def bl(items):
    return [Paragraph(i, BL, bulletText='•') for i in items]


def tab(rows, w):
    data = [[Paragraph(str(c), TH if i == 0 else T) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=[x * mm for x in w], repeatRows=1)
    st = [('GRID', (0, 0), (-1, -1), 0.4, GRID), ('BACKGROUND', (0, 0), (-1, 0), NAVY),
          ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 4),
          ('RIGHTPADDING', (0, 0), (-1, -1), 4), ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]
    for i in range(2, len(rows), 2):
        st.append(('BACKGROUND', (0, i), (-1, i), LIGHT))
    t.setStyle(TableStyle(st))
    return t


def box(title, text):
    t = Table([[Paragraph('<b>%s</b> %s' % (title, text), NOTE)]], colWidths=[180 * mm])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), LIGHT), ('LEFTPADDING', (0, 0), (-1, -1), 7),
                           ('RIGHTPADDING', (0, 0), (-1, -1), 7), ('TOPPADDING', (0, 0), (-1, -1), 5),
                           ('BOTTOMPADDING', (0, 0), (-1, -1), 5), ('LINEBEFORE', (0, 0), (0, -1), 2.2, NAVY)]))
    return t


def footer(c, d):
    c.saveState()
    c.setFont('DV', 7.5)
    c.setFillColor(GREY)
    c.drawString(15 * mm, 9 * mm, 'Piano di trading e procedimento - 26/12/2026')
    c.drawRightString(195 * mm, 9 * mm, 'pag. %d' % d.page)
    c.restoreState()



def regime_table():
    import csv
    rows = list(csv.DictReader(open('/home/user/GITHUB/report/ALLINEA_TABELLA_UNICA_PER_REGIME_2026-12-21.csv', encoding='utf-8'), delimiter=';'))
    excl = {'Reaper v1 (Wim)', 'MaxBotOro v2', 'Phantom v2', 'DayGoldie (fuori flotta)'}
    mk = {'XAUUSD H1/D1': 'Oro', 'XAUUSD': 'Oro', 'TSLAD_T': 'Tesla', 'NASUSD_F_T': 'Nasdaq', 'US30F_T': 'Dow', 'USDJPY': 'USDJPY', 'GBPUSD': 'GBPUSD', '225JPY': 'Nikkei'}
    nostro = {'GoldenArtu P3': 'GoldenArtu (nostro)', 'GoldenZoe V2 (venerdi)': 'GoldenZoe V2 (nostro)', 'GoldichiClau v3.10': 'GoldichiClau v3.10 (nostro)', 'ClauBigben': 'ClauBigben (nostro)'}
    out = [['EA', 'Mercato', 'Rialzo PF (n)', 'Ribasso PF (n)', 'Laterale PF (n)', 'Anni ostili ≥ 1,10']]
    def key(r):
        e = r['esito_ostili']
        return 0 if e.startswith('regge') or e.startswith('si') else (1 if e.startswith('NO') else 2)
    rows = [r for r in rows if r['ea'] not in excl]
    for r in sorted(rows, key=key):
        e = r['esito_ostili']
        v = ('sì*' if 'riserva' in e else 'sì') if key(r) == 0 else ('NO' if key(r) == 1 else 'n/g')
        nm = nostro.get(r['ea'], r['ea'])
        rib, lat = r['ribasso_PF_n'], r['laterale_PF_n']
        if r['ea'] == 'ZoeNikkey':
            rib, lat = rib + '*', lat + '*'
        out.append([nm, mk.get(r['mercato'], r['mercato']), r['rialzo_PF_n'].replace('.', ','), rib.replace('.', ','), lat.replace('.', ','), v])
    return tab(out, [38, 18, 30, 30, 30, 24])


S = []
# ---------------------------------------------------------------- copertina
S += [Spacer(1, 38 * mm), p('Piano di trading e procedimento', TT),
      p('Come costruiamo i nostri EA (Expert Advisor) unici: dal'
        ' primo dato al portafoglio. Metodo, risultati misurati, limiti e domande per Emiliano', ST),
      Spacer(1, 6 * mm),
      p('Per: Emiliano &nbsp;&nbsp;|&nbsp;&nbsp; Da: Claudio &nbsp;&nbsp;|&nbsp;&nbsp; Data: 26/12/2026 (aggiornamento del piano del 21/12)', B),
      p('Documento di sintesi preparato con l\'aiuto di un assistente di analisi. Ogni numero viene da report del nostro archivio'
        ' di lavoro (circa 2.800 modifiche registrate e oltre 990 report). Dove una misura non esiste è scritto NON MISURATO.', B),
      Spacer(1, 8 * mm),
      box('Come leggere questo piano.',
          'Le cifre di profit factor (PF = guadagni lordi / perdite lorde) vengono da backtest, non da guadagni reali: dicono quanto'
          ' un sistema avrebbe reso nel passato con regole dichiarate. Non c\'è nessuna indicazione su lotti, taglie o acquisti.'
          ' Il piano è in modalità «misure e domande»: dice cosa abbiamo fatto, cosa è risultato e cosa chiediamo a te.'),
      Spacer(1, 6 * mm),
      box('Dove siamo.',
          'Ho allineato i test per regime di mercato (rialzo, ribasso, laterale) su oro e sulle principali gambe non oro, e ho ricalcolato il PF '
          'con lo slippage misurato su esecuzioni vere. Le gambe sull\'oro sono molte ma correlate fra loro e quelle intraday perdono molto con lo slippage; '
          'le gambe su altri mercati (Dow, Nasdaq, USDJPY, GBPUSD, Tesla, Nikkei) sono più solide ma provate su finestre corte e con indici in rialzo. '
          'Due candidati nuovi (Apple, petrolio) sono ancora deboli. Nessuna fretta, nessun limite di giorni.'),
      PageBreak()]

# ---------------------------------------------------------------- 1
S += [p('1. In breve', H1)]
S += bl([
    '<b>Obiettivo:</b> una flotta di 6-7 EA scorrelati, in cui almeno uno (meglio i più pesanti) è <b>scritto da noi da zero</b>,'
    ' con rischio contenuto e tutte le protezioni attive (chiusura del venerdì, stop di sicurezza, blocco sulla perdita giornaliera).',
    '<b>Metodo:</b> ogni idea passa da regole scritte <i>prima</i> di vedere i numeri (cancelli e previsioni), da test su più periodi,'
    ' da un contatore delle prove e da un controllo con ingressi casuali. Le soglie non si abbassano dopo aver visto i risultati.',
    '<b>Esito onesto:</b> la maggior parte delle idee è stata scartata. Dove un vantaggio esiste è piccolo, spesso concentrato'
    ' sull\'oro in rialzo del 2024-26, e si assottiglia con costi e slippage reali.',
    '<b>Che cosa vuol dire «EA unico»:</b> abbiamo misurato che cambiare i parametri di un set già pubblicato (anche del 20%) <b>non'
    ' rende i trade diversi</b>: gli ingressi in comune restano 80-99%. L\'unicità vera la danno (a) il codice scritto da noi e'
    ' (b) portafogli con miscele diverse. I capitoli 3-8 spiegano tutto il percorso.',
])
S += [Spacer(1, 3 * mm), tab([
    ['Misura', 'Valore', 'Fonte'],
    ['Periodo di lavoro', 'dal 26/07/2026 al 26/12/2026 (circa 22 settimane)', 'registro delle modifiche'],
    ['Report di analisi scritti', 'oltre 990 (circa 1.900 file di lavoro)', 'conteggio file'],
    ['Passate di backtest preparate', 'circa 3.300 righe di lavoro in 123 file di passate (alcune preparate e non lanciate)', 'file delle passate'],
    ['Set e strategie raccolte da gruppi e pacchetti', '1.466 file, 741 distinti, 443 gruppi di strategie', 'inventario'],
    ['Idee di famiglie provate e chiuse senza candidati', 'oltre 55 (vedi capitolo 13)', 'report'],
    ['EA scritti da zero ora in uso o in osservazione', '4 (+ 1 famiglia di EA generati dalla Factory)', 'cap. 4-5'],
    ['Set nostri su un motore commerciale di terzi', 'oltre 35 set, con 3 profili ciascuno', 'cap. 8'],
], [62, 83, 35]), Spacer(1, 3 * mm),
    box('Novità dal 21/12.',
        '(1) <b>Regimi:</b> aggiunti LoryDaq (cade negli anni ostili: 0,94), ClauBigben (regge i tre regimi), YenZoe (ora copre il ribasso 2008-10) e i Tesla nel laterale 2018. '
        '(2) <b>Slippage reale misurato</b> (oro: 1,95 USD/oncia in ingresso su 8 esecuzioni) e PF ricalcolato set per set: 6 set robusti (indici e Tesla), 8 sensibili, 10 che degradano (oro intraday). '
        '(3) <b>Monte Carlo</b> con lo slippage misurato in quattro finestre, e <b>giorno peggiore insieme</b> con equity al minuto fino a 10 gambe. '
        '(4) <b>Nuovi candidati o chiusure:</b> DowMax (Dow D1 solo short) e LoryDaq (Nasdaq) in flotta; petrolio e Apple candidati deboli; chiusi i motori ORB del fornitore, Mida/Midas 5, Easy Trend, Luna e Stability, i pacchetti di indici USA. '
        '(5) <b>Oro nel laterale:</b> nessun filtro e nessuna copertura (hedge) migliora. (6) <b>Ritardo di esecuzione</b> provato su 14 set: effetto trascurabile, con un solo trade che sposta un test.'),
    PageBreak()]

# ---------------------------------------------------------------- 2
S += [p('2. Il processo, passo per passo', H1),
      p('Ogni famiglia di strategie percorre gli stessi passi. Il punto chiave: <b>le regole di giudizio si scrivono prima</b>,'
        ' così non si può «scegliere» il risultato dopo.'),
      tab([
          ['Passo', 'Cosa si fa', 'Perché'],
          ['1. Fonte', 'Idea dal corso, da lezioni trascritte, da gruppi e pacchetti di set, o proposta dai nostri strumenti.',
           'Capire subito se le regole sono complete. Se mancano stop o target la strategia è «discrezionale» e non si testa.'],
          ['2. Criteri e previsioni', 'Si scrive un file con i cancelli (PF minimo, numero di operazioni, anni positivi, drawdown) e '
           'con la probabilità che attribuiamo ai possibili esiti.', 'Evita di cambiare giudizio dopo aver visto i numeri. Le previsioni sbagliate sono dichiarate.'],
          ['3. Simulatore veloce (Python)', 'Dati a 1 minuto, centinaia di celle in pochi minuti, costi realistici.',
           'Scarta in fretta le famiglie senza vantaggio.'],
          ['4. Tester MT5', 'Il set vero sul motore vero, su più finestre di anni; poi su tick reali dove esistono.',
           'Conferma che l\'implementazione fa ciò che dice il simulatore.'],
          ['5. Controlli', 'Ingressi casuali (il vantaggio batte il caso?), plateau (i parametri vicini reggono?), costi doppi, '
           'senza i 3 trade migliori, per anno.', 'Un PF alto da pochi trade o da un parametro fortunato non è un vantaggio.'],
          ['6. «Si può migliorare?»', 'Ogni scartato passa dal triage: leve una alla volta, scelte sul periodo di costruzione e '
           'giudicate sul periodo seguente.', 'Non chiudiamo una strategia senza averla provata a rinforzare in modo onesto.'],
          ['7. Versione per i conti', 'Chiusura del venerdì, stop di sicurezza, lotto fisso da un obiettivo di drawdown, tre profili '
           '(PROP, MEDIO, ALTO), nome e magic propri.', 'Un EA da usare non è lo stesso programma del test.'],
          ['8. Portafoglio', 'Correlazioni, giorno peggiore insieme, simulazioni con limiti di perdita giornaliera e totale.',
           'Contano le combinazioni, non il singolo EA.'],
      ], [34, 78, 68]), Spacer(1, 3 * mm),
      p('Le finestre di tempo', H2),
      tab([
          ['Finestra', 'Anni', 'Uso'],
          ['IS (in campione)', '2004-2014', 'Si sceglie qui'],
          ['OOS (fuori campione)', '2015-2022', 'Si giudica qui'],
          ['Hold-out (HO)', '2023-2026', 'Si apre una volta sola'],
          ['Tick reali', '2025-01 → 2026-11', 'Conferma con esecuzione realistica'],
          ['Anni di regime', '2013 e 2015 (oro in calo), 2018 e 2022 (laterale), 2020 e 2025 (rialzo)', 'Vedere se regge quando il mercato non sale'],
      ], [40, 85, 55]), Spacer(1, 3 * mm),
      box('Contatore delle prove.',
          'Più celle si provano, più è probabile trovarne una buona per caso. Ogni famiglia riporta quante prove ha consumato '
          '(per esempio 239 nella nostra Factory, 252 sulle idee nuove sull\'oro del 30/11) e il controllo con ingressi casuali '
          'pesa di più man mano che il contatore sale.'), PageBreak()]

# ---------------------------------------------------------------- 3
S += [p('3. Come si ottiene un EA «unico»: tre strade', H1),
      p('Abbiamo provato tre modi di avere EA propri. Ognuno ha un costo diverso e dà un tipo diverso di unicità:'),
      tab([
          ['Strada', 'Cosa è', 'Unicità dei trade', 'Stato'],
          ['A. Scritti da zero', 'Codice MQL5 nostro, regole scritte da noi e verificate in Python e nel tester.',
           'Totale: nessun altro ha lo stesso codice né le stesse regole.', '4 EA in uso o in osservazione (cap. 4)'],
          ['B. Factory', 'Generatore di EA da «blocchi» (ingressi, filtri, uscite) con un tribunale che applica i cancelli da solo.',
           'Totale per le specifiche nuove, ma finora nessuna famiglia nuova ha passato i cancelli.', '3 lotti chiusi, 0 candidati (cap. 5)'],
          ['C. Set nostri su un motore commerciale', 'Un motore di breakout di terzi esegue strategie descritte da file di impostazioni (set): '
           'partiamo da set pubblicati e li facciamo nostri (nome, magic, commento, lotti, protezioni).',
           'Solo parziale: identità e protezioni cambiano; <b>gli ingressi restano gli stessi del set di partenza</b>.',
           'Oltre 30 set nostri (cap. 8)'],
      ], [31, 62, 53, 34]), Spacer(1, 3 * mm),
      p('Il test dell\'unicità (strada C)', H2),
      p('Per sapere se un set «nostro» produce davvero operazioni diverse dall\'originale abbiamo misurato la quota di ingressi'
        ' in comune (stessa direzione entro 5 minuti):'),
      tab([
          ['Cambio fatto al set', 'Prove', 'Ingressi in comune con l\'originale', 'Esito'],
          ['Parametri ±20% (7-10 parametri alla volta)', 'oltre 10 famiglie', '80-99%', 'Robustezza, non unicità'],
          ['Cambi strutturali (distanza dei pivot, countback, timeframe della struttura, offset d\'ingresso, '
           'distanza minima, combinazioni)', '2 famiglie (Nasdaq: 12 varianti; USDJPY D1: 9 varianti)',
           'mediana 78% e 90% / 78%', '0 su 21 varianti sono «uniche» (≤30% in comune) e con PF ≥ 1,20'],
          ['Modalità d\'ingresso «rottura e ritorno» (limit dopo la rottura)', '3 prove su Nasdaq', '65-82% (entro 5 min); 95-99% (entro 1 ora)',
           'Nessuna variante unica'],
          ['Varianti ±20% su petrolio, Dow D1 e Nasdaq H1 (nuove)', '3 famiglie, 18 varianti', 'mediana 73% (petrolio), 92-96% (Dow D1), 62-89% (Nasdaq)',
           'Nessuna variante unica'],
      ], [60, 38, 42, 40]), Spacer(1, 3 * mm),
      box('Conclusione.',
          'Un set di terzi con parametri cambiati o con una struttura diversa continua a prendere gli stessi livelli di mercato. '
          'La via solida è avere <b>EA scritti da noi come spina dorsale</b> e usare i set trasformati solo come complemento, '
          'costruendo per ogni conto <b>miscele diverse</b>.'), PageBreak()]

# ---------------------------------------------------------------- 4
S += [p('4. Strada A: gli EA scritti da zero', H1),
      p('Per ognuno: l\'idea, le regole, come è stato costruito e che cosa abbiamo misurato. Tutti gli EA nascono con codice nostro'
        ' (sorgente nell\'archivio, con data, numero magic e report dei test).'),
      tab([
          ['EA', 'Idea e regole', 'Come è stato costruito', 'Cosa abbiamo misurato'],
          ['<b>GoldenZoe</b><br/>oro H4, solo long',
           'Rottura del massimo del canale di 55 barre (filtro EMA di trend); stop 3 ATR; trailing 3 ATR (chandelier); una posizione per volta.',
           'Famiglia scelta dopo aver provato il trend D1 su 33 mercati: l\'unico con vantaggio è l\'oro (e, più debole, argento/Bitcoin). '
           'Griglia piccola; poi scritto in MQL5; poi versione con chiusura del venerdì (v1.14).',
           'Simulatore 2004-26: PF IS 1,35 / OOS 1,74 (381 operazioni, costi inclusi); plateau 26/26; costi doppi 1,28; '
           'batte gli ingressi casuali (PF 1,52 contro 1,23, 98° percentile). Il 49-57% delle operazioni attraversa il weekend: con chiusura '
           'del venerdì PF 1,32-1,39 e rendimento annuo -16/-24%.'],
          ['<b>GoldenArtu</b><br/>oro, intraday',
           'Il giorno dopo una compressione (range di ieri &lt; 0,8 ATR): due ordini stop sul pivot, uno long e uno short; stop 1 ATR, target 3R; '
           'chiusura a fine giornata.',
           'Nata dal motore di breakout giornaliero nostro: la prima famiglia (108 celle) era sotto soglia; la seconda, con il filtro di compressione, '
           'passa (45/64 celle). Il filtro fa la differenza: PF IS da 1,33 a 2,00.',
           'Simulatore 2004-26: PF IS 2,04 / OOS 1,70 / HO 2,39 (346 operazioni, circa 15 l\'anno, 20 anni su 23 positivi). A tick reali BCM: 30 operazioni, '
           'PF 2,38 (senza i 3 migliori 1,25). Non si trasferisce a indici (PF 0,70-1,02) né al forex (0 su 10).'],
          ['<b>ClauBigben</b><br/>GBPUSD H4',
           'Ritracciamento RSI(14) 30/70 nel verso del trend giornaliero (EMA200); stop 2 ATR, target 1R, uscita a tempo (18 barre); niente ingressi alle 12:00 server.',
           'Famiglia nata dalla Factory (lotto 2) che aveva dato quasi-passate; il simulatore aveva un errore di anticipo del filtro D1 (vedi cap. 5): '
           'rimisurato col tester prima di tenerlo.',
           'Tester: PF 1,26 / 1,46 / 1,40 (IS / OOS / HO); a tick 38 operazioni PF 1,19. Rango sugli ingressi casuali 98 contro 98,6 richiesto: '
           '<b>candidato in osservazione</b>, non promosso.'],
          ['<b>GoldichiClau</b><br/>oro H1, solo long',
           'Incrocio Tenkan/Kijun (Ichimoku) con stop ATR; uscita sull\'incrocio opposto.',
           'EA del nostro archivio, rimisurato e portato alla v3.10 (chiusura del venerdì e stop ingressi). 8 leve di miglioramento provate: '
           'nessuna adottata con le regole scritte. Break-even e trailing: 6 varianti e una griglia di 32 celle (attivazione da +0,75R a +3R), tutte scartate.',
           'Tick 2024-26: PF 1,53 (1,41 con chiusura del venerdì); 2004-14 con swap ripesato 1,42; 17 anni su 23 positivi. Debole quando l\'oro non sale; '
           'drawdown alto per cui il profilo è basso; correlazione 0,44-0,49 con GoldenZoe.'],
      ], [27, 49, 50, 54]), Spacer(1, 3 * mm),
      p('Che cosa NON ha funzionato nelle strade da zero sull\'oro', H2),
      p('Short di GoldenZoe (12 + 72 celle, 0 passano), gap dell\'oro (72 celle, 0), compressione H1/H4 (32 celle, 0), pullback nel trend (64 celle, 0): '
        '<b>252 prove, 0 candidati</b>. Nel laterale abbiamo provato anche 11 filtri (regime, ora, serie di perdite) e 30 varianti di copertura (hedge): '
        'nessun miglioramento in entrambi i periodi. Dall\'oro vengono quindi solo le gambe già descritte, tutte correlate fra loro.'), PageBreak()]

# ---------------------------------------------------------------- 5
S += [p('5. Strada B: la Factory (generatore di EA)', H1),
      p('Per non scrivere ogni EA a mano abbiamo costruito una «fabbrica» in cinque moduli. L\'idea: descrivere un EA con una specifica '
        '(ingresso + filtro + uscita), generare il codice, provarlo in Python e nel tester e lasciare il verdetto a un tribunale con cancelli fissi.'),
      tab([
          ['Modulo', 'Che cosa fa'],
          ['1. Blocchi', 'Ingressi (canale, RSI, IBS, z-score, spinta), filtri (trend EMA, volatilità, giorno, compressione, ora), uscite (stop, trailing, target, tempo, chiusura del venerdì).'],
          ['2. Generatore MQL5', 'Dalla specifica scrive il codice. Rifiuta specifiche senza stop, con più di 6 parametri liberi, con magic duplicato, martingala o griglia.'],
          ['3. Runner', 'Prepara le passate per il tester MT5 con ripresa da dove si era fermato e archivio dei risultati.'],
          ['4. Tribunale', 'Cancelli automatici: PF in campione e fuori campione, numero di operazioni, anni positivi, costi doppi, plateau dei parametri vicini, '
           'ingressi casuali (soglia dura per i sistemi «a pattern»), contatore delle prove.'],
          ['5. Portafoglio', 'Correlazioni e simulazioni con i limiti dei conti. Più uno «scudo» nel codice che blocca gli ingressi quando si avvicina il limite di perdita.'],
      ], [36, 144]), Spacer(1, 3 * mm),
      p('Come l\'abbiamo collaudata: due piloti', H2),
      bl(['<b>GoldenZoe riprodotto dalla Factory</b> doveva essere promosso: lo è stato (identico al centesimo nel periodo fuori campione; 98,5% degli ingressi in comune nel primo).',
          '<b>Una strategia nota per non funzionare</b> (IBS giornaliero sul Nasdaq) doveva essere scartata: lo è stata (PF in campione 1,07, anni positivi 50%).']),
      p('Che cosa ha prodotto', H2),
      tab([
          ['Lotto', 'Famiglia', 'Celle', 'Esito'],
          ['1', 'Canale (Donchian) H4 su 10 cross forex + Nasdaq + S&amp;P', '24', '2 promosse (GBPUSD/JPY) ma nessun\'altra coppia conferma: 0 candidati'],
          ['2', 'Pullback RSI H4 nel trend D1', '12', '0 promosse; GBPUSD diventa ClauBigben dopo la correzione'],
          ['3', 'Z-score, spinta e RSI su H1 (13 mercati), ora del giorno con walk-forward', '17', '0 candidate: l\'unico effetto vivo (l\'ora) vale 1,10-1,15 lordo ma il costo lo porta a 0,81-0,94'],
          ['Campagna dei 3 agenti', 'Migliorare i deboli, indici D1, forex e materie prime', 'oltre 60', '0 candidati. Un «risultato» su indici D1 (NR7) era un artefatto dell\'apertura ufficiale'],
      ], [20, 82, 14, 64]), Spacer(1, 3 * mm),
      box('Lezione imparata (errore trovato dal confronto col tester).',
          'Il simulatore usava la chiusura del giorno stesso per un filtro su un timeframe più alto: un anticipo che regalava un vantaggio che non c\'era '
          '(GBPUSD sembrava PF 1,47, nel tester 1,08). Da allora: <b>prima di fidarsi di una famiglia, si confrontano le operazioni una per una con il tester</b>.'),
      PageBreak()]


# ---------------------------------------------------------------- 6 triage
S += [p('6. Il triage: «si può migliorare?»', H1),
      p('Regola fissa: <b>nessun EA o famiglia viene chiuso per PF insufficiente senza passare dal triage</b>. È una routine in quattro passi '
        'che cerca di rinforzare una strategia debole in modo onesto, senza «ritoccare finché torna».'),
      tab([
          ['Passo', 'Cosa fa', 'Regola anti-inganno'],
          ['1. Diagnosi', 'Scompone il risultato: PF lordo contro costi, long contro short, ora del giorno, giorno della settimana, per anno. Dice se il problema è '
           'il segnale (lordo vicino a 1) o i costi (lordo buono, netto no).', 'Se il lordo è già ≤ 1 non esiste leva che salvi la strategia.'],
          ['2. Kill-switch tra periodi', 'Ogni leva (togliere un\'ora, un filtro di trend, un lato, un tipo di uscita) si sceglie sul periodo di costruzione e si giudica '
           'su quello seguente.', 'Serve un miglioramento in entrambi, con almeno 100 operazioni fuori campione; l\'hold-out non si usa per scegliere.'],
          ['3. Ottimizzazione', 'Solo per chi supera il passo 2: griglia piccola dei parametri sul tester MT5.', 'Non ancora automatizzato (nessun EA l\'ha richiesto).'],
          ['4. Verdetto', 'Plateau dei parametri vicini, costi doppi, drawdown contro i limiti dei conti, ingressi casuali (soglia dura per i sistemi «a pattern», '
           'bandiera per quelli di trend). Esiti: SALVATO, SCARTATO, oppure «baseline buona, nessuna leva».', 'Il contatore delle prove alza l\'asticella man mano che si provano più leve.'],
      ], [34, 88, 58]), Spacer(1, 3 * mm),
      p('Che cosa è successo nei casi veri', H2),
      tab([
          ['Candidato', 'Diagnosi / leve provate', 'Verdetto'],
          ['GoldenZoe', 'PF in campione 1,35 / fuori campione 1,74, plateau 26/26, costi doppi 1,28, drawdown totale 4,8% a rischio 0,5%.', 'SALVATO (nessuna leva da adottare)'],
          ['Breaking Band v4.2, Bulge, Golden Cross H4', 'Lordo ≈ 1 o negativo; le leve non portano il PF fuori campione sopra 1,05 con operazioni sufficienti.', 'SCARTATI con motivazione'],
          ['Factory lotto 1 (canale H4 forex)', 'Solo togliendo il 35% dei trade o scegliendo una coppia; la coppia promossa poi cade nell\'hold-out (0,79-0,94).', 'Nessun candidato'],
          ['GoldichiClau (8 leve), LoryXau (20 leve), US100_4 (22 leve), Oil14 (20 leve), BK_TSLA (20 leve), ScalpTommy (break-even)',
           'Qualche leva migliora il PF nel periodo di scelta ma non in quello nuovo; un caso su 20 «migliora» comunque per caso.', 'Nessuna leva adottata'],
          ['Tesla «volatilità su ATR giornaliero» (set di terzi)', 'Il laterale 2018 (PF 0,73 su 33 operazioni) è compatibile col caso (probabilità 11%); tre leve di regime causali non lo risolvono; il 2024-25 vive di 13 operazioni notturne.', 'Non candidato'],
          ['Petrolio, set P19 (WTI, H1)', 'Leve: solo short, togliere le ore deboli; nessuna con almeno 100 operazioni fuori campione (tutte nel 2026).', 'Candidato debole, nessuna leva'],
          ['GoldichiClau, break-even e trailing', 'Griglia di 32 celle: più presto lo stop va in pari, più costa (netto 16-83% della base); da +2,5R non costa ma protegge poco.', 'Nessuna adozione'],
          ['Easy Trend (EA del corso, forex)', 'La leva «niente ingressi alle ore 9-10» sembrava dare PF 1,34 su un mercato; su 4 mercati nuovi peggiora (0,97 → 0,92).', 'Chiuso'],
          ['Breakout giornaliero oro (nostro, famiglia 1)', 'Vantaggio piccolo e regolare ma sotto soglia; aggiunto un filtro di compressione scelto sul periodo di costruzione.', 'Diventa GoldenArtu (famiglia 2) e passa'],
      ], [52, 88, 40]), Spacer(1, 3 * mm),
      box('Lezione.',
          'Il triage serve più a <b>non ingannarsi</b> che a trovare miglioramenti: nella grande maggioranza dei casi le leve funzionano solo sul periodo in cui sono state scelte. '
          'Le poche che sopravvivono sono quelle che migliorano anche il periodo successivo e restano stabili cambiando poco il parametro.'), PageBreak()]

# ---------------------------------------------------------------- 7 web
S += [p('7. La ricerca: web, forum, corso e revisioni esterne', H1),
      p('Le idee non vengono tutte da noi. Le cerchiamo in cinque fonti e le trattiamo con regole diverse a seconda di quanto sono verificabili.'),
      tab([
          ['Fonte', 'Come la usiamo', 'Come la trattiamo'],
          ['Corso e lezioni (PDF, webinar, circa 220 ore di live trascritte)', 'Trascrizione, ricerca per parola chiave, fotogrammi solo dei minuti segnalati, scheda delle regole: detta / mostrata / dedotta / mancante.',
           'Si testa solo ciò che è completo. Dove manca stop, target o orario si chiede a te (cap. 14).'],
          ['Gruppi di utenti (Discord e Telegram)', 'Lettura in sola lettura con un assistente nel browser, per canale e per data; elenco degli allegati; inventario dei set per parametri e codice di controllo.',
           'Il PF dichiarato è un racconto, non una misura: viene rifatto nel nostro tester con criteri scritti prima.'],
          ['Letteratura e ricerche sul web', 'Sulla validazione (soglia t &gt; 3 per le scoperte, probabilità di overfitting del backtest, numero minimo di anni in base al numero di prove, '
           'confronto con ingressi casuali, plateau, walk-forward) e su idee dei siti di ricerca (momentum nei primi e ultimi 30 minuti, gap, IBS, RSI(2)).',
           'Le fonti secondarie sono marcate «non verificate»; le idee passano dal simulatore con criteri scritti prima. Tutte chiuse: gli effetti del passato sono decaduti.'],
          ['Regole delle società di trading', 'Lettura dei testi ufficiali e risposte scritte del supporto, con data e citazione.',
           'Le testimonianze di utenti non sono regole; ogni cambio è confermato per iscritto prima dell\'uso.'],
          ['Revisioni esterne', 'Un\'altra IA ha rivisto il quadro degli EA: ogni obiezione è stata confrontata coi dati (la maggior parte fondata: flottante non misurato, sovrapposizione fra i set, sensibilità agli orari).',
           'Ogni obiezione fondata ha generato un test nuovo.'],
      ], [48, 80, 52]), Spacer(1, 3 * mm),
      p('Che cosa abbiamo imparato dalla ricerca', H2),
      bl(['<b>I risultati dichiarati sono quasi sempre sul periodo di costruzione</b> o scelti guardando un solo anno (spesso il 2025-26 con l\'oro in rialzo).',
          '<b>Lo stesso set rende molto diversamente da un broker all\'altro</b>: un set oro con PF 3,39 su un broker e 0,95 su un altro; un confronto di 131 coppie di operazioni dà +15,5% contro -10,6%.',
          '<b>Il tester a 1 minuto gonfia i set veloci</b>: lo ha confermato anche un utente a tick reali (USDJPY +288 contro +1.084 a 1 minuto).',
          '<b>Gli effetti di mercato noti decadono</b>: il momentum dei primi e ultimi 30 minuti esisteva nel 2011-14 (PF lordo 1,16-1,23) e dal 2015 non c\'è più.',
          '<b>Popolarità non è prova</b>: i set più usati nei gruppi sono anche quelli che rischiano di produrre le stesse operazioni su molti conti.',
          '<b>Un altro fornitore di dati cambia il risultato:</b> sul petrolio, con 15 anni di storico di un secondo fornitore, 4 set su 6 riproducono il feed del broker, ma orologio e sessioni diverse spostano gli ingressi di 1-1,5 ore.']),
      PageBreak()]

# ---------------------------------------------------------------- 8 set
S += [p('8. Strada C: dai set pubblicati ai set nostri', H1),
      p('Un motore commerciale di breakout esegue strategie diverse descritte da file di impostazioni. Nei gruppi di utenti ne circolano migliaia. '
        'Noi non li usiamo come sono: li inventariamo, li misuriamo e solo i promossi diventano set nostri.'),
      p('Il procedimento', H2),
      tab([
          ['Passo', 'Cosa facciamo', 'Cancello (scritto prima)'],
          ['1. Raccolta', 'Archivio delle impostazioni e dei report pubblicati; confronto per parametri e non solo per nome (741 distinti).', '–'],
          ['2. Replica', 'Il set com\'è, su tick reali 2025-26 e su blocchi storici a 1 minuto (2004-11, 2012-19, 2020-26).',
           'PF ≥ 1,20 nei blocchi, tick ≥ 1,15 con abbastanza operazioni, rapporto tick/1 minuto ≥ 0,75'],
          ['3. Anni di regime', 'Anni con oro in calo o laterale (2013, 2015, 2018, 2021, 2022).', 'PF anni ostili ≥ 1,10, ≥ 5 anni su 7 positivi'],
          ['4. Varianti ±20%', 'Controllo + 6 varianti congiunte: si guarda se il vantaggio è un plateau o un punto fortunato.', 'Famiglia promossa se almeno 4 su 6'],
          ['5. Leve', 'Un parametro alla volta, ±20%, giudicando sul periodo successivo.', 'Nessuna adozione dal solo periodo di scelta'],
          ['6. Set PROP / MEDIO / ALTO', 'Cambiano solo identità e protezioni: nome, magic, commento, lotto fisso, stop di sicurezza, chiusura del venerdì.',
           'Drawdown su 80.000 entro 0,7-1,3 volte l\'obiettivo 3 / 6 / 10%'],
          ['7. Verifica del lotto reale', 'In alcuni set il lotto scala con il saldo o con il prezzo: si misura il volume vero degli ordini.',
           'Volume reale = quello scritto nel set'],
          ['8. Venerdì e festivi', 'Nessuna posizione nel weekend; i festivi con chiusura anticipata gestiti da un controllo a calendario.', '0 operazioni nel weekend salvo festivi'],
      ], [31, 90, 59]), Spacer(1, 3 * mm),
      p('I set nostri nati da questo percorso', H2),
      tab([
          ['Mercato', 'Set nostri (nome, profili PROP / MEDIO / ALTO)', 'Lettura'],
          ['Oro', 'GoldenCla, GoldenMax, GoldenTommy, GoldenLory, GoldenNiky, GoldenEmily; ArtuGolden, ZoeGoldie, StefyGold, GoldHarbor, MaxGold, ClauOro; LoryXau, EmilyXau; GinoLeoPro e GinoLeoRush',
           'Quasi tutti passano i cancelli nei blocchi storici; correlazione fra loro 0,4-0,6 (una sola famiglia di fatto). Su alcuni il PF scende molto con slippage reale (vedi cap. 9).'],
          ['Dow', 'DowCla, ScalpTommy, DowMax (D1, solo short)', 'Scorrelati dall\'oro (correlazione ≤ 0,23 sui profitti realizzati); PF 1,3-2,8; DowMax chiude in giornata, PF 1,7-2,3 ma quasi tutto 2026; un\'unica operazione ha spostato un test (stop stretto con ritardo).'],
          ['USDJPY D1', 'YenZoe', 'PF 2,10 su 2020-26 ma in calo dal 2024; scorrelato dall\'oro.'],
          ['Nasdaq', 'NasLory, LoryDaq', 'NasLory: PF 1,56 su 2024-26, 0,78 su 2013-15 (storico importato). LoryDaq: tick 1,58, ma negli anni ostili 0,94 (con barre riscalate al livello recente 1,18); stesso mercato di NasLory (0,57 mensile).'],
          ['Nikkei', 'ZoeNikkey', 'PF 1,25 (tick 1,38); set in gran parte in campione.'],
          ['Tesla', 'KiraTsla, ArtùTsla, JackTsla', 'Con lo spread misurato in sessione (0,08%) passa JackTsla; ArtùTsla manca di 0,002 ma regge i tre regimi; chiusura giornaliera obbligatoria.'],
          ['Apple (in osservazione)', 'AppleLory (ex AAPP07, set di terzi)', 'Orologio corretto: PF 1,37 su 2018-26 (1,07 con spread doppio); cade nel laterale 2020-22 (1,17); long 1,71 contro short 0,99; scorrelato ma quasi inattivo. Tenuto in osservazione per mia decisione, non perché passi i cancelli.'],
          ['Petrolio (candidati deboli)', 'UsoilMax (famiglia WTI: P19, P24, P35)', 'PF 1,2-1,6 su 2012-26; l\'edge è di 8-26 centesimi a barile e svanisce con uno spread in più; tre candidati che passano controllo con ingressi casuali e venerdì, ma solo 14 mesi di storico sul broker.'],
          ['Altri EA commerciali con i nostri profili', 'ReapKiraGold, MaxBotOro, TommyPhantom', 'Lotto dinamico: profili ricalibrati dopo la misura; ALTO escluso su uno.'],
      ], [31, 77, 72]), Spacer(1, 3 * mm),
      box('Cosa sono davvero questi set.',
          'Strategie di terzi con identità, lotti e protezioni nostre. Sono utili come gambe del portafoglio e come banco di prova, ma non sono EA «nostri»: '
          'per questo la regola è che in ogni miscela almeno un EA sia scritto da zero e che le miscele differiscano tra un conto e l\'altro.'),
      PageBreak()]

# ---------------------------------------------------------------- 7
S += [p('9. Le protezioni e i dati', H1),
      tab([
          ['Protezione', 'Cosa fa', 'Misura / nota'],
          ['Chiusura del venerdì', 'Ogni EA chiude posizioni e ordini pendenti il venerdì sera (20:30 ora del broker di test, 21:30 sul feed delle società di trading), '
           'con blocco degli ingressi poche ore prima.', 'Costo: GoldenZoe -16/-24% di rendimento; GoldichiClau -33% di netto nel 2024-26; su Dow e USDJPY quasi nullo.'],
          ['Stop di sicurezza', 'Stop vero sul broker oltre lo stop virtuale dell\'EA.', 'Nei set misurati spesso neutro: gli ordini hanno già stop e target veri.'],
          ['Guardian', 'Blocca tutto e chiude le posizioni se la perdita giornaliera arriva al 4,7% o la perdita totale al 9,5% (soglie dentro quelle tipiche).',
           'Simulato: non scatta mai con miscele moderate; protegge dal giorno-disastro, non dal logoramento.'],
          ['FestiviGuard', 'Chiude e cancella gli ordini nei giorni a mercato ridotto (vigilie, Natale, Capodanno, giovedì prima di Pasqua, Black Friday).',
           'Copre 47 su 49 giorni anomali misurati su 2022-26.'],
          ['Scudo del Factory', 'Blocca gli ingressi quando il margine residuo è inferiore al rischio per operazione.', 'Collaudato nel tester su tre scenari.'],
          ['Controllo dei set consegnati', 'Confronta riga per riga il set caricato con quello provato.', 'Ha già trovato un set con rischio diverso da quello testato.'],
          ['Filtro news', 'Esteso e MISURATO sulle operazioni vere (NFP, inflazione, banche centrali): <b>non alza il PF</b> e costa netto; '
           'chiudere prima delle notizie distrugge i trend.', 'Non integrato in nessun EA. Il suo scopo vero (slippage e gap) non è misurabile nel tester.'],
      ], [31, 85, 64]), Spacer(1, 3 * mm),
      p('Dati e trappole', H2),
      bl(['<b>Oro:</b> storico a 1 minuto 2004-2026; la riga aggregata alle 00:00 con volumi enormi va scartata (crea spike falsi di decine di dollari).',
          '<b>Indici USA:</b> orari diversi da feed a feed (apertura 14:30 d\'estate e 13:30 nelle settimane di scarto; a New York sempre 09:30): si diagnostica ogni volta.',
          '<b>Swap:</b> lo swap di oggi su un oro a 400 dollari falsa gli anni vecchi: si ripesa con uno swap percentuale. Cripto con swap di circa 30% annuo sul valore: escluse per posizioni di giorni.',
          '<b>Slippage:</b> misurato su esecuzioni vere: sull\'oro con ordini stop circa 2 dollari per oncia in ingresso (media 1,95 su 8 esecuzioni); il tester non lo simula nemmeno con ritardo di esecuzione. '
          'Set con guadagno medio piccolo per operazione (due set oro) passano da PF 2,0 a circa 1,3 a tick e non reggono a 1 minuto.',
          '<b>Contratto e lotto:</b> lo stesso simbolo ha contratti diversi tra broker (es. un indice con contratto 1 invece di 10): il lotto si verifica sul primo ordine.']),
      p('Slippage misurato e PF ricalcolato', H2),
      p('Su 92 esecuzioni vere in tre settimane: ingressi sull\'oro con ordini stop in media <b>1,95 USD/oncia</b> (mediana 0,90; di cui 0,91 di gap al primo tick e 1,04 di mossa fino all\'esecuzione; '
        'ritardo mediano 1,35 s), indici USA 1,3 punti, uscite con stop sull\'oro 0,32. Il tester a tick ne include circa 0,5 e <b>non cambia con il ritardo di esecuzione</b> '
        '(prove da 50 a 1000 ms su 14 set: PF entro -5%, con un\'eccezione dovuta a un solo trade). Abbiamo ricalcolato operazione per operazione il PF dei set MEDIO in tre scenari: '
        'A = tester, B = slippage medio misurato, C = 90° percentile.'),
      tab([
          ['Classe', 'Set (PF scenario A → B → C)', 'Lettura'],
          ['Robusti (6)', 'DowCla 2,38 → 2,30 → 2,19; ScalpTommy 1,48 → 1,40 → 1,35; NasLory 1,42 → 1,34 → 1,23; JackTsla 1,82 → 1,76 → 1,72; ArtùTsla 1,42 → 1,33 → 1,30; KiraTsla 1,30 → 1,25 → 1,22',
           'Indici e Tesla: guadagno per operazione ampio rispetto allo slippage'],
          ['Sensibili (8)', 'GoldenArtu 2,24 → 1,94 → 1,63; GoldenZoe 1,65 → 1,40 → 1,16; YenZoe 2,16 → 1,69 → 1,31 (slippage assunto); ArtuGolden 1,99 → 1,23 → 0,79; '
           'StefyGold 2,36 → 1,32 → 0,58; GinoLeoPro 2,08 → 1,19 → 0,69; GinoLeoRush 1,97 → 1,27 → 0,80; YenStefy 1,52 → 1,38 → 1,25',
           'Reggono a slippage medio, non al 90° percentile'],
          ['Degradano (10)', 'GoldenCla 2,21 → 0,25; GoldenMax 2,99 → 0,46; GoldenLory 1,60 → 0,42; GoldenNiky 1,62 → 0,44; GoldenEmily 2,04 → 0,67; GoldenTommy 2,03 → 1,03; '
           'ClauOro 1,59 → 0,61; EmilyXau 2,71 → 0,58; LoryXau 1,89 → 0,70; MaxGold 1,82 → 0,79',
           'Guadagno medio per operazione dello stesso ordine dello slippage (circa 2 USD/oncia)'],
      ], [24, 112, 44]),
      p('Limiti: slippage dell\'oro da 8-10 esecuzioni; USDJPY e Tesla assunti; finestre dei report non identiche; con uno scenario meno severo (slippage scalato sulla volatilità dell\'anno) '
        'l\'oro intraday resta fra 0,9 e 1,8. Lettura: finché lo slippage non è misurato su più esecuzioni, i set oro intraday con guadagno medio piccolo non vanno trattati come gambe principali.',
        ParagraphStyle('s3', parent=B, fontSize=8, textColor=GREY)),
      PageBreak()]

# ---------------------------------------------------------------- 10 classifica
S += [p('10. Classifica dei nostri EA per PF, mercati e anni testati', H1),
      p('Ogni riga riporta il mercato, i periodi in cui è stato misurato e il PF. Le finestre non sono identiche e il tester a 1 minuto non simula lo slippage: '
        'la colonna «con costi reali» sottrae quello misurato dove la stima esiste. Il PF di un backtest non è una previsione di guadagno.'),
      tab([
          ['#', 'EA / set', 'Mercato e TF', 'Anni testati', 'PF (1 minuto)', 'PF tick 2025-26', 'Con costi reali / note', 'Gruppo'],
          ['1', 'DowCla MEDIO', 'Dow, M15', '2020-26 (1 min), tick 2025-26', '2,76 (295 op)', '2,00 (103 op)', 'slippage medio 2,30; un trade con ritardo sposta il test', 'Indici USA'],
          ['2', 'GoldenArtu', 'Oro, intraday', '2004-26 (simulatore); tick 2024-26', '2,04 / 1,70 / 2,39 (IS/OOS/HO)', '2,38 (30 op)', 'slippage medio 1,94; senza i 3 migliori 1,25', 'Oro'],
          ['3', 'DowMax v2', 'Dow, D1 (solo short)', '2020-26 (1 min), tick 2025-26', '1,67 (2020-23); 1,74 (2024-26)', '2,27 (29 op)', 'poche operazioni a tick; 2024 negativo; chiude in giornata', 'Indici USA'],
          ['4', 'YenZoe MEDIO', 'USDJPY, D1', '2013-26 (+ ribasso 2008-10)', '2,10 (131 op)', '2,14 (35 op)', 'PF in calo dal 2024; slippage assunto: 1,69', 'Forex'],
          ['5', 'GoldenZoe', 'Oro, H4 (long)', '2004-26', '1,26 / 1,23 / 2,02 (IS/OOS/HO, con venerdì)', 'n/d', 'costi doppi 1,09-1,16; slippage medio 1,40', 'Oro'],
          ['6', 'GoldenEmily MEDIO', 'Oro, H1', '2013-15, 2020-26; tick 2025-26', '2,01 (704 op); 1,44 nel 2013-15', '2,65', 'slippage medio 0,67; ricalcolo a tick 1,27', 'Oro'],
          ['7', 'StefyGold', 'Oro, H1', '2013-26; tick 2025-26', '1,70 (849 op)', '2,53', 'slippage medio 1,32 (0,58 al 90° percentile)', 'Oro'],
          ['8', 'LoryDaq MEDIO', 'Nasdaq, H1', '2024-26; 2013-22 (importato)', '1,88 (261 op, senza venerdì)', '1,58 (231 op)', 'anni ostili 0,94; in flotta per mia decisione', 'Indici USA'],
          ['9', 'NasLory MEDIO', 'Nasdaq, H1', '2013-15, 2018, 2020-22, 2024-26', '1,56 (2024-26); 1,77 (2020-21); 0,78 (2013-15)', '1,25 (158 op)', 'slippage medio 1,34', 'Indici USA'],
          ['10', 'JackTsla MEDIO', 'Tesla, H4', '2021-26', '1,55 (2024-26)', 'n/d', '1,33 con spread reale', 'Azioni'],
          ['11', 'ScalpTommy v2', 'Dow, H1', '2020-26', '1,34 (2020-23); 1,46 (2024-26)', '1,47 (273 op)', 'slippage medio 1,40', 'Indici USA'],
          ['12', 'GoldichiClau v3.10', 'Oro, H1 (long)', '2004-26', '1,42 (196 op, 2024-26); 1,42 (2004-14 ripesato)', '1,41', 'ostili 1,09; n/d slippage', 'Oro'],
          ['13', 'ClauBigben', 'GBPUSD, H4', '2005-26', '1,26 / 1,46 / 1,40 (IS/OOS/HO)', '1,19 (38 op)', 'regge i tre regimi; in osservazione', 'Forex'],
          ['14', 'AppleLory (ex AAPP07)', 'Apple, H1 (long)', '2018-26, dati di un secondo fornitore', '1,37 (199 op, spread 0,05%)', 'n/d (nessun tick)', '1,07 con spread 0,10%; 2026 PF 0,43; in osservazione', 'Azioni'],
          ['15', 'ZoeNikkey', 'Nikkei, H1', '2024-26', '1,25', '1,38', 'set in gran parte in campione', 'Indici asiatici'],
          ['16', 'UsoilMax (P19 / P24 / P35)', 'WTI, H1 / D1', '2012-26 (altro feed), tick 2025-26', '1,23-1,38 (2012-24)', 'P19 1,57; P35 1,40', 'edge 8-26 centesimi/barile; con uno spread in più P19 0,96', 'Materie prime'],
      ], [8, 24, 22, 27, 30, 18, 34, 17]), Spacer(1, 2 * mm),
      p('Altri set nostri su oro (blocchi storici fuori campione, PF 1 minuto): GinoLeoPro 2,0-2,4; EmilyXau 2,67 (tick 4,29); LoryXau 1,13 (2013-15) / 1,95 (2020-26). '
        'Lettura: sopra 2 ci sono spesso pochi trade o finestre favorevoli; sotto 1,5 ogni costo reale pesa. Il confronto con le prime 24 operazioni reali di EA '
        '(PF molto più basso del test) è un campione troppo piccolo per concludere: circa il 38% della perdita è slippage, il resto è la variabilità di un mese di inversione dell\'oro.', B),
      CondPageBreak(60 * mm), p('Quanti mercati diversi', H2),
      tab([
          ['Gruppo', 'EA', 'Mercati', 'Correlazione interna'],
          ['Oro', 'GoldenZoe, GoldenArtu, GoldichiClau, GoldenEmily, StefyGold (e altri set)', 'XAUUSD', '0,4-0,6 (una famiglia sola)'],
          ['Indici USA', 'DowCla, ScalpTommy, DowMax, NasLory, LoryDaq', 'Dow, Nasdaq', 'NasLory-LoryDaq 0,57 mensile (stesso mercato); Dow-Nasdaq fino a 0,33 (0,64 in un\'altra finestra); Dow-Dow 0,04-0,23'],
          ['Forex', 'YenZoe, ClauBigben', 'USDJPY, GBPUSD', 'tra -0,07 e +0,09 con l\'oro'],
          ['Altri', 'JackTsla, AppleLory (azioni), ZoeNikkey (Nikkei), UsoilMax (petrolio)', 'Tesla, Apple, Nikkei, WTI', 'sotto 0,3 con l\'oro; Nikkei con il Nasdaq negativa; Apple 0,21 al massimo'],
      ], [26, 70, 30, 54]), PageBreak()]

# ---------------------------------------------------------------- 11 regimi
S += [p('11. I regimi di mercato: perché ogni EA deve reggere rialzo, ribasso e laterale', H1),
      p('Un EA che guadagna solo quando il mercato sale non ha un vantaggio: ha una scommessa sul regime. Per questo ogni EA viene misurato in <b>tre scenari</b>, '
        'e passa solo se non crolla in nessuno dei tre.'),
      tab([
          ['Scenario', 'Anni usati (sull\'oro)', 'Perché proprio questi', 'Cosa ci dice'],
          ['Rialzo', '2020, 2025 (e il 2024-26 a tick)', 'L\'oro sale con forza: è il regime in cui i trend e i breakout rendono di più. Ma è anche il periodo in cui i set pubblicati sono stati scelti.',
           'Il PF qui è il più alto e il meno informativo: va letto come il «caso favorevole».'],
          ['Ribasso', '2013 e 2015 (2021 in calo)', 'Anni in cui l\'oro scende: i trend long lavorano poco e gli stop scattano. È il test più duro per le gambe solo long.',
           'Se qui il PF resta ≥ 1,10 l\'EA ha un vantaggio che non dipende dalla direzione.'],
          ['Laterale', '2018 e 2022', 'Mercato senza direzione: i breakout subiscono falsi segnali; i ritracciamenti rendono meglio.',
           'Qui si vede quanto costano i falsi segnali e se il drawdown resta dentro il limite.'],
      ], [22, 36, 70, 52]), Spacer(1, 3 * mm),
      p('Perché è obbligatorio', H2),
      bl(['<b>Le società di trading hanno limiti statici</b> (perdita totale su saldo iniziale e perdita giornaliera): un anno avverso consuma il margine che un anno favorevole non restituisce in tempo.',
          '<b>Lo abbiamo visto nei numeri:</b> con oro in rialzo (2020-25) le miscele a rischio moderato hanno 0 fallite; con oro in calo (2013-15) nessuna miscela dei sei set oro supera il 53% di completamento. '
          'Nello stress su 279 partenze, a una taglia alta il tempo medio passa da 228 giorni (oro in salita) a 585 (oro in calo, 31% fallite) e 434 (oro piatto, 34% fallite).',
          '<b>I set pubblicati nascono nel rialzo:</b> la scelta dei parametri su un periodo favorevole fa sembrare solido ciò che non lo è.',
          '<b>Ogni mercato ha i suoi regimi:</b> per il Nasdaq il ribasso è il 2022 e il 2013-15 (anni di rialzo lento con una taglia pesante), per Tesla il 2022; non si usano gli anni dell\'oro per tutti.']),
      p('La regola di superamento già usata', H2),
      p('Cancelli scritti prima e mai abbassati: PF negli anni ostili (ribasso e laterale) ≥ 1,10, almeno 5 anni su 7 positivi, drawdown dell\'anno peggiore entro 0,7-1,3 volte l\'obiettivo del profilo '
        '(3, 6 o 10% su 80.000), nessuna operazione nel weekend. Un set che passa solo nel rialzo viene tenuto fuori dalla flotta o in osservazione.'),
      p('Il lato long e short', H2),
      bl(['<b>GoldenZoe e GoldichiClau sono solo long.</b> Lo short di GoldenZoe è stato provato in 84 celle (stessi parametri, parametri propri, con e senza filtro di regime): '
          '0 passano; in ribasso queste due gambe restano ferme o perdono poco, ma non guadagnano.',
          '<b>GoldenArtu, ClauBigben e YenZoe operano su entrambi i lati</b>: nei test long e short sono positivi tutti e due (per GoldenArtu in ogni periodo).',
          'I set sul motore commerciale (Dow, Nasdaq, oro) piazzano ordini su entrambi i lati; la quota long/short varia da set a set.',
          '<b>Conseguenza di portafoglio:</b> con l\'oro in calo la protezione viene dalle gambe su altri mercati e dagli EA che lavorano anche short, non da più gambe long sull\'oro.']),
      p('Il laterale sull\'oro: stress dedicato (23/12)', H2),
      bl(['Regime misurato con l\'efficienza del movimento a 20 giorni (terzili). Sulle 12 gambe oro dei set e su GoldenZoe, GoldichiClau e GoldenArtu, 2020-26 nel tester: '
          '<b>le gambe non soffrono il laterale</b> (12 su 12 con PF ≥ 1,10; laterale 2,18 contro direzionale 2,12 in aggregato).',
          '<b>Nessun filtro adottato:</b> togliere i giorni a bassa efficienza toglie il 28-60% delle operazioni e tutto il guadagno; fermarsi dopo k perdite non batte il caso; togliere certe ore passa alla lettera ma è fragile (una scelta fra 24).',
          '<b>Copertura (hedge) inutile:</b> 30 varianti (1:1, 1,5×, 2×, trigger a livello o ATR): nessuna migliora PF, drawdown o giorno peggiore in entrambi i periodi; 1,5× e 2× raddoppiano o triplicano il drawdown.',
          'Limite: una finestra 2020-26 e slippage non incluso (vedi cap. 9): il laterale da solo non spiega le perdite delle ultime settimane (non è una prova a favore né contro).']),
      p('Tabella unica: PF per regime (stessa regola di classificazione per tutti)', H2),
      p('Per ogni EA il PF è calcolato negli anni classificati con la stessa regola (rendimento annuo del <b>suo</b> mercato: rialzo ≥ +10%, ribasso ≤ −10%, laterale in mezzo); tra parentesi le operazioni. '
        'Gli EA «nostro» sono repliche sull\'oro 2004-26 con swap e costi riallineati; gli altri sono set su motore commerciale provati nello stesso simulatore a 1 minuto, finestre 2013-15 e 2020-26 per l\'oro (altre finestre per gli altri mercati). '
        'Ultima colonna: ribasso e laterale entrambi ≥ 1,10 con almeno 30 operazioni; «n/g» = regime non coperto dai dati.'),
      regime_table(), Spacer(1, 2 * mm),
      p('Letture: (1) <b>GoldenArtu e ClauBigben (nostri da zero) reggono tutti i regimi</b> (ClauBigben con un ribasso di soli 4 anni, 2 al limite); GoldenZoe vive del rialzo (laterale 0,84) e GoldichiClau è al limite (ostili 1,09). '
        '(2) Quasi tutti i set sull\'oro reggono i regimi ostili, ma sono tutti sullo stesso mercato: la diversificazione viene dagli altri mercati. '
        '(3) Il Dow non ha anni solari a -10%: il suo ribasso è misurato per episodio (cali ≥ 10% sulle chiusure: Covid 2020, 2022, 2024-25, 2026 e il quarto trimestre 2018). ScalpTommy regge in ogni episodio; DowCla e DowMax passano sul totale (2,75 e 1,41) ma nel ribasso lungo del 2022 perdono (0,82 e 0,65): per questo «sì*» = regge con riserva. Dove un regime non esiste nei dati (ribasso del Nikkei, dello USDJPY dal 2013) la cella è n/g: non è stimata. '
        '(4) LoryDaq cade negli anni ostili (0,94; con le barre riscalate al livello recente 1,18 ma il laterale resta sotto 1,10), KiraTsla cade nel ribasso 2022 (0,82), JackTsla nel laterale 2018 (0,81, 46 operazioni), NasLory è piatto nel laterale (1,00). Tesla laterale = solo 2018, un anno, prezzo ~20 USD, spread proporzionale. (*) ZoeNikkey: storico importato con qualità 0-3% e spread 0, valore solo relativo. I PF non sono drawdown: il drawdown per regime resta da compilare.', ParagraphStyle('s2', parent=B, fontSize=8, textColor=GREY)),
      box('Limiti della tabella.',
          'Finestre non identiche tra mercati; spread dei test a tick e a 1 minuto diversi; slippage reale non incluso (sull\'oro intraday lo slippage misurato in ingresso è dello stesso ordine del guadagno medio di alcuni set); '
          'molti set sono stati scelti o costruiti su periodi in parte coincidenti con le finestre di prova; una sola finestra per regime nella maggior parte dei casi. '
          'Il confronto è onesto fra righe dello stesso mercato, meno fra mercati diversi.'),
      PageBreak()]

# ---------------------------------------------------------------- 9
S += [p('12. Il portafoglio: correlazioni e miscele', H1),
      p('Un portafoglio vale per le correlazioni, non per il singolo EA. Soglia di lavoro: correlazione dei profitti |ρ| ≤ 0,5 tra le gambe.'),
      tab([
          ['Coppia', 'Mensile', 'Settimanale', 'Finestra misurata', 'Lettura'],
          ['GoldenZoe – GoldenArtu (oro, oro)', '0,09', '0,14', '2014-26', 'Due EA nostri sull\'oro, entrambi scritti da zero: scorrelati'],
          ['GoldenZoe – GoldichiClau (oro, oro)', '0,47', '0,25', '2004-26 (replica)', 'Stesso trend sull\'oro: sovrapposti'],
          ['GoldenZoe – ClauBigben (oro, GBPUSD)', '0,04-0,09', '-0,03', '2005-26', 'Scorrelati'],
          ['GoldenArtu – ClauBigben', '-0,03', '-0,03', '2005-26', 'Scorrelati'],
          ['GoldenEmily – StefyGold / ClauOro (oro, oro)', '0,46-0,48', '0,42-0,46', '2020-26', 'Un\'unica famiglia oro'],
          ['GoldenEmily – DowCla (oro, Dow)', '0,05', '-0,01', '2020-26 (0,00 / -0,08 nel 2024-26)', 'Scorrelati'],
          ['GoldenEmily – NasLory (oro, Nasdaq)', '-0,04', '0,00', '2024-26', 'Scorrelati'],
          ['DowCla – NasLory (Dow, Nasdaq)', '0,30-0,33', '0,12-0,14', '22 mesi', 'Moderata; giorno peggiore insieme simulato'],
          ['DowCla – ScalpTommy (Dow, Dow)', '0,04-0,15', '0,01-0,04', '2020-26', 'Poco correlati anche sullo stesso indice'],
          ['YenZoe (USDJPY) – oro, ClauBigben, GoldenZoe', 'da -0,20 a +0,07', 'n/d', '2005-26 (166 mesi)', 'Scorrelato'],
          ['LoryXau – Zoe, Artu, ClauBigben, GoldichiClau, YenZoe, DowCla, NasLory', 'da -0,14 a +0,21', 'entro ±0,12', '2020-26 (79 mesi)', 'Scorrelato; unica sovrapposizione forte con MaxGold (0,60)'],
          ['ZoeNikkey – YenZoe, DowCla, NasLory', '0,30 / -0,02 / -0,35', 'n/d / -0,19 / -0,48', '23-26 mesi', 'Scorrelato (intervalli larghi)'],
          ['Tesla (3 set) – DowCla, ScalpTommy, NasLory', '|ρ| ≤ 0,16', '|ρ| ≤ 0,14', '2021-26', 'Scorrelati'],
          ['Tesla (3 set) – gambe oro e EA nostri', 'da -0,13 a +0,29 (estremi -0,51 / +0,41 su 25-27 mesi)', 'paniere oro 0,01-0,02', '2021-26', 'Nessuna coppia oltre 0,5'],
          ['JackTsla – ArtùTsla (stessa azione)', '0,17 (0,24 nel 2018)', 'n/d', '2021-26', 'Poco correlati, ma rischio comune sul titolo'],
          ['LoryDaq – NasLory (Nasdaq, Nasdaq)', '0,57', '0,26', '22 mesi (2024-26)', 'Stesso mercato: sovrapposti'],
          ['LoryDaq – resto della flotta', '≤ 0,40', '≤ 0,18', '2024-26', 'Scorrelato'],
          ['DowMax – DowCla, NasLory, ScalpTommy', 'da -0,26 a +0,09', 'da 0,03 a 0,08', '2020-26 e tick 2025-26', 'Scorrelato'],
          ['AppleLory – 21 gambe', 'da -0,19 a +0,21', 'da -0,10 a +0,15', '2018-26 (185 operazioni)', 'Scorrelato ma quasi inattivo (107 giorni con operazioni)'],
          ['UsoilMax (6 set petrolio) – 21 gambe', '≤ 0,32 (2021-26); 0,58 su 26 mesi con un set oro', '≤ 0,18', '2021-26', 'Nessuna coppia oltre 0,5 nella finestra lunga'],
      ], [58, 25, 22, 32, 43]), Spacer(1, 2 * mm),
      p('Valori misurati dai profitti chiusi nei report dei test, non dall\'equity continua; le finestre con meno di 30 mesi hanno intervalli di confidenza larghi (circa ±0,3-0,4). '
        'Dove manca il valore («n/d») non l\'abbiamo misurato.', ParagraphStyle('s', parent=B, fontSize=8, textColor=GREY)),
      box('In sintesi.', 'Le gambe <b>sullo stesso mercato</b> (oro con oro) si sovrappongono a 0,4-0,6; le gambe <b>su mercati diversi</b> (oro con Dow, USDJPY, Nasdaq, '
          'GBPUSD, Tesla, Nikkei) stanno quasi tutte fra -0,3 e +0,3, e nessuna coppia supera la soglia di lavoro di 0,5. '
          'Il vantaggio non è «più EA», ma EA su mercati diversi e, sullo stesso mercato, con logiche diverse (GoldenZoe e GoldenArtu: 0,09).'),
      p('Il giorno peggiore insieme (equity al minuto, conto da 80.000)', H2),
      tab([
          ['Combinazione', 'Peggior giorno PROP / MEDIO / ALTO', 'Note'],
          ['LoryDaq + NasLory + DowCla', '-1,39% / -2,65% / -4,50% (21/05/2025)', 'Coincidenza forzata dei tre minimi singoli: -6,08% (MEDIO), -9,35% (ALTO)'],
          ['+ DowMax + ScalpTommy (5 gambe)', '-1,48% / -2,86% / -4,68% (17/10/2025)', 'ALTO a 0,02 dal limite interno del 4,7%; forzata -8,75% / -13,83%'],
          ['10 gambe (+ GoldenEmily, YenZoe, StefyGold, JackTsla, ArtùTsla)', '-1,68% / -3,39% / -5,72% (17/10/2025)', 'Giorni con ≥ 2 gambe sotto -1%: 0 / 4 / 27; la flotta «come caricata» -3,70%'],
      ], [58, 62, 60]),
      p('Con e senza LoryDaq (10 gambe, 26/09/2024 - 31/07/2026): netto +116.825 con drawdown 6,86% contro +102.461 con 7,40% senza; stesso giorno peggiore (-3,70%). Limiti: 1 minuto, '
        'nessuno slippage né gap, indici in rialzo, 22 mesi.', ParagraphStyle('s4', parent=B, fontSize=8, textColor=GREY)),
      p('Monte Carlo con lo slippage misurato (6-7 gambe)', H2),
      p('Percentuale di partenze che completano la prima fase senza violare i limiti (5.000 percorsi a blocchi di 4 settimane). I due valori di ogni cella sono lo slippage dell\'oro alla mediana misurata (0,90 USD/oncia) e alla media (1,95); '
        'le tre colonne sono tre modi di scalare lo slippage al livello di prezzo/volatilità dell\'epoca.'),
      tab([
          ['Finestra', 'Costante in dollari', 'Proporzionale al prezzo', 'Scalato sulla volatilità'],
          ['2025-26 a tick (oro in rialzo)', '99,9% / 98,8%', 'n/d', '99,9% / 98,9%'],
          ['2021-26 (6 gambe)', '98,6% / 67,4%', 'n/d', '99,7% / 98,1%'],
          ['2021-22 (oro non in rialzo)', '95,6% / 35,6%', '99,4% / 88,8%', '99,7% / 96,4%'],
          ['2013-15 (3 gambe, oro in calo)', '1,9% / 0%', '56,6% / 7,4%', '75,6% / 35,0%'],
      ], [56, 40, 42, 42]),
      p('Il verdetto dipende dal regime e dallo slippage a prezzi bassi, mai misurato: il vero valore sta fra «costante» (pessimistico) e «scalato» (ottimistico). Le gambe dell\'oro con stop in ingresso sono quelle che pesano.',
        ParagraphStyle('s5', parent=B, fontSize=8, textColor=GREY)),
      p('Che cosa dicono le simulazioni con limiti di perdita', H2),
      p('Su un conto simulato da 80.000 con perdita giornaliera massima 5% e totale 10% (statica), protezione interna a 4,7% e 92-118 partenze scaglionate:'),
      bl(['Miscele a lotti moderati con più gambe poco correlate (oro, Dow, USDJPY, Nasdaq) hanno <b>0 fallite</b> nella finestra 2020-25: stime ottimistiche, '
          'perché l\'oro e gli indici salivano.',
          'Con <b>oro in calo o piatto</b> (stress su 279 partenze, 2013-15) le miscele solo-oro non superano il 53% di completamento e a taglia alta falliscono il 22-34%. '
          'La gamba non oro è quella che fa la differenza.',
          'Il rendimento cresce meno del drawdown quando si alza il rischio (rapporto rendimento/drawdown circa 3 a ogni livello): nessun «pasto gratis».',
          'Il tempo stimato per raggiungere un obiettivo di +10% va da circa 6 mesi (rischio alto, finestra favorevole) a oltre 2 anni (rischio basso): '
          'dipende dalla finestra e va letto come ordine di grandezza.']),
      p('Regole di costruzione delle miscele', H2),
      bl(['In ogni miscela <b>almeno un EA scritto da noi</b>, che porti una parte rilevante del rischio (non simbolica).',
          'Miscele <b>diverse</b> per ogni conto e per ogni persona che le usa: stesso insieme di EA su più conti = stesso schema di trade.',
          'Mai più EA sullo stesso mercato oltre quanto il giorno peggiore insieme permette (si misura con l\'equity al minuto).',
          'Tutti gli EA chiudono il venerdì; i set senza chiusura provata restano fuori.']),
      PageBreak(),
      p('Le curve del portafoglio: due letture (A e B)', H2),
      p('Le due curve sommano i profitti chiusi dei report del tester. Non sono equity continua né un portafoglio dimensionato per un conto: servono a vedere forma, regolarità e peso dei singoli EA.'),
      Image('/home/user/GITHUB/report/CURVA_A_PIANO_2026-12-23.png', width=180 * mm, height=72 * mm),
      p('<b>Curva A, 14 EA con profilo MEDIO, test a 1 minuto, 2020-26.</b> Ciascun EA è calcolato su un proprio conto da 80.000, quindi la somma (circa +545.000) <b>non è un portafoglio dimensionato</b> ma la somma di 14 rischi pensati per 14 conti. 12 delle 14 gambe sono sull\'oro: nove coppie superano 0,5 di correlazione mensile, tutte sull\'oro; le due gambe non oro (USDJPY e Dow) non correlano con nessuna. Mesi negativi 13 su 82; correlazione media 0,15 (giornaliera) e 0,21 (mensile).', ParagraphStyle('c', parent=B, fontSize=8.4, leading=11.6, textColor=GREY)),
      Spacer(1, 3 * mm),
      Image('/home/user/GITHUB/report/CURVA_B_PIANO_2026-12-23.png', width=180 * mm, height=72 * mm),
      p('<b>Curva B, 6 EA con profilo MEDIO, test a tick reali, 2025-26</b> (USDJPY, Dow, Nasdaq, un secondo set sul Dow e due sull\'oro): somma +73.574, drawdown sui profitti chiusi 3.862, 3 mesi negativi su 23, giorno peggiore -2.084; correlazione media quasi nulla (0,02 giornaliera, -0,05 mensile) e nessuna coppia oltre 0,5. '
        '<b>Con lo slippage misurato dal vivo</b> (ingressi dell\'oro 1,95 USD/oncia contro circa 0,5 del tester) il netto scende a circa 48.600; togliendo le due gambe sull\'oro il portafoglio a 4 EA fa circa 31.700 ma dipende molto meno dall\'esecuzione (con slippage doppio resta in guadagno, circa 26.500, mentre quello a 6 EA va in perdita). Per questo il vantaggio atteso va letto con prudenza. Finestra di 23 mesi con oro e indici in rialzo.', ParagraphStyle('c2', parent=B, fontSize=8.4, leading=11.6, textColor=GREY)),
      PageBreak()]

# ---------------------------------------------------------------- 10
S += [p('13. Le strategie del corso e le famiglie chiuse', H1),
      p('Abbiamo tradotto in regole meccaniche le strategie del corso e le nostre ricerche. Per ciascuna: criteri scritti prima, risultati, contatore delle prove. '
        'Le traduzioni sono fedeli solo dove le regole sono complete; dove manca un dato (stop, target, orario) è dichiarato.'),
      tab([
          ['Famiglia', 'Che cosa abbiamo misurato', 'Esito'],
          ['ORB (apertura USA, DAX, oro, Nasdaq) e ORB + Fibonacci', '6 celle per mercato su 4 mercati; poi un motore ORB del fornitore con orologio corretto',
           'Nessun vantaggio; un motore ORB replica un periodo del 2025 e poi decade'],
          ['PTE, WOL, HAM, breakout del corso', '28 cross (e oro per HAM), PF in campione 0,48-0,95', 'Nessuna candidata'],
          ['Bulge e Breaking Band v4 / v4.2 (Leonardo)', '39.474 segnali; 6.967 operazioni su 10 cross H1 2005-26', 'PF 0,83-0,95; la scelta «a occhio» dei tocchi non è codificabile'],
          ['Fibonacci H4 + media 200, rimbalzo 10 pip, Golden Cross', '10 cross 2005-26', 'PF 0,6-0,99 in campione'],
          ['Post News (BCE, FOMC, NFP) e CPI M5', 'Regole esatte dalle lezioni 4-10', 'Effetto robusto solo 2013-2016; da lì circa +3,5% annuo a rischio 3% contro +20% del corso'],
          ['Massimo/minimo della notte (DAX, oro, GBPUSD, indici USA)', 'Box 00:00-05:59, oltre 80 celle con filtri', '0 candidate'],
          ['Mida (scalping oro con cicli e Parabolic SAR)', 'Regole della live; ciclo ricostruito e poi misurato con l\'indicatore vero', 'Lordo sotto i costi; con il ciclo vero 1,08/1,11/0,89 (in campione/fuori/hold-out)'],
          ['Point Break D1 (Bollinger + stocastico)', '33 mercati D1, 8 celle', '0 passano; mancano regole su stocastico e punte'],
          ['Momentum, gap, IBS, RSI(2), Donchian, Supertrend', 'Indici USA e 33 mercati D1', 'Effetti decaduti o dipendenti dal periodo'],
          ['Bitcoin e argento', 'Intraday e D1; 8 set argento', 'Swap cripto ~30% annuo; argento con poche operazioni: nessun candidato'],
          ['Live di Emiliano e Paolo', 'Circa 220 ore trascritte e fotogrammi mirati', 'Nessuna regola completa estratta oltre a quelle già testate; il resto è metodo e discrezionalità'],
          ['Motori ORB del fornitore (DAX e indici USA, 14 set)', 'Orologio corretto (le finestre sono in ora del broker del fornitore); 1 minuto e tick 2024-26', '0 candidati; il DAX replica il 2025 e poi decade (PF 0,71 da ottobre)'],
          ['Pacchetti di indici USA (Nasdaq, S&amp;P, Dow: oltre 60 versioni)', 'Tick 2025-26, varianti ±20%, storico importato 2013-23', 'Passano pochi set (Dow D1 short, Nasdaq H1); gli altri cadono sul tick'],
          ['Petrolio (WTI e Brent)', '35 set a 1 minuto; 6 con storico 2012-26 di un altro fornitore; ingressi casuali; venerdì', '3 candidati deboli; il Brent non si trasferisce'],
          ['Apple (set di terzi)', 'Dati 2017-26, orologio corretto, due spread', 'PF 1,37; cade nel laterale e con spread doppio'],
          ['Luna e Stability (forex a tick, 23 mesi)', 'Tick 2025-26, sfasamento orario, chiusura del venerdì emulata', 'Luna dipende dall\'orario (offset 0 e 2: PF 0,93); Stability è una griglia con drawdown 19,6%: nessuna promossa'],
          ['Forex D1 di terzi (storyG) e Dow di un utente', 'Tick e blocchi storici', 'Due set passano in due giri ma con 12-44 operazioni; il resto cade'],
          ['Mida della collega, Midas 5, Easy Trend', 'Finestra oraria del suo sorgente, ciclo vero e ricostruito, 4 mercati', '0 candidati; il PF 1,72 della collega è su 18 operazioni'],
      ], [48, 72, 60]), Spacer(1, 3 * mm),
      box('Nota.',
          'Questo elenco non dice che le strategie del corso «non funzionano»: dice che le regole che siamo riusciti a scrivere in modo meccanico, con i costi del broker '
          'e sui dati che abbiamo, non hanno superato i nostri cancelli. La parte discrezionale (lettura a occhio dei livelli, scelta del tocco migliore) non è misurabile così. '
          'Per questo restano utilissime come strumenti con diario.'), PageBreak()]

# ---------------------------------------------------------------- 11
S += [p('14. Cosa aspetto e cosa farò', H1),
      p('La flotta ha ora circa dieci gambe non oro misurate, ma tutte su finestre corte con indici in rialzo, e le gambe oro intraday soffrono lo slippage reale. Il piano:'),
      tab([
          ['Fase', 'Cosa', 'Criterio per passare'],
          ['0. Allineare i test', 'Batteria standard uguale per tutti gli EA. <b>Fatto</b> per l\'oro e per le gambe non oro principali (tabella al cap. 11). Restano: ribasso del Dow (nessuno storico), Tesla laterale in più anni, drawdown per regime.', 'Ogni EA ha PF e drawdown in rialzo, ribasso e laterale con le stesse regole'],
          ['1. Completare le gambe scorrelate', 'Rimisurare e, se serve, scrivere da zero EA su Dow, indici USA, USDJPY, Tesla; nuove famiglie dalla Factory solo con criteri nuovi. In corso lo scarico di storici lunghi di DAX, Dow, Nasdaq e S&amp;P (2011-13 in poi) per provare 2014-2019 e controllare Nasdaq su un secondo feed.',
           'Almeno 3 EA con |ρ| ≤ 0,5 fra loro e con le gambe oro'],
          ['2. Prova a rischio minimo', 'Ogni gamba nuova gira prima a rischio minimo per 3-6 mesi; si confronta il comportamento con il tester (volumi, slippage, spread).',
           'Parità fra reale e tester entro i limiti scritti'],
          ['3. Miscele diverse per conto', 'Per ogni conto una miscela con almeno un EA nostro da zero; simulazione con limiti e giorno peggiore insieme.',
           'Nessuna fallita nelle simulazioni, giorno peggiore sotto i limiti'],
          ['4. Controlli di coerenza', 'Verifica set caricati contro set provati, contratti e lotti sul primo ordine, protezioni attive, calendario dei festivi.',
           'Controllo automatico senza differenze'],
          ['5. Uso su società di trading', 'Quando le fasi 1-4 sono chiuse; regole di ciascuna società lette per iscritto prima (EA ammessi, tetto di capitale per strategia, weekend, richieste al giorno).',
           'Decisione mia, non automatica'],
      ], [38, 92, 50]), Spacer(1, 3 * mm),
      p('Domande per Emiliano', H2),
      bl(['<b>Strategie del corso:</b> per ciascuna quali sono le regole esatte (timeframe, orario, ingresso, stop, target, uscita, filtri)? Dove mancano le abbiamo dichiarate nel capitolo 13.',
          '<b>Setup notturno e ORB:</b> orari precisi (candela di riferimento, scadenza degli ordini), gestione dopo l\'ingresso (stop in pari, parziali) e che cosa fai se il livello è vicino a un ostacolo.',
          '<b>Mercati scorrelati dall\'oro:</b> quali usi tu per diversificare (indici, forex, altri) e con quali orari?',
          '<b>Adattamento ai conti con limiti di perdita:</b> quali strategie del corso consideri adatte a un drawdown massimo statico e quali no?',
          '<b>EA semiautomatici:</b> come vorresti che un assistente gestisse una posizione aperta a mano (stop, target mobile, avvisi), per allinearlo al tuo metodo.',
          '<b>Unicità dei trade:</b> hai un criterio con cui giudichi due set «diversi»? Noi misuriamo la quota di ingressi in comune; è una misura sensata per te?']),
      PageBreak()]

# ---------------------------------------------------------------- 12
S += [p('15. Limiti da ricordare sempre', H1),
      bl(['I backtest dicono come sarebbe andata nel passato: non sono previsioni. Gran parte del vantaggio misurato è sull\'oro in rialzo del 2024-26.',
          'Il tester a 1 minuto esegue gli stop al livello esatto e non simula lo slippage; sui set veloci può gonfiare il PF di 1,8-2,7 volte (sui D1 no).',
          'I set di terzi sono spesso stati costruiti su periodi che comprendono i nostri test: il fuori campione vero è solo parziale.',
          'Le simulazioni con limiti usano il minimo flottante a 1 minuto, quindi sottostimano il drawdown reale; non ci sono gap del lunedì né chiusure per liquidità.',
          'Le correlazioni su finestre di 22-30 mesi hanno intervalli larghi.',
          'Lo slippage dell\'oro è misurato su 8-10 esecuzioni in tre settimane: è un ordine di grandezza, non un parametro; USDJPY e Tesla sono assunti.',
          'Il codice dei nostri EA è stato scritto con un assistente: nell\'archivio ogni EA ha data, magic, report e criteri scritti prima. Non va presentato come scritto a mano.',
          'Nessuna pagina contiene consigli su lotti, taglie o acquisti.',
          'Le regole delle società di trading vanno sempre rilette sui testi ufficiali e confermate per iscritto: le testimonianze di utenti non sono regole.']),
      Spacer(1, 4 * mm),
      box('In una riga.',
          'Stiamo costruendo la flotta in modo che ogni EA sia misurato con regole scritte prima, protetto da controlli nostri e usato in miscele diverse; '
          'quando avrò le gambe scorrelate che mancano, passerò alle prove su conti reali e di società di trading.')]

doc = SimpleDocTemplate('/home/user/GITHUB/report/PIANO_TRADING_PER_EMILIANO_2026-12-26.pdf', pagesize=A4,
                        leftMargin=15 * mm, rightMargin=15 * mm, topMargin=14 * mm, bottomMargin=16 * mm,
                        title='Piano di trading e procedimento - EA propri', author='Claudio')
def flat(x):
    for i in x:
        if isinstance(i, list):
            yield from flat(i)
        else:
            yield i


S = list(flat(S))
doc.build(S, onFirstPage=lambda c, d: None, onLaterPages=footer)
print('ok')
