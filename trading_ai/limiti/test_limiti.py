import time, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import limiti as L
base = {"conto_ammesso": 50503635, "solo_demo": True, "magic": 999100, "simboli_ammessi": ["XAUUSD"],
        "lotto_max_per_ordine": 1.0, "lotti_max_aperti_totali": 2.0, "perdita_max_per_operazione": 10.0,
        "perdita_max_giornaliera": 30.0, "ordini_max_al_giorno": 5, "scadenza_proposta_secondi": 600,
        "stop_loss_obbligatorio": True}   # valori SOLO di prova del test, non raccomandazioni
st = {"conto": 50503635, "demo": True, "lotti_aperti": 0, "perdita_oggi": 0, "ordini_oggi": 0}
o = {"simbolo": "XAUUSD", "lotto": 0.5, "sl": 3000.0, "magic": 999100, "rischio": 5.0, "creato_ts": time.time()}
def t(nome, atteso, ordine=o, stato=st, lim=base):
    ok, m = L.verifica(ordine, stato, lim)
    print(('PASSA ' if ok == atteso else 'ERRORE'), nome, m); assert ok == atteso
t('ordine valido', True)
t('limiti null => rifiuta', False, lim=json.load(open(L.LIM_FILE)))
t('conto reale', False, stato={**st, "conto": 10105439})
t('conto non demo', False, stato={**st, "demo": None})
t('simbolo fuori lista', False, ordine={**o, "simbolo": "EURUSD"})
t('lotto troppo grande', False, ordine={**o, "lotto": 2.0})
t('senza stop loss', False, ordine={**o, "sl": None})
t('rischio troppo alto', False, ordine={**o, "rischio": 50.0})
t('perdita giornaliera superata', False, stato={**st, "perdita_oggi": 28.0})
t('proposta scaduta', False, ordine={**o, "creato_ts": time.time() - 1000})
t('magic sbagliato', False, ordine={**o, "magic": 1})
open(L.STOP_FILE, 'w').close(); t('interruttore STOP', False); os.remove(L.STOP_FILE)
assert L.chat_autorizzata(123, '123') and not L.chat_autorizzata(124, '123') and not L.chat_autorizzata(1, '')
print('TUTTI I TEST OK')
