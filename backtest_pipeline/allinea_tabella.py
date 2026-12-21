# python3 -I allinea_tabella.py <all.csv> <rendimenti_oro_csv> <uscita_prefisso>
# Tabella EA x anno (PF e n) dalle corse M1 standard, regimi dell'oro dai rendimenti annui, buchi per cella.
import csv,sys,re,collections
A,RO,OUT=sys.argv[1:4]
R=list(csv.DictReader(open(A),delimiter=';'))
oro={int(r['anno']):float(r['rend']) for r in csv.DictReader(open(RO),delimiter=';')}
def reg(y):
    x=oro[y]; return 'rialzo' if x>=10 else ('ribasso' if x<=-10 else 'laterale')
# job standard (M1, versione consegnata MEDIO con venerdi) per round
STD={'R25':r'T(01|02|03|04|05|06|07|08|09|10|11|12)[AB]_M1','R27':r'MEDIOFW[12]_M1','R29':r'MEDIOF60_M1','R33':r'MEDIOFW_M1',
 'R37':r'S\dM[AB]_M1','R38':r'(GPM|GUM|DEM|DJM)[AB]_M1','R44':r'MEDIO20\d\d_M1','R58':r'S[12]M[AB]_M1','R63':r'MEDIOFW[12]_M1',
 'R49':r'MEDIOA_M1','R70':r'C0[AB]_M1'}
def ea_name(r):
    c=r['comment'].strip()
    c=re.sub(r'\s+(PROP|MEDIO|ALTO)\b.*','',c)
    return c or r['file']
rows=collections.defaultdict(dict)   # ea -> anno -> (pf,n,src)
for r in R:
    p=r['file'].split('/'); rd=p[0]; job=p[1].replace('UBS'+rd+'_','')
    if rd not in STD or not re.fullmatch(STD[rd]+r'.*',job): continue
    if rd=='R25' and job.startswith(('T13','T14')): continue
    ea=ea_name(r); y=int(r['anno'])
    if rd=='R44' and 'NASUSD_F_T' not in r['symbol']: continue
    rows[(ea,r['symbol'])][y]=(float(r['pf']),int(r['n']),rd,float(r['lordo']),float(r['perdita']))
# R20: set v1 senza venerdi, per i buchi dei sei Golden e degli altri K
K={}
for l in csv.DictReader(open('report/UBS_NOTTE/JOBS_R20.csv'),delimiter=';'): K[l['job']]=l['gruppo']
for r in R:
    p=r['file'].split('/')
    if p[0]!='R20': continue
    m=re.search(r'_S(\d+)Y(\d{4})_',p[1])
    if not m: continue
    g=K.get('S'+m.group(1)+'Y'+m.group(2),'R20_?')
    ea=g.replace('R20_K','K')+' (v1 senza venerdi)'; y=int(r['anno'])
    if y==int(m.group(2)): rows[(ea,r['symbol'])][y]=(float(r['pf']),int(r['n']),'R20',float(r['lordo']),float(r['perdita']))
years=sorted(oro)
w=csv.writer(open(OUT+'_per_anno.csv','w',newline=''),delimiter=';')
w.writerow(['ea','simbolo']+[str(y) for y in years])
for (ea,sym),d in sorted(rows.items()):
    w.writerow([ea,sym]+[('%.2f/%d'%(d[y][0],d[y][1]) if y in d else '') for y in years])
open(OUT+'_regimi_oro.txt','w').write('\n'.join('%d %+.1f%% %s'%(y,oro[y],reg(y)) for y in years))
print(len(rows),'EA/simbolo')

# aggregato per regime (solo anni completi 2004-2025 classificati)
w=csv.writer(open(OUT+'_per_regime.csv','w',newline=''),delimiter=';')
w.writerow(['ea','simbolo','regime','anni','n','pf','coperta'])
for (ea,sym),d in sorted(rows.items()):
    if 'XAU' not in sym: continue
    for rg in ('rialzo','ribasso','laterale'):
        ys=[y for y in d if y<=2025 and reg(y)==rg]
        g=sum(d[y][3] for y in ys); p=sum(d[y][4] for y in ys); n=sum(d[y][1] for y in ys)
        w.writerow([ea,sym,rg,','.join(map(str,sorted(ys))),n,'%.2f'%(g/p) if p>0 else '', 'si' if (ys and n>=30) else 'no'])
