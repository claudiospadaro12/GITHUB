# python3 -I allinea_regimi.py <cartella_report_estratti> <rendimenti_csv> <uscita_prefisso>
# PF per regime del MERCATO TESTATO (rialzo >= +10%, ribasso <= -10%, laterale altrimenti), solo anni di test completi.
import glob,re,sys,csv,os,datetime as D,collections
B,RC,OUT=sys.argv[1:4]
num=lambda x: float(x.replace(' ','').replace('\xa0','') or 0)
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>([A-Za-z0-9_.]+)</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>[\d.]+</td><td>\d+</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>([^<]*)</td>')
ret={}
for r in csv.DictReader(open(RC),delimiter=';'):
    if r['anno']: ret[(r['simbolo'],int(r['anno']))]=(float(r['rend_pct']),r['completo'])
def reg(sym,y):
    x=ret[(sym,y)][0]; return 'rialzo' if x>=10 else ('ribasso' if x<=-10 else 'laterale')
def nth_sun(y,m,n):
    d=D.date(y,m,1); d+=D.timedelta((6-d.weekday())%7); return d+D.timedelta(7*(n-1))
def dst_usa(d):
    return nth_sun(d.year,3,2)<=d<nth_sun(d.year,11,1)
# (nome EA, mercato di riferimento, regex del job dopo 'UBS<round>_', tipo filtro stagione: None/'S'/'I' ricavato dall'ultima lettera, anni da escludere perche parziali nel test)
SEL=[
 ('YenZoe','USDJPY','R27',r'MEDIOFW[12]_M1',None,[]),
 ('NasLory','NASUSD_F_T','R44',r'MEDIO20\d\d_M1',None,[]),
 ('NasLory','NASUSD_F_T','R33',r'MEDIOFW_M1',None,[2024,2026]),
 ('DowCla','US30F_T','R29',r'MEDIOF60_M1',None,[2026]),
 ('ScalpTommy','US30F_T','R63',r'MEDIOFW[12]_M1',None,[2026]),
 ('KiraTsla','TSLAD_T','R68',r'KIRM[AB][SI]_M1',1,[2026]),
 ('ArtuTsla','TSLAD_T','R68',r'ARTM[AB][SI]_M1',1,[2026]),
 ('JackTsla','TSLAD_T','R68',r'JACM[AB][SI]_M1',1,[2026]),
 ('ZoeNikkey','225JPY','R49',r'MEDIOA_M1',None,[2024,2026]),
 ('Reaper v1 (Wim)','XAUUSD','R38',r'GRM20\d\d_M1',None,[]),
 ('MaxBotOro v2','XAUUSD','R45',r'BXM20\d\d_M1',None,[]),
 ('Phantom v2','XAUUSD','R45',r'PXM20\d\d_M1',None,[]),
]
rows=[]; agg=collections.defaultdict(lambda:[0.0,0.0,0,set()])
for ea,mk,rd,pat,season,excl in SEL:
    for f in sorted(glob.glob(B+'/%s/*/**/*.htm'%rd,recursive=True)):
        job=f.replace('\\','/').split('/'+rd+'/')[1].split('/')[0].replace('UBS'+rd+'_','')
        if not re.fullmatch(pat+r'.*',job): continue
        t=open(f,'rb').read().decode('utf-16','ignore')
        suf=re.search(r'([SI])_M1',job); suf=suf.group(1) if suf else None
        ann=collections.defaultdict(list)
        for m in row.finditer(t):
            ts,sy,ty,io,vol,cm,sw,pr,bal,cmt=m.groups()
            d=D.datetime.strptime(ts,'%Y.%m.%d %H:%M:%S').date()
            if season and suf:
                if (suf=='S')!=dst_usa(d): continue
            ann[d.year].append((io,num(cm)+num(sw)+num(pr)))
        for y,L in ann.items():
            if y in excl: continue
            if (mk,y) not in ret or ret[(mk,y)][1]!='si': continue
            v=[x[1] for x in L]; g=sum(x for x in v if x>0); p=-sum(x for x in v if x<0)
            n=sum(1 for x in L if x[0]=='out')
            rg=reg(mk,y)
            k=(ea,mk,rg,y); a=agg[k]; a[0]+=g;a[1]+=p;a[2]+=n
w=csv.writer(open(OUT+'_per_anno.csv','w',newline=''),delimiter=';'); w.writerow(['ea','mercato','regime','anno','rend_mercato','n','pf'])
byreg=collections.defaultdict(lambda:[0.0,0.0,0,[]])
for (ea,mk,rg,y),a in sorted(agg.items()):
    w.writerow([ea,mk,rg,y,ret[(mk,y)][0],a[2],'%.2f'%(a[0]/a[1]) if a[1] else ''])
    b=byreg[(ea,mk,rg)]; b[0]+=a[0];b[1]+=a[1];b[2]+=a[2];b[3].append(y)
w=csv.writer(open(OUT+'_per_regime.csv','w',newline=''),delimiter=';'); w.writerow(['ea','mercato','regime','anni','n','pf','coperta'])
for (ea,mk,rg),b in sorted(byreg.items()):
    w.writerow([ea,mk,rg,','.join(map(str,sorted(b[3]))),b[2],'%.2f'%(b[0]/b[1]) if b[1] else '','si' if b[2]>=30 else 'no (n<30)'])
print(len(agg),'celle')
