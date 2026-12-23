from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, PageBreak, Image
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
    c.drawString(15 * mm, 9 * mm, 'Piano di trading e procedimento - 21/12/2026')
    c.drawRightString(195 * mm, 9 * mm, 'pag. %d' % d.page)
    c.restoreState()


S = []
# ---------------------------------------------------------------- copertina
S += [Spacer(1, 38 * mm), p('Piano di trading e procedimento', TT),
      p('Come costruiamo i nostri EA (Expert Advisor) unici: dal'
        ' primo dato al portafoglio. Metodo, risultati misurati, limiti e domande per Emiliano', ST),
      Spacer(1, 6 * mm),
      p('Per: Emiliano &nbsp;&nbsp;|&nbsp;&nbsp; Da: Claudio &nbsp;&nbsp;|&nbsp;&nbsp; Data: 21/12/2026', B),
      p('Documento di sintesi preparato con l\'aiuto di un assistente di analisi. Ogni numero viene da report del nostro archivio'
        ' di lavoro (circa 2.500 modifiche registrate e oltre 800 report). Dove una misura non esiste è scritto NON MISURATO.', B),
      Spacer(1, 8 * mm),
      box('Come leggere questo piano.',
          'Le cifre di profit factor (PF = guadagni lordi / perdite lorde) vengono da backtest, non da guadagni reali: dicono quanto'
          ' un sistema avrebbe reso nel passato con regole dichiarate. Non c\'è nessuna indicazione su lotti, taglie o acquisti.'
          ' Il piano è in modalità «misure e domande»: dice cosa abbiamo fatto, cosa è risultato e cosa chiediamo a te.'),
      Spacer(1, 6 * mm),
      box('Dove siamo.',
          'Sto completando la flotta di EA scorrelati. Per ora due gambe sono sull\'oro (le più numerose ma correlate tra loro) e le gambe '
          'non oro (Dow, USDJPY, Nasdaq, Nikkei, Tesla) sono poche e misurate su finestre corte. Aspetto di avere almeno tre EA davvero '
          'scorrelati prima di usarli su conti di società di trading: nessuna fretta, nessun limite di giorni.'),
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
    ['Periodo di lavoro', 'dal 26/07/2026 al 21/12/2026 (circa 21 settimane)', 'registro delle modifiche'],
    ['Report di analisi scritti', 'oltre 830', 'conteggio file'],
    ['Passate di backtest preparate', 'circa 2.550 in 89 file (alcune preparate e non lanciate)', 'file delle passate'],
    ['Set e strategie raccolte da gruppi e pacchetti', '1.466 file, 741 distinti, 443 gruppi di strategie', 'inventario'],
    ['Idee di famiglie provate e chiuse senza candidati', 'oltre 40 (vedi capitolo 13)', 'report'],
    ['EA scritti da zero ora in uso o in osservazione', '4 (+ 1 famiglia di EA generati dalla Factory)', 'cap. 4-5'],
    ['Set nostri su un motore commerciale di terzi', 'oltre 30 set, con 3 profili ciascuno', 'cap. 8'],
], [62, 83, 35]), PageBreak()]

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
           'nessuna adottata con le regole scritte.',
           'Tick 2024-26: PF 1,53 (1,41 con chiusura del venerdì); 2004-14 con swap ripesato 1,42; 17 anni su 23 positivi. Debole quando l\'oro non sale; '
           'drawdown alto per cui il profilo è basso; correlazione 0,44-0,49 con GoldenZoe.'],
      ], [27, 49, 50, 54]), Spacer(1, 3 * mm),
      p('Che cosa NON ha funzionato nelle strade da zero sull\'oro', H2),
      p('Short di GoldenZoe (12 + 72 celle, 0 passano), gap dell\'oro (72 celle, 0), compressione H1/H4 (32 celle, 0), pullback nel trend (64 celle, 0): '
        '<b>252 prove, 0 candidati</b>. Dall\'oro vengono quindi solo le gambe già descritte, tutte correlate fra loro.'), PageBreak()]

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
          '<b>Popolarità non è prova</b>: i set più usati nei gruppi sono anche quelli che rischiano di produrre le stesse operazioni su molti conti.']),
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
          ['Dow', 'DowCla, ScalpTommy', 'Scorrelati dall\'oro (correlazione ≤ 0,23 sui profitti realizzati); PF 1,3-2,8; un\'unica operazione ha spostato un test (stop stretto con ritardo).'],
          ['USDJPY D1', 'YenZoe', 'PF 2,10 su 2020-26 ma in calo dal 2024; scorrelato dall\'oro.'],
          ['Nasdaq', 'NasLory', 'PF 1,56 su 2024-26, 0,78 su 2013-15 (storico importato): regge nel rialzo recente, non oltre.'],
          ['Nikkei', 'ZoeNikkey', 'PF 1,25 (tick 1,38); set in gran parte in campione.'],
          ['Tesla', 'KiraTsla, ArtùTsla, JackTsla', 'Con lo spread misurato in sessione ne regge uno; chiusura giornaliera obbligatoria.'],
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
          '<b>Slippage:</b> misurato su esecuzioni vere: sull\'oro con ordini stop circa 2,5 dollari per oncia in ingresso; il tester non lo simula nemmeno con ritardo di esecuzione. '
          'Set con guadagno medio piccolo per operazione (due set oro) passano da PF 2,0 a circa 1,3 a tick e non reggono a 1 minuto.',
          '<b>Contratto e lotto:</b> lo stesso simbolo ha contratti diversi tra broker (es. un indice con contratto 1 invece di 10): il lotto si verifica sul primo ordine.']),
      PageBreak()]

# ---------------------------------------------------------------- 10 classifica
S += [p('10. Classifica dei nostri EA per PF, mercati e anni testati', H1),
      p('Ogni riga riporta il mercato, i periodi in cui è stato misurato e il PF. Le finestre non sono identiche e il tester a 1 minuto non simula lo slippage: '
        'la colonna «con costi reali» sottrae quello misurato dove la stima esiste. Il PF di un backtest non è una previsione di guadagno.'),
      tab([
          ['#', 'EA / set', 'Mercato e TF', 'Anni testati', 'PF (1 minuto)', 'PF tick 2025-26', 'Con costi reali / note', 'Gruppo'],
          ['1', 'DowCla MEDIO', 'Dow, M15', '2020-26 (1 min), tick 2025-26', '2,76 (295 op)', '2,00 (103 op)', 'ritardo di esecuzione: un\'operazione cambia il test', 'Indici USA'],
          ['2', 'GoldenArtu', 'Oro, intraday', '2004-26 (simulatore); tick 2024-26', '2,04 / 1,70 / 2,39 (IS/OOS/HO)', '2,38 (30 op)', 'senza i 3 migliori 1,25', 'Oro'],
          ['3', 'YenZoe MEDIO', 'USDJPY, D1', '2013-26', '2,10 (131 op)', '2,14 (35 op)', 'PF in calo dal 2024 (famiglia 1,1-1,3 recente)', 'Forex'],
          ['4', 'GoldenZoe', 'Oro, H4 (long)', '2004-26', '1,26 / 1,23 / 2,02 (IS/OOS/HO, con venerdì)', 'n/d', 'costi doppi 1,09-1,16', 'Oro'],
          ['5', 'GoldenEmily MEDIO', 'Oro, H1', '2013-15, 2020-26; tick 2025-26', '2,01 (704 op); 1,44 nel 2013-15', '2,65', '1,27 a tick; 0,51 a 1 minuto', 'Oro'],
          ['6', 'StefyGold', 'Oro, H1', '2013-26; tick 2025-26', '1,70 (849 op)', '2,53', '1,25 a tick', 'Oro'],
          ['7', 'NasLory MEDIO', 'Nasdaq, H1', '2013-15, 2018, 2020-22, 2024-26', '1,56 (2024-26); 1,77 (2020-21); 0,78 (2013-15)', '1,25 (158 op)', '1,47 / 1,18 con slippage', 'Indici USA'],
          ['8', 'JackTsla MEDIO', 'Tesla, H4', '2021-26', '1,55 (2024-26)', 'n/d', '1,33 con spread reale', 'Azioni'],
          ['9', 'ScalpTommy v2', 'Dow, H1', '2020-26', '1,34 (2020-23); 1,46 (2024-26)', '1,47 (273 op)', '1,19-1,37 con slippage', 'Indici USA'],
          ['10', 'GoldichiClau v3.10', 'Oro, H1 (long)', '2004-26', '1,42 (196 op, 2024-26); 1,42 (2004-14 ripesato)', '1,41', 'n/d', 'Oro'],
          ['11', 'ClauBigben', 'GBPUSD, H4', '2005-26', '1,26 / 1,46 / 1,40 (IS/OOS/HO)', '1,19 (38 op)', 'candidato in osservazione', 'Forex'],
          ['12', 'ZoeNikkey', 'Nikkei, H1', '2024-26', '1,25', '1,38', 'set in gran parte in campione', 'Indici asiatici'],
      ], [8, 24, 22, 27, 30, 18, 34, 17]), Spacer(1, 2 * mm),
      p('Altri set nostri su oro (blocchi storici fuori campione, PF 1 minuto): GinoLeoPro 2,0-2,4; EmilyXau 2,67 (tick 4,29); LoryXau 1,13 (2013-15) / 1,95 (2020-26). '
        'Lettura: sopra 2 ci sono spesso pochi trade o finestre favorevoli; sotto 1,5 ogni costo reale pesa. Il confronto con le prime 24 operazioni reali di EA '
        '(PF molto più basso del test) è un campione troppo piccolo per concludere: circa il 38% della perdita è slippage, il resto è la variabilità di un mese di inversione dell\'oro.', B),
      p('Quanti mercati diversi', H2),
      tab([
          ['Gruppo', 'EA', 'Mercati', 'Correlazione interna'],
          ['Oro', 'GoldenZoe, GoldenArtu, GoldichiClau, GoldenEmily, StefyGold (e altri set)', 'XAUUSD', '0,4-0,6 (una famiglia sola)'],
          ['Indici USA', 'DowCla, ScalpTommy, NasLory', 'Dow, Nasdaq', 'Dow-Nasdaq fino a 0,33 mensile (0,64 in un\'altra finestra); Dow-Dow 0,04-0,23'],
          ['Forex', 'YenZoe, ClauBigben', 'USDJPY, GBPUSD', 'tra -0,07 e +0,09 con l\'oro'],
          ['Altri', 'JackTsla (azione), ZoeNikkey (Nikkei)', 'Tesla, Nikkei', 'sotto 0,3 con l\'oro; Nikkei con il Nasdaq negativa'],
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
      p('Tabella unica: PF per regime (stessa regola di classificazione per tutti)', H2),
      p('Per ogni EA il PF è calcolato negli anni classificati con la stessa regola (rendimento annuo del <b>suo</b> mercato: rialzo ≥ +10%, ribasso ≤ −10%, laterale in mezzo); tra parentesi le operazioni. '
        'Gli EA «nostro» sono repliche sull\'oro 2004-26 con swap e costi riallineati; gli altri sono set su motore commerciale provati nello stesso simulatore a 1 minuto, finestre 2013-15 e 2020-26 per l\'oro (altre finestre per gli altri mercati). '
        'Ultima colonna: ribasso e laterale entrambi ≥ 1,10 con almeno 30 operazioni; «n/g» = regime non coperto dai dati.'),
      tab([['EA', 'Mercato', 'Rialzo PF (n)', 'Ribasso PF (n)', 'Laterale PF (n)', 'Anni ostili ≥ 1,10'], ['ArtuGolden', 'Oro', '2,29 (160)', '2,30 (91)', '1,33 (141)', 'sì'], ['ClauOro', 'Oro', '1,29 (291)', '2,01 (151)', '1,21 (239)', 'sì'], ['EmilyXau', 'Oro', '1,93 (509)', '1,66 (317)', '2,37 (475)', 'sì'], ['GinoLeoPro', 'Oro', '2,23 (195)', '1,78 (109)', '1,57 (177)', 'sì'], ['GinoLeoRush', 'Oro', '1,71 (250)', '1,68 (128)', '1,81 (231)', 'sì'], ['GoldHarbor', 'Oro', '1,97 (194)', '1,75 (112)', '1,64 (178)', 'sì'], ['GoldenArtu (nostro)', 'Oro', '1,96 (175)', '2,18 (31)', '1,83 (123)', 'sì'], ['GoldenCla', 'Oro', '2,81 (355)', '2,07 (188)', '1,73 (293)', 'sì'], ['GoldenEmily', 'Oro', '1,91 (396)', '1,45 (213)', '1,69 (342)', 'sì'], ['GoldenLory', 'Oro', '1,76 (358)', '1,46 (193)', '1,64 (293)', 'sì'], ['GoldenMax', 'Oro', '2,30 (475)', '2,24 (235)', '4,99 (398)', 'sì'], ['GoldenNiky', 'Oro', '2,16 (354)', '1,53 (178)', '1,34 (279)', 'sì'], ['GoldenTommy', 'Oro', '1,92 (221)', '2,12 (118)', '1,76 (186)', 'sì'], ['LoryXau', 'Oro', '2,03 (488)', '1,23 (237)', '1,38 (390)', 'sì'], ['MaxGold', 'Oro', '1,55 (548)', '1,22 (260)', '1,53 (426)', 'sì'], ['StefyGold', 'Oro', '1,34 (506)', '1,39 (276)', '1,60 (405)', 'sì'], ['ZoeGoldie', 'Oro', '2,73 (178)', '1,78 (106)', '1,21 (163)', 'sì'], ['ArtuTsla', 'Tesla', '1,49 (316)', '1,23 (67)', '1,72 (58)', 'sì'], ['GoldReap05', 'Oro', '1,80 (526)', '1,03 (263)', '1,70 (420)', 'NO'], ['GoldenZoe V2 (nostro)', 'Oro', '1,70 (325)', '1,35 (26)', '0,84 (144)', 'NO'], ['GoldichiClau v3.10 (nostro)', 'Oro', '1,35 (1155)', '1,00 (155)', '1,11 (614)', 'NO'], ['KiraTsla', 'Tesla', '1,40 (227)', '0,82 (39)', '1,70 (48)', 'NO'], ['NasLory', 'Nasdaq', '1,24 (497)', '1,64 (91)', '1,00 (194)', 'NO'], ['JackTsla', 'Tesla', '1,73 (158)', '1,49 (48)', '0,81 (46)', 'NO'], ['DowCla', 'Dow', '3,48 (173)', 'n/d', '1,82 (72)', 'n/g'], ['ScalpTommy', 'Dow', '1,20 (639)', 'n/d', '1,68 (303)', 'n/g'], ['YenZoe', 'USDJPY', '2,29 (96)', '1,16 (49)', '1,73 (147)', 'sì'], ['ClauBigben (nostro)', 'GBPUSD', '1,31 (39)', '1,46 (66)', '1,32 (244)', 'sì'], ['ZoeNikkey', 'Nikkei', '0,83 (91)', '2,46 (88)*', '2,62 (64)*', 'n/g']], [38, 18, 30, 30, 30, 24]), Spacer(1, 2 * mm),
      p('Letture: (1) <b>GoldenArtu è l\'unico EA nostro da zero che regge tutti i regimi</b>; GoldenZoe vive del rialzo (laterale 0,84) e GoldichiClau è al limite (ostili 1,09). '
        '(2) Quasi tutti i set sull\'oro reggono i regimi ostili, ma sono tutti sullo stesso mercato: la diversificazione viene dagli altri mercati. '
        '(3) Dove un regime non esiste nei dati del mercato (ribasso del Dow, del Nikkei, dello USDJPY dal 2013) la cella è n/g: non è stimata. '
        '(4) KiraTsla cade nel ribasso 2022 (0,82), JackTsla nel laterale 2018 (0,81, 46 operazioni), NasLory è piatto nel laterale (1,00). Tesla laterale = solo 2018, un anno, prezzo ~20 USD, spread proporzionale. (*) ZoeNikkey: storico importato con qualità 0-3% e spread 0, valore solo relativo. I PF non sono drawdown: il drawdown per regime resta da compilare.', ParagraphStyle('s2', parent=B, fontSize=8, textColor=GREY)),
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
      ], [58, 25, 22, 32, 43]), Spacer(1, 2 * mm),
      p('Valori misurati dai profitti chiusi nei report dei test, non dall\'equity continua; le finestre con meno di 30 mesi hanno intervalli di confidenza larghi (circa ±0,3-0,4). '
        'Dove manca il valore («n/d») non l\'abbiamo misurato.', ParagraphStyle('s', parent=B, fontSize=8, textColor=GREY)),
      box('In sintesi.', 'Le gambe <b>sullo stesso mercato</b> (oro con oro) si sovrappongono a 0,4-0,6; le gambe <b>su mercati diversi</b> (oro con Dow, USDJPY, Nasdaq, '
          'GBPUSD, Tesla, Nikkei) stanno quasi tutte fra -0,3 e +0,3, e nessuna coppia supera la soglia di lavoro di 0,5. '
          'Il vantaggio non è «più EA», ma EA su mercati diversi e, sullo stesso mercato, con logiche diverse (GoldenZoe e GoldenArtu: 0,09).'),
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
      ], [48, 72, 60]), Spacer(1, 3 * mm),
      box('Nota.',
          'Questo elenco non dice che le strategie del corso «non funzionano»: dice che le regole che siamo riusciti a scrivere in modo meccanico, con i costi del broker '
          'e sui dati che abbiamo, non hanno superato i nostri cancelli. La parte discrezionale (lettura a occhio dei livelli, scelta del tocco migliore) non è misurabile così. '
          'Per questo restano utilissime come strumenti con diario.'), PageBreak()]

# ---------------------------------------------------------------- 11
S += [p('14. Cosa aspetto e cosa farò', H1),
      p('La flotta non è ancora completa: manca una terza gamba davvero scorrelata dall\'oro e sufficientemente provata. Il piano:'),
      tab([
          ['Fase', 'Cosa', 'Criterio per passare'],
          ['0. Allineare i test', 'Batteria standard uguale per tutti gli EA: stessi anni di regime per mercato, stesso feed, stesso modello, stessi costi; una tabella unica di PF e drawdown per regime.', 'Ogni EA ha PF e drawdown in rialzo, ribasso e laterale con le stesse regole'],
          ['1. Completare le gambe scorrelate', 'Rimisurare e, se serve, scrivere da zero EA su Dow, indici USA, USDJPY, Tesla; nuove famiglie dalla Factory solo con criteri nuovi.',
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
          'Il codice dei nostri EA è stato scritto con un assistente: nell\'archivio ogni EA ha data, magic, report e criteri scritti prima. Non va presentato come scritto a mano.',
          'Nessuna pagina contiene consigli su lotti, taglie o acquisti.',
          'Le regole delle società di trading vanno sempre rilette sui testi ufficiali e confermate per iscritto: le testimonianze di utenti non sono regole.']),
      Spacer(1, 4 * mm),
      box('In una riga.',
          'Stiamo costruendo la flotta in modo che ogni EA sia misurato con regole scritte prima, protetto da controlli nostri e usato in miscele diverse; '
          'quando avrò le gambe scorrelate che mancano, passerò alle prove su conti reali e di società di trading.')]

doc = SimpleDocTemplate('/home/user/GITHUB/report/PIANO_TRADING_PER_EMILIANO_2026-12-21.pdf', pagesize=A4,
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
