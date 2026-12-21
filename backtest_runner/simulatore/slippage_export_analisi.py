"""Analisi del CSV ABTG_SlippageExport (FTMO). Uso: python3 -I slippage_export_analisi.py <csv>"""
import sys, csv, random, statistics as st
random.seed(7)
rows=list(csv.DictReader(open(sys.argv[1],encoding='latin-1'),delimiter=';'))
def f(x):
    try: return float(x)
    except: return 0.0
def ci(v,fn):
    b=sorted(fn(random.choices(v,k=len(v))) for _ in range(20000)); return b[1000],b[19000]
ent=[];sl=[];tp=[]
for r in rows:
    if not r['simbolo']: continue
    buy=(r['tipo_deal']=='0'); en=r['entry']; opx=f(r['ord_prezzo']); px=f(r['prezzo_deal']); ot=r['ord_tipo']; rs=r['reason']
    if en=='0' and ot in ('4','5','6','7') and opx>0:
        adv=(px-opx) if buy else (opx-px)
        d=dict(sym=r['simbolo'],t=r['tempo_server'],mag=r['magic'],buy=buy,opx=opx,px=px,adv=adv,tick=int(r['tick_n']),
               trig=(f(r['trig_ask']) if buy else f(r['trig_bid'])),trigspr=f(r['trig_ask'])-f(r['trig_bid']),rit=int(r['ritardo_ms']),vol=f(r['volume']))
        if d['tick']>0 and d['trig']>0:
            d['gap']=(d['trig']-opx) if buy else (opx-d['trig']); d['post']=d['adv']-d['gap']
        ent.append(d)
    if en=='1' and rs=='4' and f(r['ord_prezzo'])>0:
        adv=(px-f(r['ord_prezzo'])) if buy else (f(r['ord_prezzo'])-px)
        sl.append(dict(sym=r['simbolo'],t=r['tempo_server'],mag=r['magic'],adv=adv))
    if en=='1' and rs=='5':
        adv=(px-f(r['ord_prezzo'])) if buy else (f(r['ord_prezzo'])-px)
        tp.append(dict(sym=r['simbolo'],adv=adv))
print('ORDINI/DEAL letti',len(rows))
print('\nINGRESSI SU ORDINE STOP (adv = peggio del prezzo richiesto, in unita di prezzo):')
for d in ent: print('  %-9s %s mag %-7s vol %-6.2f ord %-10.2f fill %-10.2f adv %6.2f %s'%(d['sym'],d['t'],d['mag'],d['vol'],d['opx'],d['px'],d['adv'],
    ('| gap al trigger %.2f + dopo %.2f | spread al trigger %.2f | ritardo %d ms'%(d['gap'],d['post'],d['trigspr'],d['rit'])) if 'gap' in d else ''))
for sym in sorted(set(d['sym'] for d in ent)):
    v=[d['adv'] for d in ent if d['sym']==sym]
    if len(v)>=2: print('  >> %s ingressi stop n=%d media %.3f mediana %.3f max %.3f'%(sym,len(v),st.mean(v),st.median(v),max(v)))
g=[d['adv'] for d in ent if d['sym']=='XAUUSD']
print('\nORO ingressi stop: n=%d media %.3f IC90 (%.2f, %.2f) mediana %.3f IC90 (%.2f, %.2f)'%(len(g),st.mean(g),*ci(g,st.mean),st.median(g),*ci(g,st.median)))
g2=[d for d in ent if d['sym']=='XAUUSD' and 'gap' in d]
print('  con tick n=%d: gap medio al trigger %.2f, mossa dopo il trigger media %.2f; spread al trigger medio %.2f (min %.2f max %.2f); ritardo trigger->fill ms: %s'%(
  len(g2),st.mean(d['gap'] for d in g2),st.mean(d['post'] for d in g2),st.mean(d['trigspr'] for d in g2),min(d['trigspr'] for d in g2),max(d['trigspr'] for d in g2),sorted(d['rit'] for d in g2)))
print('  mediana ritardo %d ms; ritardo > 1000 ms in %d su %d'%(st.median(d['rit'] for d in g2),sum(d['rit']>1000 for d in g2),len(g2)))
print('\nUSCITE SU STOP LOSS (reason 4): per simbolo')
for sym in sorted(set(d['sym'] for d in sl)):
    v=[d['adv'] for d in sl if d['sym']==sym]
    extra=''
    if len(v)>=3: lo,hi=ci(v,st.mean); extra=' IC90 (%.3f, %.3f)'%(lo,hi)
    print('  %-9s n=%2d media %.3f mediana %.3f min %.3f max %.3f%s'%(sym,len(v),st.mean(v),st.median(v),min(v),max(v),extra))
print('\nUSCITE SU TAKE PROFIT (reason 5): per simbolo')
for sym in sorted(set(d['sym'] for d in tp)):
    v=[d['adv'] for d in tp if d['sym']==sym]
    if sym in ('XAUUSD','TSLA','US30.cash','US100.cash','USDJPY'): print('  %-9s n=%2d media %.3f'%(sym,len(v),st.mean(v)))
print('\nCOMMISSIONI (per deal, valuta conto):')
for sym in ('XAUUSD','USDJPY','US30.cash','US100.cash','TSLA'):
    v=[(abs(f(r['commissione'])),f(r['volume']),f(r['prezzo_deal'])) for r in rows if r['simbolo']==sym and r['tipo_deal'] in ('0','1')]
    if v:
        cpl=[c/l for c,l,p in v if l>0]; print('  %-9s n=%d commissione per lotto mediana %.3f (min %.3f max %.3f)'%(sym,len(v),st.median(cpl),min(cpl),max(cpl)))
for r in rows:
    if r['simbolo']=='TSLA' and r['entry']=='0': print('  TSLA ingresso vol %s prezzo %s commissione %s = %.5f%% del nozionale USD'%(r['volume'],r['prezzo_deal'],r['commissione'],abs(f(r['commissione']))/(f(r['volume'])*f(r['prezzo_deal']))*100/1.07))
print('\nVOLUMI TSLA ingressi:',[(r['magic'],r['volume']) for r in rows if r['simbolo']=='TSLA' and r['entry']=='0'])
