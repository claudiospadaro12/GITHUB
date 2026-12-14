# Stima dello swap FTMO (30%/anno del prezzo, long e short, triplo venerdi) sulle operazioni dei report R52, perche il tester NON lo ha applicato (swap 0 in tutte le passate)
import glob,re,sys,collections,datetime as D
B=sys.argv[1]
def num(x): return float(x.replace(' ','').replace('\xa0',''))
P=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
def nights(a,b):
    n=0; d=a.date()+D.timedelta(days=1)
    while d<=b.date():
        n+=3 if (d-D.timedelta(days=1)).weekday()==4 else 1   # rollover di notte: la notte del venerdi vale x3
        d+=D.timedelta(days=1)
    return n
for job in sys.argv[2:]:
    f=glob.glob(B+'UBSR52_%s_*/*/report/*.htm'%job)[0]; t=open(f,'rb').read().decode('utf-16')
    ins=collections.defaultdict(list); tr=[]
    for m in row.finditer(t):
        ts,ty,io,vol,pr,c,sw,p=m.groups()
        if io=='in': ins[ty].append((P(ts),float(vol),float(pr)))
        else:
            opp='buy' if ty=='sell' else 'sell'
            if ins[opp]:
                a,v,px=ins[opp].pop(0); b=P(ts); n=nights(a,b)
                tr.append(((b-a).total_seconds(),num(p)+num(c),v*px*0.30/365*n,n))
    gp=sum(x[0+1] for x in tr if x[1]>0); gl=-sum(x[1] for x in tr if x[1]<=0)
    sw=sum(x[2] for x in tr)
    gp2=sum(x[1]-x[2] for x in tr if x[1]-x[2]>0); gl2=-sum(x[1]-x[2] for x in tr if x[1]-x[2]<=0)
    short=sum(1 for x in tr if x[0]<120)/len(tr)
    print(job,'n',len(tr),'PF',round(gp/gl,2),'swap stimato',round(sw),'PF con swap',round(gp2/gl2,2),'net',round(gp-gl),'->',round(gp-gl-sw),'notti>0',sum(1 for x in tr if x[3]>0),'<2min %',round(100*short,1))
