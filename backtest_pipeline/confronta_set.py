#!/usr/bin/env python3
"""Confronta due file .set UBS (UTF-16 o testo) parametro per parametro: CONSEGNATO (quello che si carica sul grafico) contro PROVATO (quello usato nel tester).
Uso: confronta_set.py consegnato.set provato.set  |  confronta_set.py --zip prova.zip nome_nel_zip consegnato.set
Le differenze si dividono in ATTESE (identita e adattamenti al broker: magic, commento, simbolo, orario del venerdi, lotto di scala) e DA CONTROLLARE (tutto il resto).
Controlli fissi: Risk deve essere 0 e StartLots uguale (il tester impone Risk=0, un Risk diverso cambia il lotto: errore StefyGold 11/12)."""
import re, sys, zipfile
# Risk: il tester lo impone a 0 con la riga di lancio, il file provato puo avere altro: e attesa solo se il CONSEGNATO e 0
ATTESE = {'EA_Comment', 'EA_MagicNumber', 'ForceSymbol', 'FridayEnd'}
def leggi(b):
    t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8', 'ignore')
    P = {}
    for l in t.splitlines():
        m = re.match(r'(\w+)=([^|\r\n]*)', l.strip())
        if m: P[m.group(1)] = m.group(2).strip()
    return P
def num(a, b):
    try: return float(a) == float(b)
    except ValueError: return a == b
def confronta(cons, prov, nome=''):
    A, B = leggi(cons), leggi(prov); righe = []; ko = False
    for k in sorted(set(A) | set(B)):
        a, b = A.get(k), B.get(k)
        if a is None or b is None or not num(a, b):
            cat = 'ATTESA' if (k in ATTESE or (k == 'Risk' and a == '0')) else 'DA CONTROLLARE'
            if cat != 'ATTESA': ko = True
            righe.append((cat, k, 'assente' if b is None else b, 'assente' if a is None else a))
    if A.get('Risk') != '0': righe.append(('ERRORE', 'Risk', '0 (tester)', A.get('Risk'))); ko = True
    return righe, ko, len(A), len(B)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == '--zip': prov = zipfile.ZipFile(a[1]).read(a[2]); cons = open(a[3], 'rb').read()
    else: cons = open(a[0], 'rb').read(); prov = open(a[1], 'rb').read()
    r, ko, na, nb = confronta(cons, prov)
    print('parametri consegnato %d / provato %d' % (na, nb))
    for c, k, p, d in r: print('%-15s %-34s provato=%-14s consegnato=%s' % (c, k, p, d))
    print('ESITO:', 'DA CONTROLLARE' if ko else 'OK (solo differenze attese)')
