# R111 analisi gates: python3 -I backtest_pipeline/ubs_r111_analisi.py <pkl> <anni_csv>
import pickle,sys,csv,collections,statistics as S,datetime as D,random
P=pickle.load(open(sys.argv[1],'rb')); 
ret={int(r['anno']):float(r['rend_pct']) for r in csv.DictReader(open(sys.argv[2]),delimiter=';')}
def pf(v):
    g=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return g/l if l else float('inf')
def reg(y):
    if y in(2020,2024): return 'parz'
    r=ret[y]; return 'ribasso' if r<=-10 else 'rialzo' if r>=10 else 'laterale'
SETS=['P19','P20','P21','P24','P35','X2']; BL='abcd'
def pos(s,blocks): return [x for b in blocks for x in P[s+b]['pos']]
print('=== SFASAMENTO ORA (regola scritta: ora media ingresso k vs BCM >= 1h) - diagnosi ===')
print('Mean hour Duka k con e senza ingressi alle ore 23 (apertura domenicale):')
for s in ['P19','P20','P21','P24']:
    k=P[s+'k']['pos']; h=[x['ent'].hour+x['ent'].minute/60 for x in k]; h2=[x['ent'].hour+x['ent'].minute/60 for x in k if x['ent'].hour!=23]
    print(s,'tutti %.2f  senza ore23 %.2f  n23=%d'%(S.mean(h),S.mean(h2),len(h)-len(h2)))
print('\n=== G1-G5 (informativi se G0-orologio non regge) ===')
res={}
for s in SETS:
    d1=(s=='P35'); minop=15 if d1 else 40
    bl={b:P[s+b]['pos'] for b in BL}
    pfs={b:pf([x['pnl'] for x in bl[b]]) for b in BL}; ns={b:len(bl[b]) for b in BL}
    cov=[b for b in BL if ns[b]>=minop]
    g2=sum(1 for b in cov if pfs[b]>=1.15)>=3 and all(pfs[b]>=1.0 for b in cov)
    allp=pos(s,BL); pn=sorted([x['pnl'] for x in allp],reverse=True)
    g3op=len(allp)>=(60 if d1 else 150); pfa=pf(pn); pf3=pf(pn[3:])
    yr=collections.defaultdict(float)
    for x in allp:
        y=x['ent'].year
        if reg(y)!='parz': yr[y]+=x['pnl']
    ny=len(yr); npos=sum(1 for v in yr.values() if v>0)
    g3=g3op and pfa>=1.2 and pf3>=1.1 and npos/ny>=0.6
    rg=collections.defaultdict(list)
    for x in allp:
        r=reg(x['ent'].year)
        if r!='parz': rg[r].append(x['pnl'])
    # k 2025 ribasso informativo
    rk=[x['pnl'] for x in P[s+'k']['pos'] if x['ent'].year==2025]
    g4=pf(rg['ribasso']+rg['laterale'])>=1.1
    dur=sorted((x['ext']-x['ent']).total_seconds()/3600 for x in allp); dm=dur[len(dur)//2]
    swap=0
    if dm>12:
        for x in allp:
            nd=(x['ext']-x['ent']).total_seconds()/86400; swap+= 10*x['px']*0.10*nd/365
        pfs5=pf([x['pnl']-(10*x['px']*0.10*((x['ext']-x['ent']).total_seconds()/86400)/365) for x in allp])
    else: pfs5=None
    res[s]=dict(pfs=pfs,ns=ns,g2=g2,pfa=pfa,pf3=pf3,n=len(allp),npos=npos,ny=ny,g3=g3,rg={k:(len(v),round(pf(v),2)) for k,v in rg.items()},pf_rb_lat=pf(rg['ribasso']+rg['laterale']),g4=g4,dm=dm,pfs5=pfs5,yr={y:round(v) for y,v in sorted(yr.items())},pf2025=pf(rk))
    r=res[s]
    print('\n',s,'blocchi PF',{b:(ns[b],round(pfs[b],2)) for b in BL},'G2',g2)
    print('   aggregato a-d: n',len(allp),'PF %.2f senza top3 %.2f anni +%d/%d G3'%(pfa,pf3,npos,ny),g3)
    print('   regimi (a-d, anni completi):',r['rg'],'PF ribasso+laterale %.2f G4'%r['pf_rb_lat'],g4,'| 2025 (k, ribasso) PF %.2f'%r['pf2025'])
    print('   durata mediana %.1f h'%dm,'G5 PF con swap 10%%:',None if pfs5 is None else round(pfs5,2))
    print('   netto per anno:',r['yr'])
print('\n=== riepilogo candidati ===')
for s in SETS:
    r=res[s]; ok=r['g2'] and r['g3'] and r['g4'] and (r['pfs5'] is None or r['pfs5']>=1.1)
    print(s,'G2',r['g2'],'G3',r['g3'],'G4',r['g4'],'G5',None if r['pfs5'] is None else r['pfs5']>=1.1,'=> CANDIDATO' if ok else '=> no')
# previsioni
print('\n=== previsioni ===')
print('P5 PF aggregato a-d P19 < 1,96:',round(res['P19']['pfa'],2),res['P19']['pfa']<1.96)
print('P6 >=4/6 set con PF aggregato a-d >= 1,00:',sum(1 for s in SETS if res[s]['pfa']>=1),'/6')
rb=[];ri=[]
for s in SETS:
    for x in pos(s,BL):
        r=reg(x['ent'].year)
        if r=='ribasso': rb.append(x['pnl'])
        if r=='rialzo': ri.append(x['pnl'])
print('P7 ribasso accorpato %.2f (n %d) < rialzo accorpato %.2f (n %d):'%(pf(rb),len(rb),pf(ri),len(ri)),pf(rb)<pf(ri))
w=0
for s in SETS:
    y=collections.defaultdict(list)
    for x in pos(s,BL): y[x['ent'].year].append(x['pnl'])
    py={k:pf(v) for k,v in y.items() if len(v)>=1}
    worst=min(py,key=py.get); print('  ',s,'anno peggiore',worst,round(py[worst],2)); w+=(worst==2020)
print('P8 2020 anno peggiore per >=3 set:',w)
print('P9 P19 >=100 op per blocco:',{b:res['P19']['ns'][b] for b in BL})
print('P10 PF ribasso >= 1,10 per almeno un set:',[ (s,res[s]['rg'].get('ribasso')) for s in SETS])
