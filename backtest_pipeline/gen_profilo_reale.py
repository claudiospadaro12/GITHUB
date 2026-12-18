#!/usr/bin/env python3
"""Genera il profilo MT5 REALE_P3 (un chartNN.chr per set UBS) usando come modello il chart01.chr
salvato da MT5 con GoldenCla (PROVA1). Gli input vengono presi dai file *_REALE.set e confrontati."""
import sys, re, random, glob, os, zipfile
BASE = os.path.dirname(os.path.abspath(__file__)) + '/..'
MOD = BASE + '/backtest_pipeline/modelli/chart_UBS_modello.chr'
SETD = BASE + '/forward_demo/CONTO_REALE_P3/'
OUT = BASE + '/forward_demo/CONTO_REALE_P3/PROFILO_REALE_P3/'
# nome, simbolo, tipo periodo, dimensione, cifre, descrizione
SETS = [
 ('GoldenCla','XAUUSD',1,1,2),('GoldenTommy','XAUUSD',1,4,2),('GoldenLory','XAUUSD',1,1,2),
 ('GoldenNiky','XAUUSD',1,4,2),('GoldenMax','XAUUSD',1,1,2),('GoldenEmily','XAUUSD',1,1,2),
 ('ArtuGolden','XAUUSD',2,1,2),('ZoeGoldie','XAUUSD',2,1,2),('StefyGold','XAUUSD',1,1,2),
 ('GoldHarbor','XAUUSD',2,1,2),('MaxGold','XAUUSD',1,1,2),('ClauOro','XAUUSD',2,1,2),
 ('YenZoe','USDJPY',2,1,3),('DowCla','U30USD',0,15,1),('GinoLeoPro','XAUUSD',2,1,2)]
DESC = {'XAUUSD':'Gold vs US Dollar','USDJPY':'US Dollar vs Japanese Yen','U30USD':'US Wall Street 30 Index'}

def readset(f):
    b = open(f,'rb').read()
    s = b.decode('utf-16') if b[:2]==b'\xff\xfe' else b.decode('utf-8','replace')
    d = {}
    for x in s.splitlines():
        if not x or x.startswith(';'): continue
        k,_,v = x.partition('='); d[k] = v.split('||')[0]
    return d

def main():
    t = open(MOD,'rb').read().decode('utf-16')
    L = t.split('\r\n')
    i0 = L.index('<inputs>'); i1 = L.index('</inputs>')
    head, inp, tail = L[:i0+1], L[i0+1:i1], L[i1:]
    random.seed(20261218)
    tot_err = 0
    for n,(nome,sym,pt,ps,dg) in enumerate(SETS, 1):
        st = readset(SETD+nome+'_REALE.set')
        if st.get('ForceSymbol') != sym: print('ERRORE simbolo', nome, st.get('ForceSymbol'), sym); tot_err += 1
        H = []
        for l in head:
            if l.startswith('id='): l = 'id=%d' % random.randint(10**17, 10**18-1)
            elif l.startswith('symbol='): l = 'symbol='+sym
            elif l.startswith('description='): l = 'description='+DESC[sym]
            elif l.startswith('period_type='): l = 'period_type=%d' % pt
            elif l.startswith('period_size='): l = 'period_size=%d' % ps
            elif l.startswith('digits='): l = 'digits=%d' % dg
            H.append(l)
        I = []; applicati = 0
        for l in inp:
            k,_,v = l.partition('=')
            if k in st and not st[k].startswith('---') and not k.strip().startswith('#'):
                l = k+'='+st[k]; applicati += 1
            I.append(l)
        # controllo: ogni chiave del set presente nel modello ha il valore giusto
        cv = {l.partition('=')[0]: l.partition('=')[2] for l in I}
        err = [k for k in st if k in cv and not st[k].startswith('---') and not k.strip().startswith('#') and cv[k] != st[k]]
        mancanti = [k for k in st if k not in cv and not st[k].startswith('---') and not k.strip().startswith('#')]
        for k in ('StartLots','Risk','EA_MagicNumber','EA_Comment','AdjustLotsizeToVariableValues','FridayEnd','KillOpen','ForceSymbol'):
            if cv.get(k) != st.get(k): print('ERRORE', nome, k, cv.get(k), st.get(k)); tot_err += 1
        if err: print('ERRORE valori', nome, err[:5]); tot_err += 1
        print('%02d %-12s %s %d/%d  input applicati %d  assenti nel modello %s  lotto %s magic %s' % (n,nome,sym,pt,ps,applicati,mancanti,cv['StartLots'],cv['EA_MagicNumber']))
        txt = '\r\n'.join(H+I+tail)
        open(OUT+'chart%02d.chr' % n,'wb').write(b'\xff\xfe'+txt.encode('utf-16-le'))
    print('errori totali:', tot_err)
    # zip senza barre rovesciate
    zp = BASE+'/forward_demo/CONTO_REALE_P3/PROFILO_REALE_P3.zip'
    with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED) as z:
        for f in sorted(glob.glob(OUT+'chart*.chr')): z.write(f, os.path.basename(f))
    print(zp, os.path.getsize(zp))
    return tot_err
if __name__ == '__main__': sys.exit(main())
