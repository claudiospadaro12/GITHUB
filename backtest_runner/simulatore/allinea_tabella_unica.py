import csv,re,collections
R='/home/user/GITHUB/report/'
rows=collections.OrderedDict()
def put(ea,mk,orig,fin,reg,pf,n):
    d=rows.setdefault(ea,dict(ea=ea,mercato=mk,origine=orig,finestra=fin)); d[reg]=(float(pf),int(n))
ren={'ArtùGolden':'ArtuGolden','GoldNewC':'ZoeGoldie','LiveportD':'GoldHarbor','DtpMain':'DayGoldie (fuori flotta)'}
for r in csv.DictReader(open(R+'ALLINEA_TABELLA_PF_PER_REGIME_ORO_2026-12-21.csv'),delimiter=';'):
    if r['ea'].startswith('K0') or r['ea']=='GoldReap05' and False: continue
    put(ren.get(r['ea'],r['ea']),'XAUUSD H1/D1','set UBS (nostro profilo)','2013-15 / 2020-26 (1 min)',r['regime'],r['pf'],r['n'])
for r in csv.DictReader(open(R+'ALLINEA_REGIMI_NON_ORO_PER_REGIME_2026-12-21.csv'),delimiter=';'):
    e=r['ea']
    if e in('Reaper v1 (Wim)','MaxBotOro v2','Phantom v2'):
        put(e,'XAUUSD','set Wim (v2 nostri lotti)','1 anno per regime (2013/2018/2020+2025)',r['regime'],r['pf'],r['n']); continue
    put(e,r['mercato'],'set UBS (nostro profilo)','vedi note (1 min)',r['regime'],r['pf'],r['n'])
txt=open(R+'ALLINEA_PF_RIPESATI_RISULTATI_2026-12-21.txt').read().split('\n')
cur=None; names={'Zoe_V2':'GoldenZoe V2 (venerdi)','Goldichi_v310':'GoldichiClau v3.10','Artu_P3':'GoldenArtu P3'}
blk=None
for l in txt:
    m=re.match(r'^\W*(Zoe_V2|Zoe_V0|Goldichi_v310|Artu_P3)',l.strip())
    if m: blk=m.group(1)
    m=re.match(r'\s*(rialzo|ribasso|laterale)\s+n=\s*(\d+).*PF\s+([\d.]+)',l)
    if m and blk in names: put(names[blk],'XAUUSD','EA nostro da zero (replica Python)','2004-26 ripesata swap 5,5%',m.group(1),m.group(3),m.group(2))
put('YenZoe','USDJPY','set UBS (nostro profilo)','vedi note (1 min)','ribasso',1.16,49)
put('ZoeNikkey','225JPY','set UBS (nostro profilo)','vedi note (1 min)','ribasso',2.46,88)
put('ZoeNikkey','225JPY','set UBS (nostro profilo)','vedi note (1 min)','laterale',2.62,64)
put('KiraTsla','TSLAD_T','set UBS (nostro profilo)','vedi note (1 min)','laterale',1.70,48)
put('ArtuTsla','TSLAD_T','set UBS (nostro profilo)','vedi note (1 min)','laterale',1.72,58)
put('JackTsla','TSLAD_T','set UBS (nostro profilo)','vedi note (1 min)','laterale',0.81,46)
def f(v): return 'n/d' if v is None else f'{v[0]:.2f} ({v[1]})'
def esito(d):
    c=[d.get(k) for k in('ribasso','laterale')]
    if any(x is not None and x[0]<1.10 and x[1]>=30 for x in c): return 'NO (sotto 1,10)'
    if d['ea']=='ZoeNikkey': return 'n/g (storico 0-3%, spread 0: solo relativo)'
    if any(x is None or x[1]<30 for x in c): return 'n/g (regime non coperto o < 30 op)'
    return 'regge (entrambi >= 1,10)'
out=list(rows.values())
for d in out: d['esito']=esito(d)
order=lambda d:({'regge':0,'NO (':1,'n/g (':2}[d['esito'][:5] if d['esito'].startswith('regge') else d['esito'][:4]+(' (' if d['esito'].startswith(('NO','n/g')) else '')] if False else (0 if d['esito'].startswith('regge') else 1 if d['esito'].startswith('NO') else 2),d['ea'])
out.sort(key=order)
with open(R+'ALLINEA_TABELLA_UNICA_PER_REGIME_2026-12-21.csv','w',newline='') as fh:
    w=csv.writer(fh,delimiter=';'); w.writerow(['ea','mercato','origine','finestra','rialzo_PF_n','ribasso_PF_n','laterale_PF_n','esito_ostili'])
    for d in out: w.writerow([d['ea'],d['mercato'],d['origine'],d['finestra'],f(d.get('rialzo')),f(d.get('ribasso')),f(d.get('laterale')),d['esito']])
import json; json.dump(out,open('/tmp/claude-0/s/543974571352/scratchpad/tabella_unica.json','w'),default=list)
print(len(out)); 
for d in out: print(d['ea'][:28].ljust(28),f(d.get('rialzo')).ljust(12),f(d.get('ribasso')).ljust(12),f(d.get('laterale')).ljust(12),d['esito'])
