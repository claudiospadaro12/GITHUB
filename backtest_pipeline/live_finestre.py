import glob,re,sys,json,collections,os
src=sys.argv[1]
V=r"\b(entro|entriamo|entrare|entrata|ingresso|stop|target|take profit|tp|breakeven|break even|chiude sopra|chiude sotto|chiusura della candela|candela|range|massimo|minimo|livello|supporto|resistenza|retest|rimbalzo|rompe|rottura|breakout|conferma|filtro|regola|setup|strategia|rischio|rapporto|ratio|orario|apertura|stoploss|trailing|parziale|chiudo|vendo|compro|short|long|buy|sell)\b"
T={'notte':r'notte|asia|tokyo|sessione asiatica','orb':r'\borb\b|opening range|range di apertura','dax':r'\bdax\b|de40|ger40|germania','nasdaq':r'nasdaq|us100|nas100|\bnas\b','oro':r'\boro\b|gold|xau','supertrend':r'supertrend|super trend','ema200':r'media (a )?200|ema ?200|duecento','fibo':r'fibo|fibonacci','news':r'notizi|nfp|cpi|\bbce\b|fomc|\bfed\b','weekly':r'settimanal|weekly|giornalier|daily'}
out=[];W=90
for f in sorted(glob.glob(src+'/*.txt')):
    b=os.path.basename(f)
    if b=='errori.txt':continue
    L=[]
    for l in open(f,encoding='utf-8',errors='ignore'):
        m=re.match(r'\[(\d+):(\d+):(\d+)\] (.*)',l)
        if m:L.append((int(m[1])*3600+int(m[2])*60+int(m[3]),m[4]))
    if len(L)<30:continue
    wins=collections.defaultdict(list)
    for t,s in L:wins[t//W].append(s)
    for k,ss in wins.items():
        tx=' '.join(ss).lower()
        n=len(tx.split())
        if n<25:continue
        sc=len(re.findall(V,tx))
        tags=[a for a,p in T.items() if re.search(p,tx)]
        out.append(dict(f=b,t=k*W,n=n,sc=sc,dens=round(sc/n,3),tags=tags,tx=' '.join(ss)))
json.dump(out,open('/tmp/claude-0/live/win.json','w'))
print(len(out))
import statistics
d=sorted(o['dens'] for o in out);print([d[int(len(d)*q)] for q in (.5,.75,.9,.95,.98)])
