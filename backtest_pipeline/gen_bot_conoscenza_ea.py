# Genera il file di conoscenza degli EA per il bot Telegram (Trading AI).
# Uso: python3 gen_bot_conoscenza_ea.py <out.md> <data>
import sys, os, re
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT, DATA = sys.argv[1], sys.argv[2]
SRC = os.path.join(REPO, 'report/DOCUMENTO_EA_FORMAZIONE_CLAUDE_VPS_2026-12-27.md')

def load(p):
    b = open(os.path.join(REPO, p), 'rb').read()
    t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8', 'replace')
    d = {}
    for l in t.splitlines():
        if '=' in l and not l.startswith(';'):
            k, v = l.split('=', 1); d[k.strip()] = v.split('||')[0].strip()
    return d

def num(x, dflt=0.0):
    try: return float(x)
    except: return dflt

# prezzi di esempio (NON reali, solo per far vedere l'ordine di grandezza)
REF = {'XAUUSD': 3650.0, 'US30': 50000.0, 'US100': 25600.0, 'GER40': 24000.0, 'JP225': 57800.0, 'USDJPY': 160.0, 'TSLA': 365.0, 'USOIL': 60.0}
def refprice(sym):
    s = sym.upper()
    for k, v in REF.items():
        if k in s: return k, v
    if 'U30' in s: return 'US30', REF['US30']
    if 'NAS' in s or 'USTEC' in s: return 'US100', REF['US100']
    return None, None

def esempio(setpath):
    d = load(setpath)
    sym = d.get('ForceSymbol', '?')
    k, P = refprice(sym)
    if P is None:
        return None
    pip = 0.01
    atrd = num(d.get('ATRDefault')); dv = num(d.get('DefaultValue'))
    if atrd > 0: f, ftxt = 1.0, f'fattore = ATR({d.get("ATR_Period")}, D1 se 16408) / {atrd:g}; qui assunto 1,00 (ATR uguale al valore di riferimento)'
    elif dv > 0: f, ftxt = P / dv, f'fattore = prezzo / {dv:g} = {P:g}/{dv:g} = {P/dv:.3f}'
    else: f, ftxt = 1.0, 'distanze fisse (fattore 1,00)'
    def px(key):
        return num(d.get(key)) * pip * f
    out = [f'**Esempio numerico a prezzo {P:g} (prezzo di ESEMPIO, non reale).** 1 pip del set = {pip} unita di prezzo ({"verificato per oro e indici; per gli altri simboli e un'assunzione" }). {ftxt}.']
    rs = d.get('Run_Strategy')
    if rs == '1':
        out.append(f'- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff ({d.get("ST1_UpDiff")} pip -> {px("ST1_UpDiff"):+.2f}); Sell Stop = minimo + DownDiff ({d.get("ST1_DownDiff")} pip -> {px("ST1_DownDiff"):+.2f}). **Il segno dell\'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l\'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.')
        out.append(f'- Non piazza se il prezzo e a meno di {px("ST1_MinDist_to_HL"):.2f} dal livello ({d.get("ST1_MinDist_to_HL")} pip); due pendenti restano distanti almeno {px("MinDist_orders"):.2f}; scadenza {d.get("ST1_Expiration_hours")} ore; MaxTrades {d.get("MaxTrades")}.')
    elif rs == '2':
        out.append(f'- Ingresso a volatilita: entra nella direzione di una candela {d.get("VolCandles","1")}x su TF del set quando il range supera {d.get("DevFactor")} x ATR({d.get("AtrPeriod")}) e almeno {px("minSize"):.2f} ({d.get("minSize")} pip).')
    sl = px('Exit_stop'); tp = px('Exit_limit')
    out.append(f'- Stop iniziale = {d.get("Exit_stop")} pip = **{sl:.2f}** dal prezzo d\'ingresso ({sl/P*100:.2f}% del prezzo); take profit = {d.get("Exit_limit")} pip = **{tp:.2f}** ({tp/P*100:.2f}%). Rapporto TP/SL = {tp/sl:.2f}.')
    if num(d.get('Exit_TrailSL_Start')) > 0 and num(d.get('Exit_TrailSL_size')) > 0:
        out.append(f'- Trailing SL: parte quando il trade e in profitto di {px("Exit_TrailSL_Start"):.2f} ({d.get("Exit_TrailSL_Start")} pip); poi lo stop segue a {px("Exit_TrailSL_size"):.2f} dal prezzo (passo minimo {d.get("Exit_TrailSL_step")}).')
    else:
        out.append('- Trailing SL: spento.')
    if num(d.get('Exit_TrailTP_Start')) > 0 and num(d.get('Exit_TrailTP_size')) > 0:
        out.append(f'- Trailing TP: se il trade va CONTRO di {px("Exit_TrailTP_Start"):.2f} ({d.get("Exit_TrailTP_Start")} pip), il take profit viene portato a {px("Exit_TrailTP_size"):.2f} dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.')
    else:
        out.append('- Trailing TP: spento.')
    if num(d.get('Exit_BE_start')) > 0:
        out.append(f'- Break-even: a profitto {px("Exit_BE_start"):.2f} ({d.get("Exit_BE_start")} pip) lo stop va in pari + {px("Exit_BE_extra_pips"):.2f}.')
    else:
        out.append('- Break-even: spento.')
    hs = num(d.get('VirtualSL_Safety_Hardstop_dist'))
    if hs > 0: out.append(f'- Hard SL di sicurezza: uno stop VERO sul broker {hs*pip*f:.2f} OLTRE lo stop dell\'EA (serve solo se il terminale si disconnette).')
    ko = d.get('KillOpen') == 'true'; kp = d.get('KillPending') == 'true'
    out.append(f'- Fine giornata del venerdi alle {d.get("FridayEnd")}: ' + ('chiude le posizioni' if ko else 'NON chiude le posizioni aperte') + ' e ' + ('cancella i pendenti' if kp else 'NON cancella i pendenti') + f'; lotto = StartLots {d.get("StartLots")} (Risk {d.get("Risk")}).')
    if d.get('MondayStart') and d.get('MondayStart') != '00:00' or (d.get('MondayEnd') not in (None, '23:59', '00:00')):
        out.append(f'- Finestra di trading (lun-ven): {d.get("MondayStart")}-{d.get("MondayEnd")} (Time_Source {d.get("Time_Source")}). Fuori finestra non piazza pendenti.')
    return '\n'.join(out), sym

md = open(SRC, encoding='utf-8').read().split('\n')
# separa sezioni "### "
secs = []; cur = None
for l in md:
    if l.startswith('### '):
        cur = [l]; secs.append(cur)
    elif l.startswith('## ') and cur is not None:
        cur = None
    elif cur is not None:
        cur.append(l)

# mappa magic -> EA
mag = []
for s in secs:
    name = s[0][4:].split(' - ')[0].split(' (')[0].strip()
    txt = '\n'.join(s)
    m = re.search(r'\| Profili \| (.*) \|', txt)
    if m:
        for a in re.finditer(r'(PROP|MEDIO|ALTO): StartLots ([\d.]+), magic (\d+), commento "([^"]*)"', m.group(1)):
            mag.append((a.group(3), name, a.group(1), a.group(2), a.group(4)))
mag.sort()

H = []
P = H.append
P('# CONOSCENZA DEGLI EA PER IL BOT - COSA FA OGNI EA, LIVELLO PER LIVELLO')
P(f'Data: {DATA}. Preparato da Claude (sessione cloud) per Claudio. Uso privato: contiene nomi, magic, lotti.')
P('')
P('## 0. Regole per chi legge (il bot)')
P('- Questo file descrive gli EA della flotta di Claudio. **Non e un consiglio di trading.** Non dare mai consigli su lotti, taglie o acquisti: decide Claudio.')
P('- **Non inventare.** Se un dettaglio non e scritto qui, rispondi "non lo so, non e nel file" e di cosa servirebbe per saperlo (es. lo screenshot del pendente, il log degli Esperti, la riga di controllo). Le parti marcate NON VERIFICATO sono ipotesi.')
P('- Gli EA nostri da zero (GoldenZoe, GoldenArtu, ClauBigben, GoldichiClau) hanno il codice e le regole sono certe. Tutti gli altri sono SET di un motore chiuso (UBS di Wim, `.ex5` mai letto): la loro logica e ricostruita dal manuale e dai parametri; le distanze sono calcolate, non lette da un ordine reale.')
P('- Non puoi cambiare set, magic o commento di un EA acceso. Per il bot di trading: non piazzare ordini con i magic della flotta (vedi tabella 2); i tuoi magic sono altri.')
P('- Per leggere un trade reale usa il **magic** e il **commento** (tabella 2). Un trade senza magic (0) e un\'operazione manuale.')
P('- Orari: server BCM = UTC+1 fisso (ora italiana d\'inverno, un\'ora indietro d\'estate); server FTMO = New York + 7 ore (ora italiana + 1). I set `FTMO/` hanno gli orari gia spostati.')
P('- Il file e lungo (circa 30.000 token): non rileggerlo tutto a ogni domanda. Usa l\'indice (sezione 4) o cerca il nome o il magic (sezione 2) e leggi solo quella scheda piu le sezioni 0-1.')
P('- Quando una cifra e una misura (PF, drawdown) e riferita a finestre storiche in cui oro e indici salivano: non e un\'aspettativa.')
P('')
P('## 1. Come si legge un ordine del motore UBS (valido per quasi tutti i set)')
P('')
P('**Unita.** Ogni distanza del set (stop, target, trailing, offset, distanze minime) e in "pip" e viene moltiplicata per un **fattore**:')
P('- se `ATRDefault > 0`: fattore = ATR corrente (periodo `ATR_Period`, TF `ATR_Timeframe`) / `ATRDefault` (le distanze si allargano con la volatilita);')
P('- altrimenti se `DefaultValue > 0`: fattore = prezzo corrente / `DefaultValue` (le distanze crescono col prezzo; esempio del manuale: SL 1000 con prezzo di riferimento 2000 diventa 2000 se l\'oro e a 4000);')
P('- se entrambi 0: distanze fisse.')
P('1 pip = 0,01 unita di prezzo (verificato su oro e su JP225; per gli altri simboli e un\'assunzione). Quindi la distanza reale in prezzo = valore del set x 0,01 x fattore.')
P('')
P('**Ingresso S/R (`Run_Strategy=1`).** Trova massimi e minimi "pivot": un massimo conta se ha `ST1_HL_strength_L` candele piu basse a sinistra e `_R` a destra, entro `ST1_countback` candele, sul TF `ST1_Timeframe` (0 = TF del grafico). Piazza un **Buy Stop** vicino al massimo e un **Sell Stop** vicino al minimo (offset `ST1_UpDiff` / `ST1_DownDiff`, segno non verificato). Non piazza se il prezzo e a meno di `ST1_MinDist_to_HL` dal livello. I pendenti scadono dopo `ST1_Expiration_hours` o al venerdi. Nessun filtro di trend: prende le rotture.')
P('**Ingresso a volatilita (`Run_Strategy=2`).** Entra a mercato (o con pendente) nella direzione di una candela che supera `DevFactor` x ATR e almeno `minSize` pip.')
P('**Uscite.** Stop e target fissi alla creazione del trade (`Exit_stop`, `Exit_limit`); **Trailing SL** (lo stop segue il prezzo dopo un profitto minimo); **Trailing TP** (NON fa correre i vincenti: se il trade va contro per `Start`, il TP viene avvicinato al prezzo, quindi un rimbalzo chiude in piccola perdita invece dello stop pieno); **Break-even** (dipende dal set: vedi l\'esempio di ogni scheda); **Hard SL** (stop vero lontano, solo anti-disconnessione).')
P('**Venerdi.** Alle 20:30 BCM (21:30 FTMO) `KillOpen` chiude le posizioni e `KillPending` cancella i pendenti. Eccezioni documentate nelle schede (GinoLeo con KillPending falso; DaxZoe con KillOpen falso).')
P('**Cosa NON fa nessun set:** niente martingala, niente griglia, nessun hedging, un solo lato per volta se MaxTrades=1.')
P('')
P('## 2. Mappa magic -> EA (per riconoscere un trade)')
P('')
P('| Magic | EA | Profilo | Lotti set | Commento |')
P('|---|---|---|---|---|')
own = [('972311', 'GoldenZoe (trend H4 oro)', 'PROP', 'rischio %', 'GoldenZoe Buy/Sell'), ('972312', 'GoldenZoe', 'MEDIO', 'rischio %', 'GoldenZoe Buy/Sell'), ('972313', 'GoldenZoe', 'ALTO', 'rischio %', 'GoldenZoe Buy/Sell'),
       ('972321', 'GoldenZoe versione venerdi', 'PROP', 'rischio %', 'GoldenZoe Buy/Sell'), ('972322', 'GoldenZoe versione venerdi', 'MEDIO', 'rischio %', 'GoldenZoe Buy/Sell'), ('972323', 'GoldenZoe versione venerdi', 'ALTO', 'rischio %', 'GoldenZoe Buy/Sell'),
       ('974311', 'GoldenArtu (breakout oro dopo compressione)', '-', 'rischio %', 'GoldenArtu Buy/Sell'), ('976302', 'ClauBigben (RSI pullback GBPUSD)', '-', 'rischio %', 'ClauBigben'), ('979101', 'GoldichiClau (Ichimoku oro)', '-', 'rischio %', 'GoldichiClau Buy/Sell'),
       ('779001', 'Guardian (non apre ordini: chiude tutto a soglia)', '-', '-', '-')]
for a in own: P('| ' + ' | '.join(a) + ' |')
for m in mag: P(f'| {m[0]} | {m[1]} | {m[2]} | StartLots {m[3]} | {m[4]} |')
P('')
P('Nota: il Guardian (magic 779001) chiude TUTTO il conto, ordini manuali compresi, quando la perdita giornaliera o totale supera la soglia impostata. FestiviGuard (EA che non apre ordini) cancella i pendenti e chiude le posizioni nei giorni di festivo con chiusura anticipata del mercato.')
P('')
P('## 3. Dove girano oggi (stato dedotto dalle note, DA CONFERMARE con la fotografia dei grafici)')
P('')
P('- **Challenge FTMO 80k (conto 510359516, VPS):** GoldenZoe (venerdi), GoldenArtu, ClauBigben, GoldichiClau, GoldenEmily MEDIO, YenZoe MEDIO, DowCla MEDIO (StartLots 3 dal 25/12), StefyGold PROP, NasLory MEDIO, LoryDaq MEDIO, ScalpTommy MEDIO, JackTsla MEDIO, ArtuTsla MEDIO; DowMax caricato (profilo non registrato); Guardian e FestiviGuard attivi. DaxZoe NON caricato. Lotti: set K115 (rischio x1,15) per Emily 0,47, Stefy 0,26, YenZoe 0,10, NasLory 4,83 (dalle note: non riverificato).')
P('- **Conto reale BCM 10105439:** 17 set oro/indici con lotto fisso (profilo "P3"), piu Reaper, MaxBotOro, GinoLeoPro, YenZoe, DowCla; FestiviGuard con calendario in ora BCM.')
P('- Il bot di trading (conto demo 50503635) ha i suoi EA e i suoi magic: non sono questi.')
P('')
P('## 4. Indice degli EA con scheda')
P('')
for s in secs:
    P('- ' + s[0][4:].split(' (`')[0][:150])
P('- DaxZoe (DAX ORB Master, set di Wim, categoria B, non ancora in flotta)')
P('')
P('## 5. Schede')
P('')
nex = 0
for s in secs:
    txt = '\n'.join(s)
    # togli "Come rifare il backtest" (non serve al bot)
    out = []
    skip = False
    for l in s:
        if l.startswith('**Come rifare il backtest'): skip = True; continue
        if skip and l.strip() == '': skip = False; continue
        if skip: continue
        out.append(l)
    body = '\n'.join(out).rstrip()
    m = re.search(r'File set: (.*)', body)
    ex = None
    if m:
        paths = re.findall(r'`([^`]+\.set)`', m.group(1))
        med = [p for p in paths if 'MEDIO' in p] or paths[:1]
        if med and os.path.exists(os.path.join(REPO, med[0])):
            try: ex = esempio(med[0])
            except Exception as e: ex = None
    P(body)
    if ex:
        P('')
        P(ex[0]); nex += 1
    P('')
# DaxZoe
dz = 'forward_demo/DAXZOE_SET/FTMO/DaxZoe_MEDIO_FTMO.set'
P('### DaxZoe (DAX_M15_a, ORB Master DAX, set di Wim) - DAX 40 M15, categoria B, NON in flotta')
P('')
P('- **Filosofia:** rottura dei massimi/minimi della mattina del DAX (stesso motore S/R: pivot su M15) SOLO nella finestra 09:00-10:30 ora server FTMO (= 08:00-09:30 italiane, apertura del DAX). Fuori finestra non piazza ordini.')
P('- **Ingresso:** nella finestra, un Buy Stop sopra l\'ultimo massimo pivot e un Sell Stop sotto il minimo (1 pendente alla volta, 1 trade alla volta). Forza pivot 20 candele a sinistra e 1 a destra su M15, countback 12.')
P('- **Uscite:** stop, target e trailing sono nell esempio numerico qui sotto (scalati col prezzo, DefaultValue 30000). `KillOpen=false`: fuori finestra la posizione NON viene chiusa (il 60% delle operazioni esce dopo la fine della finestra e porta il 92% del netto); `KillOpen=true` distrugge il vantaggio (R122). Nessuna posizione attraversa il weekend nei test (0/707).')
P('- **Simbolo FTMO:** `GER40.cash` (contratto 1,00, 1 EUR per punto per lotto, sessione lun-gio 01:05-23:50, ven 01:05-22:50, spread non misurato). Profili set FTMO: PROP 1,6 / MEDIO 3,2 / ALTO 5,3 lotti, magic 998011/12/13, commento `DaxZoe <profilo>`.')
P('- **Misure:** 1 minuto 2019-25 PF 1,31 (6/7 anni positivi); a tick 2025-26 PF 1,07-1,12; **2026 gen-nov PF 0,62 su 78 operazioni (-4.022 su 80.000), dal 2025-10 PF 0,73**. Decadimento in corso: categoria B per decisione di Claudio, non promosso dai cancelli. Round R75, R121, R122, R123 (leve, in corso).')
P('- **Limiti:** edge piccolo, set di terzi ottimizzato su un periodo che include parte dei test, 1 minuto non e tick.')
P('')
P(esempio(dz)[0])
P('')
P('## 6. Cosa fare se un trade reale non coincide con questo file')
P('- Prendi magic e commento (tabella 2), simbolo, prezzo del pendente/ingresso, SL e TP veri sul server. Confronta con l\'esempio numerico: l\'ordine di grandezza (non il centesimo) deve coincidere.')
P('- Se non coincide, scrivi quale distanza non torna e proponi la riga di controllo `RIGA_CONTROLLA_STOP` o lo screenshot degli Input del grafico: non correggere il file da solo.')
P('- Non spegnere mai un EA o il Guardian, non cancellare ordini della flotta, non cambiare magic o commento di un set attivo senza che Claudio lo chieda.')
open(OUT, 'w', encoding='utf-8').write('\n'.join(H) + '\n')
print('esempi numerici:', nex, 'magic:', len(mag), 'sezioni:', len(secs))
