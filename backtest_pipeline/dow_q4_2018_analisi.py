# R114: python3 -I dow_q4_2018_analisi.py <cartella_estratta/>   (criteri: report/UBS_R114_CRITERI_2026-12-26.md)
import glob,re,sys,collections,datetime as D
sys.path.insert(0,'/home/user/GITHUB/backtest_pipeline')
def num(x): return float(x.replace(' ','').replace('\xa0','').replace('%',''))
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def rd(h):
    t=open(h,'rb').read().decode('utf-16'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
    g=lambda k: re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s).group(1)
    op={'buy':[], 'sell':[]}; out=[]
    for m in row.finditer(t):
        ts,ty,io,vol,c,sw,p=m.groups(); dt=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S'); v=num(c)+num(sw)+num(p)
        if io=='in': op[ty].append((dt,v,float(vol)))
        else:
            o='buy' if ty=='sell' else 'sell'
            if op[o]: a,va,lv=op[o].pop(0); out.append((a,dt,va+v,o,lv))
    return g,out
def pf(v):
    gp=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return gp/l if l>0 else float('inf')
B=sys.argv[1]
A=D.datetime(2018,10,3); Z=D.datetime(2019,1,3)
for nome,tag in (('DowCla','DCQ4'),('ScalpTommy','STQ4'),('DowMax','DMQ4')):
    h=glob.glob(B+'UBSR114_%s_*/*/report/*.htm'%tag)[0]; g,tr=rd(h)
    print('==',nome,'PF report',g('Fattore di Profitto'),'op',g('Numero di Operazioni di Trading Totali'),'netto',g('Profitto Totale Netto'),'qualita',g('Qualit')[:12] if False else '')
    par={'tutti':[t for t in tr if t[0]>=D.datetime(2018,5,1)],'EPISODIO Q4 2018 (03/10-03/01)':[t for t in tr if A<=t[0]<Z],'maggio-settembre 2018':[t for t in tr if D.datetime(2018,5,1)<=t[0]<A],'2019':[t for t in tr if t[0]>=D.datetime(2019,1,3)],'gen-apr 2018 (sessione ridotta, non usare)':[t for t in tr if t[0]<D.datetime(2018,5,1)]}
    for k,s in par.items():
        if not s: print('  %-45s n 0'%k); continue
        v=[x[2] for x in s]; d=collections.defaultdict(float)
        for x in s: d[x[1].date()]+=x[2]
        print('  %-45s n %3d PF %5.2f netto %7.0f peggior giorno %5.2f%% long %d short %d'%(k,len(s),pf(v),sum(v),min(d.values())/800.0,sum(x[3]=='buy' for x in s),sum(x[3]=='sell' for x in s)))
    if tr:
        inv=collections.Counter(); est=collections.Counter()
        for x in tr:
            dst=(x[0].month in (4,5,6,7,8,9,10) and not (x[0].month==10 and x[0].day>27)) or (x[0].month==3 and x[0].day>=11) or (x[0].month==10 and x[0].day<=28)
            (est if dst else inv)[x[0].strftime('%H:%M')[:4]+'x']+=1
        print('  ore di ingresso (bucket 10 minuti) estate:',est.most_common(5),' inverno:',inv.most_common(5))
