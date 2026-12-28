"""Controlli degli ordini in CODICE, non nel prompt. Fail-closed: qualunque limite
mancante (null) o dato mancante => ordine RIFIUTATO. Nessuna dipendenza esterna."""
import json, os, csv, time
from datetime import datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIM_FILE = os.path.join(BASE, 'limiti.json')
STOP_FILE = os.path.join(BASE, 'STOP')          # se esiste, nessun ordine passa
DIARIO = os.path.join(BASE, 'diario', 'decisioni.csv')

def carica():
    with open(LIM_FILE, encoding='utf-8') as f:
        return json.load(f)

def chat_autorizzata(chat_id, atteso):
    """Il bot risponde SOLO a questo chat id (da .env, mai nel repo)."""
    return atteso not in (None, '') and str(chat_id) == str(atteso)

def verifica(ordine, stato, lim=None, adesso=None):
    """ordine: dict con simbolo, lotto, sl, magic, rischio (perdita se va a SL, in valuta conto),
    creato_ts (epoch della proposta).
    stato: dict con conto, demo (bool), lotti_aperti, perdita_oggi, ordini_oggi.
    Ritorna (ok, motivi)."""
    lim = lim or carica()
    adesso = adesso if adesso is not None else time.time()
    m = []
    if os.path.exists(STOP_FILE): m.append('interruttore STOP attivo')
    if stato.get('conto') != lim.get('conto_ammesso'): m.append('conto diverso da quello ammesso')
    if lim.get('solo_demo') and stato.get('demo') is not True: m.append('conto non dichiarato demo')
    if ordine.get('magic') != lim.get('magic'): m.append('magic diverso')
    amm = lim.get('simboli_ammessi') or []
    if ordine.get('simbolo') not in amm: m.append('simbolo non ammesso (lista vuota o assente)')
    def lim_(k):
        v = lim.get(k)
        if v is None: m.append(f'limite {k} non impostato'); return None
        return v
    lmax = lim_('lotto_max_per_ordine')
    if lmax is not None and not (0 < float(ordine.get('lotto', 0)) <= lmax): m.append('lotto oltre il massimo o non valido')
    ltot = lim_('lotti_max_aperti_totali')
    if ltot is not None and stato.get('lotti_aperti', 0) + float(ordine.get('lotto', 0)) > ltot: m.append('lotti aperti totali oltre il massimo')
    pmax = lim_('perdita_max_per_operazione')
    if pmax is not None and not (0 < ordine.get('rischio', 0) <= pmax): m.append('rischio per operazione oltre il massimo o non calcolato')
    pgio = lim_('perdita_max_giornaliera')
    if pgio is not None and stato.get('perdita_oggi', 0) + ordine.get('rischio', 0) > pgio: m.append('perdita giornaliera oltre il massimo')
    nmax = lim_('ordini_max_al_giorno')
    if nmax is not None and stato.get('ordini_oggi', 0) + 1 > nmax: m.append('ordini giornalieri oltre il massimo')
    sc = lim_('scadenza_proposta_secondi')
    if sc is not None and adesso - ordine.get('creato_ts', 0) > sc: m.append('proposta scaduta')
    if lim.get('stop_loss_obbligatorio') and not ordine.get('sl'): m.append('stop loss mancante')
    return (len(m) == 0, m)

def registra(ordine, ok, motivi):
    os.makedirs(os.path.dirname(DIARIO), exist_ok=True)
    nuovo = not os.path.exists(DIARIO)
    with open(DIARIO, 'a', newline='', encoding='utf-8') as f:
        w = csv.writer(f, delimiter=';')
        if nuovo: w.writerow(['ora', 'simbolo', 'lotto', 'sl', 'esito', 'motivi'])
        w.writerow([datetime.now().isoformat(timespec='seconds'), ordine.get('simbolo'), ordine.get('lotto'),
                    ordine.get('sl'), 'OK' if ok else 'RIFIUTATO', ' | '.join(motivi)])
